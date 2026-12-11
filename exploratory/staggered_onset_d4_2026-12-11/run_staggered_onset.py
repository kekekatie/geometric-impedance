"""Staggered Onset Times (t_{0,A} != t_{0,B}) runner for experiment/staggered-onset-d4-2026-12-11.

Extends Indexed2 to arbitrary ordered onset pairs (tA, tB) in {(1,1), (2,2), (1,2), (2,1)}
under calibrated unframed (frame=None), background-corrected same-species (X_A + X_B) decoding,
matching each timing cell against its exact single-scar baselines G_A(tA) and G_B(tB).
Also scores the Independent-Unknown-Clocks (tA, tB) in {1,2}^2 decoder.
"""

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
GHOST_DIR = REPO / "exploratory" / "separated_ghost_d4_2026-11-30"
OUT_DIR = ROOT / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(GHOST_DIR))
from run_two_scar import CorrectedPatchCode, Indexed, ensure_patch, prior, same  # noqa: E402
import patch_decoder as pd  # noqa: E402

CELLS = [(1, 1), (2, 2), (1, 2), (2, 1)]
PATCH_PAIRS = {
    "Pen_d4_mid": [
        ("Pen_coll",  4, 5),
        ("Pen_touch", 3, 9),
    ],
    "AB_2scar": [
        ("AB_coll2", 10, 12),
        ("AB_touch",  5, 12),
    ],
}


class Indexed2Staggered(pd.PatchDecoder):
    """Exact 128-bit safe two-erasure decoder supporting arbitrary (tA, tB) in {1,2}^2."""

    def __init__(self, code, site_a: int, site_b: int, w_dec=3, w_frame=3, onsets=(1, 2), p=1e-3):
        self.s = code
        self.site_a = site_a
        self.site_b = site_b
        self.onsets = tuple(onsets)
        self.w_dec = w_dec
        self.w_frame = w_frame
        self.odds = p / (1 - p)
        self.NST = self.s.NSTAB
        self._prep_staggered()

    def _prep_staggered(self):
        self._tab = {}
        self._erasure_st = {}
        self._mcache = {}
        self.index = {}
        self.rowcache = {}
        self._sig_lo = {}
        self._sig_hi = {}

        # Only X-sector is needed for unframed X_A + X_B scoring on logical_Z!
        sector = "X"
        t = self.s.build_tables(sector, self.w_dec)
        SIG, BND, LOG, W = t["SIG"], t["BND"], t["LOG"], t["W"]
        ODDS = self.odds ** W
        ndet = SIG.shape[1]
        nst = BND.shape[1]
        assert ndet <= 128
        lo_n = min(64, ndet)
        self._sig_lo[sector] = (SIG[:, :lo_n].astype(np.uint64) << np.arange(lo_n, dtype=np.uint64)).sum(1)
        if ndet > 64:
            hi_n = ndet - 64
            self._sig_hi[sector] = (SIG[:, 64:].astype(np.uint64) << np.arange(hi_n, dtype=np.uint64)).sum(1)
        else:
            self._sig_hi[sector] = np.zeros(SIG.shape[0], dtype=np.uint64)
        BNDP = (BND.astype(np.uint64) << np.arange(nst, dtype=np.uint64)).sum(1)
        t.update(SIG=SIG, BND=BND, LOG=LOG, ODDS=ODDS, BNDP=BNDP)
        self._tab[sector] = t

        key = BNDP.copy()
        for j, i in enumerate(i for i, (_, r) in enumerate(self.s.positions(sector)) if r in (3, 4)):
            key |= SIG[:, i].astype(np.uint64) << np.uint64(nst + j)
        order = np.argsort(key, kind="stable")
        self.index[sector] = (key[order], order)

        unitA = {o: self.s.unit_sig(sector, ("X", self.site_a, o)) for o in self.onsets}
        unitB = {o: self.s.unit_sig(sector, ("X", self.site_b, o)) for o in self.onsets}
        z_sig = np.zeros_like(unitA[1][0])
        z_bnd = np.zeros_like(unitA[1][2])
        for tA in self.onsets:
            esA, elA, ebA = unitA[tA]
            for tB in self.onsets:
                esB, elB, ebB = unitB[tB]
                for eA in (0, 1):
                    for eB in (0, 1):
                        es = (esA if eA else z_sig) ^ (esB if eB else z_sig)
                        el = (int(elA) if eA else 0) ^ (int(elB) if eB else 0)
                        eb = (ebA if eA else z_bnd) ^ (ebB if eB else z_bnd)
                        self._erasure_st[(tA, tB, eA, eB)] = (es, el, eb)

    def _marginal_exact_rows(self, rows, cond_dets, cond_bnd, tA: int, tB: int):
        sector = "X"
        t = self._tab[sector]
        SL = self._sig_lo[sector][rows] if rows is not None else self._sig_lo[sector]
        SH = self._sig_hi[sector][rows] if rows is not None else self._sig_hi[sector]
        BNDP = t["BNDP"][rows] if rows is not None else t["BNDP"]
        LOG = t["LOG"][rows] if rows is not None else t["LOG"]
        ODDS = t["ODDS"][rows] if rows is not None else t["ODDS"]
        pos = self.s.positions(sector)
        stabs = self.s.stabs(sector)
        didx = {dd: i for i, dd in enumerate(pos)}
        sidx = {k: i for i, k in enumerate(stabs)}

        dmask_lo = dval_lo = dmask_hi = dval_hi = np.uint64(0)
        cd_lo, cd_hi = [], []
        for dd, v in cond_dets:
            c = didx[dd]
            if c < 64:
                bit = np.uint64(1) << np.uint64(c)
                dmask_lo |= bit
                if v:
                    dval_lo |= bit
                cd_lo.append((c, bit))
            else:
                bit = np.uint64(1) << np.uint64(c - 64)
                dmask_hi |= bit
                if v:
                    dval_hi |= bit
                cd_hi.append((c, bit))
        bmask = bval = np.uint64(0)
        cb_list = []
        for k, v in cond_bnd:
            c = sidx[k]
            bit = np.uint64(1) << np.uint64(c)
            bmask |= bit
            if v:
                bval |= bit
            cb_list.append((c, bit))

        w0 = w1 = 0.0
        for eA in (0, 1):
            for eB in (0, 1):
                esig, elog, ebnd = self._erasure_st[(tA, tB, eA, eB)]
                es_lo = es_hi = eb_pk = np.uint64(0)
                if eA or eB:
                    for c, bit in cd_lo:
                        if esig[c]:
                            es_lo |= bit
                    for c, bit in cd_hi:
                        if esig[c]:
                            es_hi |= bit
                    for c, bit in cb_list:
                        if ebnd[c]:
                            eb_pk |= bit
                tv_lo = dval_lo ^ es_lo
                tv_hi = dval_hi ^ es_hi
                bt = bval ^ eb_pk
                mask = (SL & dmask_lo) == tv_lo
                if dmask_hi:
                    mask &= (SH & dmask_hi) == tv_hi
                if bmask:
                    mask &= (BNDP & bmask) == bt
                pr = ODDS[mask]
                lg = LOG[mask] ^ elog
                w0 += float(pr[lg == 0].sum()) * 0.25
                w1 += float(pr[lg == 1].sum()) * 0.25
        return (w0, w1)

    def marginal_st(self, cond_dets, cond_bnd, tA: int, tB: int, fullscan: bool = False):
        ckey = (cond_dets, cond_bnd, tA, tB)
        if not fullscan:
            hit = self._mcache.get(ckey)
            if hit is not None:
                return hit
            det = dict(cond_dets)
            bnd = dict(cond_bnd)
            stabs = self.s.stabs("X")
            pos = self.s.positions("X")
            if not bnd:
                bnd = {k: det[k, 0] ^ det[k, 1] ^ det[k, 2] for k in stabs}
            live = [d for d in pos if d[1] in (3, 4)]
            key = sum(int(bnd[k]) << j for j, k in enumerate(stabs)) | sum(
                int(det[d]) << (len(stabs) + j) for j, d in enumerate(live)
            )
            ep_keys = set()
            for eA in (0, 1):
                for eB in (0, 1):
                    esig, _, ebnd = self._erasure_st[(tA, tB, eA, eB)]
                    ep = sum(int(ebnd[j]) << j for j in range(len(stabs))) | sum(
                        int(esig[pos.index(d)]) << (len(stabs) + j) for j, d in enumerate(live)
                    )
                    ep_keys.add(key ^ ep)
            rk = tuple(sorted(ep_keys))
            if rk not in self.rowcache:
                keys, order = self.index["X"]
                chunks = [
                    order[np.searchsorted(keys, np.uint64(k), "left") : np.searchsorted(keys, np.uint64(k), "right")]
                    for k in rk
                ]
                self.rowcache[rk] = np.sort(np.concatenate(chunks))
            res = self._marginal_exact_rows(self.rowcache[rk], cond_dets, cond_bnd, tA, tB)
            self._mcache[ckey] = res
            return res
        return self._marginal_exact_rows(None, cond_dets, cond_bnd, tA, tB)


def finalize(p0: float, p1: float):
    tot = p0 + p1
    if tot <= 0:
        raise ValueError("zero evidence")
    p0n, p1n = p0 / tot, p1 / tot
    tie = abs(p0n - p1n) <= pd.EPS
    return dict(label=0 if (tie or p0n >= p1n) else 1, p0=p0n, p1=p1n, tie=bool(tie))


def score_single_by_onset(code, patch_name: str, q: int, max_configs: int = 0):
    out_path = OUT_DIR / f"{patch_name}_single_q{q}_by_onset.json"
    if out_path.exists() and not max_configs:
        return json.loads(out_path.read_text())
    t0 = time.time()
    D = Indexed(code, q)
    acc = {o: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for o in (1, 2)}
    counts = [0, 0, 0]
    pool = prior.ordinary_pool(code)
    for cid, k, extra in prior.config_stream(pool):
        if max_configs and cid >= max_configs:
            break
        counts[k] += 1
        for o in (1, 2):
            for vx in (0, 1):
                loss = [("X", q, o)] if vx else []
                dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                bz = tuple(sorted((kk, dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2]) for kk in D.s.ZSTABS))
                taz = tuple(sorted((d, v) for d, v in dz.items() if d[1] in (3, 4)))
                dz_t = tuple(sorted(dz.items()))
                dt = finalize(*D._marginal("X", taz, bz, None, o, True))
                dk = finalize(*D._marginal("X", dz_t, (), None, o, True))
                acc[o]["thin"][k] += prior.cred(dt, truth) / 2.0
                acc[o]["thick"][k] += prior.cred(dk, truth) / 2.0
        if len(D._mcache) > 400000:
            D._mcache.clear()
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))
    by_o = {}
    for o in (1, 2):
        bk = [100.0 * (acc[o]["thick"][k] - acc[o]["thin"][k]) * weights[k] / mass for k in range(3)]
        by_o[str(o)] = dict(G_pp=sum(bk), by_k_pp=bk)
    out = dict(patch=patch_name, qubit=q, by_onset=by_o, elapsed_seconds=round(time.time() - t0, 2))
    if not max_configs:
        out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"SINGLE_ONSET {patch_name} q{q} in {out['elapsed_seconds']}s | t=1: {by_o['1']['G_pp']:.6f} pp | t=2: {by_o['2']['G_pp']:.6f} pp", flush=True)
    return out


def score_pair_staggered(code, patch_name: str, G0: float, singles, pair_name: str, qA: int, qB: int, max_configs: int = 0):
    out_path = OUT_DIR / f"{pair_name}_staggered.json"
    if out_path.exists() and not max_configs:
        return json.loads(out_path.read_text())
    t0 = time.time()
    D2 = Indexed2Staggered(code, qA, qB)
    # Track 4 known-onset cells PLUS independent-unknown-clocks (avg over all 4 cells)
    acc = {c: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for c in CELLS}
    acc_indep = {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")}
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)
    check_mod = 5 if max_configs else 15013

    for cid, k, extra in prior.config_stream(pool):
        if max_configs and cid >= max_configs:
            break
        counts[k] += 1
        for tA, tB in CELLS:
            for vxA in (0, 1):
                for vxB in (0, 1):
                    loss = ([("X", qA, tA)] if vxA else []) + ([("X", qB, tB)] if vxB else [])
                    dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                    bz = tuple(sorted((kk, dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2]) for kk in D2.s.ZSTABS))
                    taz = tuple(sorted((d, v) for d, v in dz.items() if d[1] in (3, 4)))
                    dz_t = tuple(sorted(dz.items()))
                    # Known (tA, tB)
                    qt0, qt1 = D2.marginal_st(taz, bz, tA, tB)
                    qk0, qk1 = D2.marginal_st(dz_t, (), tA, tB)
                    dt = finalize(qt0, qt1)
                    dk = finalize(qk0, qk1)
                    acc[(tA, tB)]["thin"][k] += prior.cred(dt, truth) / 4.0
                    acc[(tA, tB)]["thick"][k] += prior.cred(dk, truth) / 4.0

                    # Independent Unknown Clocks: sum marginals over all 4 (tA', tB') in CELLS
                    it0 = it1 = ik0 = ik1 = 0.0
                    for oA, oB in CELLS:
                        a0, a1 = D2.marginal_st(taz, bz, oA, oB)
                        b0, b1 = D2.marginal_st(dz_t, (), oA, oB)
                        it0 += a0; it1 += a1
                        ik0 += b0; ik1 += b1
                    acc_indep["thin"][k] += prior.cred(finalize(it0, it1), truth) / 16.0
                    acc_indep["thick"][k] += prior.cred(finalize(ik0, ik1), truth) / 16.0

                    if cid % check_mod == 0 and cid > 0 and vxA == 1 and vxB == 1 and (tA, tB) == (1, 2):
                        rt = finalize(*D2.marginal_st(taz, bz, tA, tB, fullscan=True))
                        rk = finalize(*D2.marginal_st(dz_t, (), tA, tB, fullscan=True))
                        for rr, fa in ((rt, dt), (rk, dk)):
                            checks["direct_fullscan_checks"] += 1
                            checks["direct_fullscan_mismatches"] += not same(rr, fa)
                            checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))
        if len(D2._mcache) > 500000:
            D2._mcache.clear()
        if cid % 25000 == 0:
            print(f"STAGGER {pair_name} cid={cid} sec={round(time.time()-t0,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))

    cells_out = {}
    for tA, tB in CELLS:
        bk = [100.0 * (acc[(tA, tB)]["thick"][k] - acc[(tA, tB)]["thin"][k]) * weights[k] / mass for k in range(3)]
        gAB = sum(bk)
        gA = singles[qA]["by_onset"][str(tA)]["G_pp"]
        gB = singles[qB]["by_onset"][str(tB)]["G_pp"]
        ab_net, a_net, b_net = gAB - G0, gA - G0, gB - G0
        dG = ab_net - (a_net + b_net)
        R = ab_net / (a_net + b_net) if abs(a_net + b_net) > 1e-12 else None
        cells_out[f"({tA},{tB})"] = dict(
            tA=tA, tB=tB, G_AB_pp=gAB, G_A_pp=gA, G_B_pp=gB,
            net_sum_pp=a_net + b_net, net_AB_pp=ab_net,
            dG_true_pp=dG, R_true=R, by_k_pp=bk,
        )

    bk_ind = [100.0 * (acc_indep["thick"][k] - acc_indep["thin"][k]) * weights[k] / mass for k in range(3)]
    g_ind = sum(bk_ind)
    d_order = cells_out["(1,2)"]["dG_true_pp"] - cells_out["(2,1)"]["dG_true_pp"]
    d_stag = 0.5 * (cells_out["(1,2)"]["dG_true_pp"] + cells_out["(2,1)"]["dG_true_pp"]) - 0.5 * (
        cells_out["(1,1)"]["dG_true_pp"] + cells_out["(2,2)"]["dG_true_pp"]
    )
    out = dict(
        pair=pair_name, patch=patch_name, qubits=[qA, qB], G0_pp=G0,
        cells=cells_out,
        delta_order_pp=d_order,
        delta_stagger_pp=d_stag,
        independent_unknown_clocks=dict(G_AB_pp=g_ind, by_k_pp=bk_ind),
        validation=checks, elapsed_seconds=round(time.time() - t0, 2),
    )
    if not max_configs:
        out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE STAGGER {pair_name} ({'SELFTEST' if max_configs else 'FULL'}) in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for kcell, v in cells_out.items():
        print(f"  {kcell}: dG={v['dG_true_pp']:+.6f} pp | R={v['R_true']} | k={[round(x,6) for x in v['by_k_pp']]}", flush=True)
    print(f"  delta_order (1,2)-(2,1) = {d_order:+.6f} pp | delta_stagger = {d_stag:+.6f} pp | indep_unk = {g_ind:.6f} pp", flush=True)
    return out


def run_patch(patch_name: str, max_configs: int = 0):
    code = CorrectedPatchCode(ensure_patch(patch_name))
    g0_data = json.loads((GHOST_DIR / "results" / "zero_erasure_background.json").read_text())
    G0 = g0_data[patch_name]["unframed"]
    pairs = PATCH_PAIRS[patch_name]
    unique_qs = sorted({q for _, qa, qb in pairs for q in (qa, qb)})
    singles = {q: score_single_by_onset(code, patch_name, q, max_configs=max_configs) for q in unique_qs}
    for pname, qa, qb in pairs:
        score_pair_staggered(code, patch_name, G0, singles, pname, qa, qb, max_configs=max_configs)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--patch", choices=list(PATCH_PAIRS))
    args = ap.parse_args()
    if args.selftest:
        run_patch("Pen_d4_mid", max_configs=15)
    elif args.patch:
        run_patch(args.patch)
