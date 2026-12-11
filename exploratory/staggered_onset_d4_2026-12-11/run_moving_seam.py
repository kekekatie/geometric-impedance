"""Moving-Seam Control runner (1|2 vs. 2|3 vs. 3|4) for experiment/staggered-onset-d4-2026-12-11.

Frozen protocol: PROTOCOL_MOVING_SEAM.md (commit 212e9a8).
Holds the 5-round physical window t in {0,1,2,3,4} (T=5, w_dec=3, p=0.001, exhaustive k<=2,
nd_infer.py and nd_surface.py untouched) 100% fixed and shifts only thin's archive/live seam:
  - n_arch=2 (seam 1|2, archive {0,1},     live {2,3,4}): scars at (1,2), (2,1) + singles t in {1,2} + G0
  - n_arch=4 (seam 3|4, archive {0,1,2,3}, live {4}):     scars at (2,3), (3,2), (2,2) + singles t in {2,3} + G0

Pre-aggregates exact (w0, w1) marginal sums by unique thin key and unique thick (sig_lo, sig_hi)
for O(1) exact lookups, and verifies against raw brute-force fullscan over (SIG, BND, LOG, ODDS)
and fresh code.simulate(...) on spot checks (requiring 0 mismatches).
"""

import argparse
import json
import sys
import time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
OUT_DIR = ROOT / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(ROOT))

from run_two_scar import CorrectedPatchCode, ensure_patch, prior, same  # noqa: E402
from run_staggered_onset import PATCH_PAIRS, finalize  # noqa: E402


SEAM_SPEC = {
    2: dict(label="seam_12", name="1|2 (N_arch=2, N_live=3)", onsets=(1, 2), cells=[(1, 2), (2, 1)]),
    4: dict(label="seam_34", name="3|4 (N_arch=4, N_live=1)", onsets=(2, 3), cells=[(2, 3), (3, 2), (2, 2)]),
}


def _aggregate_1d(keys: np.ndarray, log: np.ndarray, odds: np.ndarray):
    """Exact group-by sum of (w0, w1) for uint64 keys."""
    order = np.argsort(keys, kind="mergesort")
    ks = keys[order]
    ls = log[order]
    os_ = odds[order]
    w0_arr = np.where(ls == 0, os_, 0.0)
    w1_arr = np.where(ls == 1, os_, 0.0)
    change = np.empty(len(ks), dtype=bool)
    change[0] = True
    change[1:] = ks[1:] != ks[:-1]
    idx = np.flatnonzero(change)
    uk = ks[idx].tolist()
    uw0 = np.add.reduceat(w0_arr, idx).tolist()
    uw1 = np.add.reduceat(w1_arr, idx).tolist()
    return dict(zip(uk, zip(uw0, uw1)))


def _aggregate_2d(lo: np.ndarray, hi: np.ndarray, log: np.ndarray, odds: np.ndarray):
    """Exact group-by sum of (w0, w1) for 128-bit (lo, hi) keys."""
    order = np.lexsort((lo, hi))
    los = lo[order]
    his = hi[order]
    ls = log[order]
    os_ = odds[order]
    w0_arr = np.where(ls == 0, os_, 0.0)
    w1_arr = np.where(ls == 1, os_, 0.0)
    change = np.empty(len(los), dtype=bool)
    change[0] = True
    change[1:] = (los[1:] != los[:-1]) | (his[1:] != his[:-1])
    idx = np.flatnonzero(change)
    ulo = los[idx].tolist()
    uhi = his[idx].tolist()
    uw0 = np.add.reduceat(w0_arr, idx).tolist()
    uw1 = np.add.reduceat(w1_arr, idx).tolist()
    return dict(zip(zip(ulo, uhi), zip(uw0, uw1)))


class MovingSeamEngine:
    """Exact O(1) lookup + brute-force fullscan verifier for arbitrary n_arch in {2, 3, 4}."""

    def __init__(self, code: CorrectedPatchCode, n_arch: int, w_dec: int = 3, p: float = 1e-3):
        assert n_arch in (2, 3, 4)
        self.s = code
        self.n_arch = n_arch
        self.w_dec = w_dec
        self.odds = p / (1 - p)

        t = code.build_tables("X", w_dec)
        SIG, LOG, W = t["SIG"], t["LOG"], t["W"]
        ODDS = self.odds ** W
        pos = code.positions("X")
        stabs = code.stabs("X")
        didx = {dd: i for i, dd in enumerate(pos)}
        ndet = SIG.shape[1]
        nst = len(stabs)
        assert ndet <= 128

        # Build seam-specific boundary parity BND_seam = XOR_{r < n_arch} D[k, r]
        BND = np.zeros((SIG.shape[0], nst), dtype=np.uint8)
        for j, k in enumerate(stabs):
            col_xor = np.zeros(SIG.shape[0], dtype=np.uint8)
            for r in range(n_arch):
                col_xor ^= SIG[:, didx[(k, r)]]
            BND[:, j] = col_xor
        if n_arch == 3:
            assert np.array_equal(BND, t["BND"]), "n_arch=3 BND mismatch vs nd_surface!"

        lo_n = min(64, ndet)
        sig_lo = (SIG[:, :lo_n].astype(np.uint64) << np.arange(lo_n, dtype=np.uint64)).sum(1)
        if ndet > 64:
            hi_n = ndet - 64
            sig_hi = (SIG[:, 64:].astype(np.uint64) << np.arange(hi_n, dtype=np.uint64)).sum(1)
        else:
            sig_hi = np.zeros(SIG.shape[0], dtype=np.uint64)
        BNDP = (BND.astype(np.uint64) << np.arange(nst, dtype=np.uint64)).sum(1)

        live_cols = [i for i, (_, r) in enumerate(pos) if r >= n_arch]
        assert nst + len(live_cols) <= 64, f"Key width {nst + len(live_cols)} exceeds 64 bits"
        thin_key = BNDP.copy()
        for j, col in enumerate(live_cols):
            thin_key |= SIG[:, col].astype(np.uint64) << np.uint64(nst + j)

        self.pos = pos
        self.stabs = stabs
        self.didx = didx
        self.ndet = ndet
        self.nst = nst
        self.live_cols = live_cols
        # Raw arrays kept for brute-force fullscan spot checks
        self.sig_lo = sig_lo
        self.sig_hi = sig_hi
        self.thin_key = thin_key
        self.LOG = LOG
        self.ODDS = ODDS
        # Pre-aggregated exact lookup tables
        self.thin_map = _aggregate_1d(thin_key, LOG, ODDS)
        self.thick_map = _aggregate_2d(sig_lo, sig_hi, LOG, ODDS)

    def pack_sig(self, sig_vec: np.ndarray):
        lo = hi = tkey = 0
        for c in range(min(64, self.ndet)):
            if sig_vec[c]:
                lo |= 1 << c
        for c in range(64, self.ndet):
            if sig_vec[c]:
                hi |= 1 << (c - 64)
        for j, k in enumerate(self.stabs):
            v = 0
            for r in range(self.n_arch):
                v ^= int(sig_vec[self.didx[(k, r)]])
            if v:
                tkey |= 1 << j
        for j, col in enumerate(self.live_cols):
            if sig_vec[col]:
                tkey |= 1 << (self.nst + j)
        return lo, hi, tkey

    def pack_dz_dict(self, dz: dict):
        lo = hi = tkey = 0
        for c, dd in enumerate(self.pos):
            if dz[dd]:
                if c < 64:
                    lo |= 1 << c
                else:
                    hi |= 1 << (c - 64)
        for j, k in enumerate(self.stabs):
            v = 0
            for r in range(self.n_arch):
                v ^= dz[(k, r)]
            if v:
                tkey |= 1 << j
        for j, col in enumerate(self.live_cols):
            if dz[self.pos[col]]:
                tkey |= 1 << (self.nst + j)
        return lo, hi, tkey

    def unit_packed(self, fault):
        esig, elog, _ = self.s.unit_sig("X", fault)
        lo, hi, tkey = self.pack_sig(esig)
        return lo, hi, tkey, int(elog)

    def marginal_thin_fast(self, tkey: int, erasures):
        w0 = w1 = 0.0
        tm = self.thin_map
        for _elo, _ehi, etkey, elog in erasures:
            pair = tm.get(tkey ^ etkey)
            if pair is not None:
                if elog == 0:
                    w0 += pair[0]
                    w1 += pair[1]
                else:
                    w0 += pair[1]
                    w1 += pair[0]
        return w0, w1

    def marginal_thick_fast(self, lo: int, hi: int, erasures):
        w0 = w1 = 0.0
        km = self.thick_map
        for elo, ehi, _etkey, elog in erasures:
            pair = km.get((lo ^ elo, hi ^ ehi))
            if pair is not None:
                if elog == 0:
                    w0 += pair[0]
                    w1 += pair[1]
                else:
                    w0 += pair[1]
                    w1 += pair[0]
        return w0, w1

    def marginal_thin_fullscan(self, tkey: int, erasures):
        w0 = w1 = 0.0
        for _elo, _ehi, etkey, elog in erasures:
            m = self.thin_key == np.uint64(tkey ^ etkey)
            if m.any():
                logm = self.LOG[m] ^ elog
                oddsm = self.ODDS[m]
                w0 += float(oddsm[logm == 0].sum())
                w1 += float(oddsm[logm == 1].sum())
        return w0, w1

    def marginal_thick_fullscan(self, lo: int, hi: int, erasures):
        w0 = w1 = 0.0
        for elo, ehi, _etkey, elog in erasures:
            m = (self.sig_lo == np.uint64(lo ^ elo)) & (self.sig_hi == np.uint64(hi ^ ehi))
            if m.any():
                logm = self.LOG[m] ^ elog
                oddsm = self.ODDS[m]
                w0 += float(oddsm[logm == 0].sum())
                w1 += float(oddsm[logm == 1].sum())
        return w0, w1


def run_patch_seam(patch_name: str, n_arch: int):
    spec = SEAM_SPEC[n_arch]
    label = spec["label"]
    onsets = spec["onsets"]
    cells = spec["cells"]
    pairs = PATCH_PAIRS[patch_name]
    singles = sorted({q for _, qA, qB in pairs for q in (qA, qB)})

    t0 = time.time()
    code = CorrectedPatchCode(ensure_patch(patch_name))
    eng = MovingSeamEngine(code, n_arch=n_arch)
    pool = prior.ordinary_pool(code)
    print(
        f"START {patch_name} {spec['name']} | table+maps built in {round(time.time()-t0, 1)}s "
        f"(thin_keys={len(eng.thin_map)}, thick_keys={len(eng.thick_map)})",
        flush=True,
    )

    # Pre-pack every ordinary fault in pool for exact GF(2) linear composition!
    # (Z and MX faults have zero effect on X-sector DZ and logical_Z!)
    pool_packed = []
    for f in pool:
        if f[0] in ("X", "MZ"):
            pool_packed.append(eng.unit_packed(f))
        else:
            pool_packed.append((0, 0, 0, 0))

    # Pre-pack erasures
    e_zero = (0, 0, 0, 0)
    e0 = [e_zero]
    units = {(q, t): eng.unit_packed(("X", q, t)) for q in singles for t in onsets}
    single_er = {(q, t): [e_zero, units[(q, t)]] for q in singles for t in onsets}
    pair_er = {}
    for pname, qA, qB in pairs:
        for tA, tB in cells:
            a = units[(qA, tA)]
            b = units[(qB, tB)]
            ab = (a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2], a[3] ^ b[3])
            pair_er[(pname, tA, tB)] = [e_zero, b, a, ab]

    acc_g0 = {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")}
    acc_s = {(q, t): {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for q in singles for t in onsets}
    acc_p = {(pname, tA, tB): {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for pname, _, _ in pairs for tA, tB in cells}
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)

    def spot_check(extra, loss, lo, hi, tkey, tr, erasures, dt_fast, dk_fast):
        # Independent fresh simulation check + brute-force fullscan check
        dz_ref, _, tr_ref, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
        lo_r, hi_r, tkey_r = eng.pack_dz_dict(dz_ref)
        assert (lo_r, hi_r, tkey_r, tr_ref) == (lo, hi, tkey, tr), "GF(2) linear pack mismatch!"
        rt = finalize(*eng.marginal_thin_fullscan(tkey_r, erasures))
        rk = finalize(*eng.marginal_thick_fullscan(lo_r, hi_r, erasures))
        for rr, fa in ((rt, dt_fast), (rk, dk_fast)):
            checks["direct_fullscan_checks"] += 1
            checks["direct_fullscan_mismatches"] += not same(rr, fa)
            checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))

    cred = prior.cred
    m_thin = eng.marginal_thin_fast
    m_thick = eng.marginal_thick_fast

    # Stream k=0, 1, 2 using indices directly for maximum speed
    n_pool = len(pool)

    def handle_cfg(cid, k, extra, lo0, hi0, tk0, tr0):
        counts[k] += 1
        do_check = (cid > 0 and cid % 25013 == 0)

        # 1. G0
        dt0 = finalize(*m_thin(tk0, e0))
        dk0 = finalize(*m_thick(lo0, hi0, e0))
        acc_g0["thin"][k] += cred(dt0, tr0)
        acc_g0["thick"][k] += cred(dk0, tr0)
        if do_check:
            spot_check(extra, (), lo0, hi0, tk0, tr0, e0, dt0, dk0)

        # 2. Singles
        for q in singles:
            for t in onsets:
                ers = single_er[(q, t)]
                for vx, (elo, ehi, etk, elg) in enumerate(ers):
                    lo, hi, tk, tr = lo0 ^ elo, hi0 ^ ehi, tk0 ^ etk, tr0 ^ elg
                    dt = finalize(*m_thin(tk, ers))
                    dk = finalize(*m_thick(lo, hi, ers))
                    acc_s[(q, t)]["thin"][k] += cred(dt, tr) * 0.5
                    acc_s[(q, t)]["thick"][k] += cred(dk, tr) * 0.5
                    if do_check and vx == 1:
                        spot_check(extra, (("X", q, t),), lo, hi, tk, tr, ers, dt, dk)

        # 3. Pairs
        for pname, qA, qB in pairs:
            for tA, tB in cells:
                ers = pair_er[(pname, tA, tB)]
                for idx_e, (elo, ehi, etk, elg) in enumerate(ers):
                    lo, hi, tk, tr = lo0 ^ elo, hi0 ^ ehi, tk0 ^ etk, tr0 ^ elg
                    dt = finalize(*m_thin(tk, ers))
                    dk = finalize(*m_thick(lo, hi, ers))
                    acc_p[(pname, tA, tB)]["thin"][k] += cred(dt, tr) * 0.25
                    acc_p[(pname, tA, tB)]["thick"][k] += cred(dk, tr) * 0.25
                    if do_check and idx_e == 3:
                        spot_check(extra, (("X", qA, tA), ("X", qB, tB)), lo, hi, tk, tr, ers, dt, dk)

        if cid > 0 and cid % 25000 == 0:
            print(f"  {patch_name} {label} cid={cid} sec={round(time.time()-t0, 1)}", flush=True)

    cid = 0
    handle_cfg(cid, 0, (), 0, 0, 0, 0)
    cid += 1
    for i in range(n_pool):
        lo1, hi1, tk1, tr1 = pool_packed[i]
        handle_cfg(cid, 1, (pool[i],), lo1, hi1, tk1, tr1)
        cid += 1
    for i in range(n_pool):
        lo1, hi1, tk1, tr1 = pool_packed[i]
        fi = pool[i]
        for j in range(i + 1, n_pool):
            lo2, hi2, tk2, tr2 = pool_packed[j]
            handle_cfg(cid, 2, (fi, pool[j]), lo1 ^ lo2, hi1 ^ hi2, tk1 ^ tk2, tr1 ^ tr2)
            cid += 1

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))

    def to_pp(acc_dict):
        bk = [100.0 * (acc_dict["thick"][k] - acc_dict["thin"][k]) * weights[k] / mass for k in range(3)]
        return sum(bk), bk

    g0_pp, g0_bk = to_pp(acc_g0)
    singles_out = {}
    for q in singles:
        singles_out[str(q)] = {}
        for t in onsets:
            gs_pp, gs_bk = to_pp(acc_s[(q, t)])
            singles_out[str(q)][str(t)] = dict(G_pp=gs_pp, by_k_pp=gs_bk)

    pairs_out = {}
    for pname, qA, qB in pairs:
        cells_out = {}
        for tA, tB in cells:
            gAB, bkAB = to_pp(acc_p[(pname, tA, tB)])
            gA = singles_out[str(qA)][str(tA)]["G_pp"]
            gB = singles_out[str(qB)][str(tB)]["G_pp"]
            bkA = singles_out[str(qA)][str(tA)]["by_k_pp"]
            bkB = singles_out[str(qB)][str(tB)]["by_k_pp"]
            ab_net, a_net, b_net = gAB - g0_pp, gA - g0_pp, gB - g0_pp
            dG = ab_net - (a_net + b_net)
            dG_by_k = [(bkAB[k] - g0_bk[k]) - ((bkA[k] - g0_bk[k]) + (bkB[k] - g0_bk[k])) for k in range(3)]
            R = ab_net / (a_net + b_net) if abs(a_net + b_net) > 1e-12 else None
            cells_out[f"({tA},{tB})"] = dict(
                tA=tA, tB=tB,
                G_AB_pp=gAB, G_A_pp=gA, G_B_pp=gB,
                net_sum_pp=a_net + b_net, net_AB_pp=ab_net,
                dG_true_pp=dG, dG_true_by_k_pp=dG_by_k,
                R_true=R, raw_by_k_pp=bkAB,
            )
        c1, c2 = cells[0], cells[1]
        d_arrow = cells_out[f"({c1[0]},{c1[1]})"]["dG_true_pp"] - cells_out[f"({c2[0]},{c2[1]})"]["dG_true_pp"]
        ratio_stag_sim = None
        ratio_k1_stag_sim = None
        if n_arch == 4:
            sim_dG = cells_out["(2,2)"]["dG_true_pp"]
            stag_dG = cells_out["(2,3)"]["dG_true_pp"]
            sim_k1 = cells_out["(2,2)"]["dG_true_by_k_pp"][1]
            stag_k1 = cells_out["(2,3)"]["dG_true_by_k_pp"][1]
            if abs(sim_dG) > 1e-12:
                ratio_stag_sim = stag_dG / sim_dG
            if abs(sim_k1) > 1e-12:
                ratio_k1_stag_sim = stag_k1 / sim_k1
        pairs_out[pname] = dict(
            qubits=[qA, qB],
            cells=cells_out,
            delta_arrow_pp=d_arrow,
            ratio_stag_over_sim_total=ratio_stag_sim,
            ratio_stag_over_sim_k1=ratio_k1_stag_sim,
        )

    out = dict(
        patch=patch_name,
        n_arch=n_arch,
        n_live=5 - n_arch,
        seam=spec["name"],
        G0_pp=g0_pp,
        G0_by_k_pp=g0_bk,
        singles=singles_out,
        pairs=pairs_out,
        counts=counts,
        validation=checks,
        elapsed_seconds=round(time.time() - t0, 2),
    )
    out_path = OUT_DIR / f"{patch_name}_{label}.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE {patch_name} {spec['name']} in {out['elapsed_seconds']}s | G0={g0_pp:+.6f} pp | checks={checks}", flush=True)
    for pname, pv in pairs_out.items():
        print(f"  {pname}: delta_arrow={pv['delta_arrow_pp']:+.6f} pp | k1_ratio={pv['ratio_stag_over_sim_k1']} | tot_ratio={pv['ratio_stag_over_sim_total']}", flush=True)
        for ck, cv in pv["cells"].items():
            print(f"    {ck}: dG_true={cv['dG_true_pp']:+.6f} pp (k1={cv['dG_true_by_k_pp'][1]:+.6f}, k2={cv['dG_true_by_k_pp'][2]:+.6f}) | R={cv['R_true']}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--patch", required=True, choices=["Pen_d4_mid", "AB_2scar"])
    ap.add_argument("--n-arch", required=True, type=int, choices=[2, 4])
    args = ap.parse_args()
    run_patch_seam(args.patch, args.n_arch)


if __name__ == "__main__":
    main()
