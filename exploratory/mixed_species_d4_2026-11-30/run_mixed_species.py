"""Mixed Defect Species ("Sames & Similars") runner for experiment/mixed-species-d4-2026-11-30.

Tests Same-Species (X_A + X_B) vs. Opposite-Species (X_A + Z_B) on d=(4,4) patches
under BOTH Unknown t0 and Known t0 using the calibrated unframed (frame=None) +
G(empty)-subtracted microscope from 15121ec (nd_infer.py untouched).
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
from run_two_scar import CorrectedPatchCode, Indexed, Indexed2, ensure_patch, prior, same  # noqa: E402
import patch_decoder as pd  # noqa: E402

TARGETS = {
    "Pen_touch": dict(patch="Pen_d4_mid", regime="Lightcone-Touching (0 bridges)", qubits=(3, 9)),
    "Pen_coll":  dict(patch="Pen_d4_mid", regime="Same-Route Collision",           qubits=(4, 5)),
    "AB_touch":  dict(patch="AB_2scar",   regime="Lightcone-Touching (2x w5)",     qubits=(5, 12)),
    "AB_coll":   dict(patch="AB_2scar",   regime="Same-Route Collision",           qubits=(10, 20)),
}

VARIANTS_XX = [(o, vxA, vxB) for o in (1, 2) for vxA in (0, 1) for vxB in (0, 1)]
VARIANTS_XZ = [(o, vxA, vzB) for o in (1, 2) for vxA in (0, 1) for vzB in (0, 1)]
VARIANTS_X1 = [(o, vx) for o in (1, 2) for vx in (0, 1)]


class NoErasureSector:
    """Exact 128-bit safe no-erasure marginal for a single sector (used when a sector has 0 erasures)."""

    def __init__(self, ref_decoder, sector: str):
        self.D = ref_decoder
        self.sector = sector
        t = ref_decoder._tab[sector]
        self.SL = ref_decoder._sig_lo[sector]
        self.SH = ref_decoder._sig_hi[sector]
        self.BNDP = t["BNDP"]
        self.LOG = t["LOG"]
        self.ODDS = t["ODDS"]
        self.pos = ref_decoder.s.positions(sector)
        self.stabs = ref_decoder.s.stabs(sector)
        self.didx = {dd: i for i, dd in enumerate(self.pos)}
        self.sidx = {k: i for i, k in enumerate(self.stabs)}
        self.keys, self.order = ref_decoder.index[sector]
        self.rowcache = {}
        self.mcache = {}

    def marginal(self, cond_dets, cond_bnd, split: bool, fullscan: bool = False):
        ckey = (cond_dets, cond_bnd, split)
        if not fullscan:
            hit = self.mcache.get(ckey)
            if hit is not None:
                return hit
            det = dict(cond_dets)
            bnd = dict(cond_bnd)
            if not bnd:
                bnd = {k: det[k, 0] ^ det[k, 1] ^ det[k, 2] for k in self.stabs}
            live = [d for d in self.pos if d[1] in (3, 4)]
            key = sum(int(bnd[k]) << j for j, k in enumerate(self.stabs)) | sum(
                int(det[d]) << (len(self.stabs) + j) for j, d in enumerate(live)
            )
            rows = self.rowcache.get(key)
            if rows is None:
                lo = np.searchsorted(self.keys, np.uint64(key), "left")
                hi = np.searchsorted(self.keys, np.uint64(key), "right")
                rows = self.order[lo:hi]
                self.rowcache[key] = rows
        else:
            rows = None

        SL = self.SL[rows] if rows is not None else self.SL
        SH = self.SH[rows] if rows is not None else self.SH
        BNDP = self.BNDP[rows] if rows is not None else self.BNDP
        LOG = self.LOG[rows] if rows is not None else self.LOG
        ODDS = self.ODDS[rows] if rows is not None else self.ODDS

        dmask_lo = dval_lo = dmask_hi = dval_hi = np.uint64(0)
        for dd, v in cond_dets:
            c = self.didx[dd]
            if c < 64:
                bit = np.uint64(1) << np.uint64(c)
                dmask_lo |= bit
                if v:
                    dval_lo |= bit
            else:
                bit = np.uint64(1) << np.uint64(c - 64)
                dmask_hi |= bit
                if v:
                    dval_hi |= bit
        bmask = bval = np.uint64(0)
        for k, v in cond_bnd:
            c = self.sidx[k]
            bit = np.uint64(1) << np.uint64(c)
            bmask |= bit
            if v:
                bval |= bit
        mask = (SL & dmask_lo) == dval_lo
        if dmask_hi:
            mask &= (SH & dmask_hi) == dval_hi
        if bmask:
            mask &= (BNDP & bmask) == bval
        pr = ODDS[mask]
        lg = LOG[mask]
        w0 = float(pr[lg == 0].sum())
        w1 = float(pr[lg == 1].sum())
        res = (w0, w1) if split else (w0 + w1)
        if not fullscan:
            self.mcache[ckey] = res
        return res


def finalize_decision(p0: float, p1: float):
    tot = p0 + p1
    if tot <= 0:
        raise ValueError("zero evidence")
    p0n, p1n = p0 / tot, p1 / tot
    tie = abs(p0n - p1n) <= pd.EPS
    label = 0 if (tie or p0n >= p1n) else 1
    return dict(label=label, p0=p0n, p1=p1n, tie=bool(tie))


def decide_mixed(DX_dec, DZ_dec, az, ax, bz, bx, known_onset, fullscan: bool = False):
    """Exact unframed (frame=None) posterior where X-sector uses DX_dec and Z-sector uses DZ_dec.
    Either DX_dec or DZ_dec can be Indexed (1 erasure), Indexed2 (2 erasures), or NoErasureSector (0 erasures).
    """
    az_t = tuple(sorted(az.items()))
    bz_t = tuple(sorted(bz.items()))
    ax_t = tuple(sorted(ax.items()))
    bx_t = tuple(sorted(bx.items()))
    onsets = (known_onset,) if known_onset is not None else (1, 2)

    p0 = p1 = 0.0
    for o in onsets:
        if isinstance(DX_dec, NoErasureSector):
            q0, q1 = DX_dec.marginal(az_t, bz_t, True, fullscan=fullscan)
        else:
            q0, q1 = (
                DX_dec._marginal_fullscan("X", az_t, bz_t, None, o, True)
                if fullscan
                else DX_dec._marginal("X", az_t, bz_t, None, o, True)
            )
        if known_onset is not None and not fullscan:
            # Under known onset, Z-sector marginal r > 0 cancels identically from p0/(p0+p1)
            r = 1.0
        elif isinstance(DZ_dec, NoErasureSector):
            r = DZ_dec.marginal(ax_t, bx_t, False, fullscan=fullscan)
        else:
            r = (
                DZ_dec._marginal_fullscan("Z", ax_t, bx_t, None, o, False)
                if fullscan
                else DZ_dec._marginal("Z", ax_t, bx_t, None, o, False)
            )
        p0 += r * q0
        p1 += r * q1
    return finalize_decision(p0, p1)


def run_target(name: str, max_configs: int = 0):
    start = time.time()
    cfg = TARGETS[name]
    patch_name = cfg["patch"]
    qA, qB = cfg["qubits"]
    patch_path = ensure_patch(patch_name)
    code = CorrectedPatchCode(patch_path)

    # Load verified exact unframed zero-erasure background G(empty) from 15121ec
    g0_data = json.loads((GHOST_DIR / "results" / "zero_erasure_background.json").read_text())
    G0_unframed = g0_data[patch_name]["unframed"]

    D2 = Indexed2(code, qA, qB)
    DA = Indexed(code, qA)
    DB = Indexed(code, qB)
    Z0 = NoErasureSector(DA, "Z")  # 0 erasures in Z-sector (for X-only species!)

    # Channels:
    #   XX_unk, XX_kno : X_A + X_B (both X-sector, Z-sector has 0 erasures -> Z0)
    #   XZ_unk, XZ_kno : X_A + Z_B (X-sector has qA -> DA, Z-sector has qB -> DB)
    #   XA_unk, XA_kno : single X_A (X-sector has qA -> DA, Z-sector has 0 erasures -> Z0)
    #   XB_unk, XB_kno : single X_B (X-sector has qB -> DB, Z-sector has 0 erasures -> Z0)
    chans = ("XX_unk", "XX_kno", "XZ_unk", "XZ_kno", "XA_unk", "XA_kno", "XB_unk", "XB_kno")
    acc = {ch: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for ch in chans}
    counts_cfg = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)
    h = hashlib.sha256()
    check_mod = 5 if max_configs else 5003

    for cid, k, extra in prior.config_stream(pool):
        if max_configs and cid >= max_configs:
            break
        h.update((json.dumps([cid, k, extra], separators=(",", ":")) + "\n").encode())
        counts_cfg[k] += 1

        # 1. Same-Species X_A + X_B (8 variants)
        for onset, vxA, vxB in VARIANTS_XX:
            loss = ([("X", qA, onset)] if vxA else []) + ([("X", qB, onset)] if vxB else [])
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
            bx = {kk: dx[kk, 0] ^ dx[kk, 1] ^ dx[kk, 2] for kk in D2.s.XSTABS}
            taz = {d: v for d, v in dz.items() if d[1] in (3, 4)}
            tax = {d: v for d, v in dx.items() if d[1] in (3, 4)}
            for ch, ko in (("XX_unk", None), ("XX_kno", onset)):
                dt = decide_mixed(D2, Z0, taz, tax, bz, bx, ko)
                dk = decide_mixed(D2, Z0, dz, dx, {}, {}, ko)
                acc[ch]["thin"][k] += prior.cred(dt, truth) / 8.0
                acc[ch]["thick"][k] += prior.cred(dk, truth) / 8.0
                if cid % check_mod == 0 and cid > 0 and onset == 1 and vxA == 1 and vxB == 1:
                    rt = decide_mixed(D2, Z0, taz, tax, bz, bx, ko, fullscan=True)
                    rk = decide_mixed(D2, Z0, dz, dx, {}, {}, ko, fullscan=True)
                    for r_ref, r_fast in ((rt, dt), (rk, dk)):
                        checks["direct_fullscan_checks"] += 1
                        checks["direct_fullscan_mismatches"] += not same(r_ref, r_fast)
                        checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(r_ref["p0"] - r_fast["p0"]))

        # 2. Opposite-Species X_A + Z_B (8 variants)
        for onset, vxA, vzB in VARIANTS_XZ:
            loss = ([("X", qA, onset)] if vxA else []) + ([("Z", qB, onset)] if vzB else [])
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DA.s.ZSTABS}
            bx = {kk: dx[kk, 0] ^ dx[kk, 1] ^ dx[kk, 2] for kk in DB.s.XSTABS}
            taz = {d: v for d, v in dz.items() if d[1] in (3, 4)}
            tax = {d: v for d, v in dx.items() if d[1] in (3, 4)}
            for ch, ko in (("XZ_unk", None), ("XZ_kno", onset)):
                dt = decide_mixed(DA, DB, taz, tax, bz, bx, ko)
                dk = decide_mixed(DA, DB, dz, dx, {}, {}, ko)
                acc[ch]["thin"][k] += prior.cred(dt, truth) / 8.0
                acc[ch]["thick"][k] += prior.cred(dk, truth) / 8.0
                if cid % check_mod == 0 and cid > 0 and onset == 1 and vxA == 1 and vzB == 1:
                    rt = decide_mixed(DA, DB, taz, tax, bz, bx, ko, fullscan=True)
                    rk = decide_mixed(DA, DB, dz, dx, {}, {}, ko, fullscan=True)
                    for r_ref, r_fast in ((rt, dt), (rk, dk)):
                        checks["direct_fullscan_checks"] += 1
                        checks["direct_fullscan_mismatches"] += not same(r_ref, r_fast)
                        checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(r_ref["p0"] - r_fast["p0"]))

        # 3. Single X_A (4 variants)
        for onset, vx in VARIANTS_X1:
            loss = [("X", qA, onset)] if vx else []
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DA.s.ZSTABS}
            bx = {kk: dx[kk, 0] ^ dx[kk, 1] ^ dx[kk, 2] for kk in DA.s.XSTABS}
            taz = {d: v for d, v in dz.items() if d[1] in (3, 4)}
            tax = {d: v for d, v in dx.items() if d[1] in (3, 4)}
            for ch, ko in (("XA_unk", None), ("XA_kno", onset)):
                dt = decide_mixed(DA, Z0, taz, tax, bz, bx, ko)
                dk = decide_mixed(DA, Z0, dz, dx, {}, {}, ko)
                acc[ch]["thin"][k] += prior.cred(dt, truth) / 4.0
                acc[ch]["thick"][k] += prior.cred(dk, truth) / 4.0

        # 4. Single X_B (4 variants)
        for onset, vx in VARIANTS_X1:
            loss = [("X", qB, onset)] if vx else []
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DB.s.ZSTABS}
            bx = {kk: dx[kk, 0] ^ dx[kk, 1] ^ dx[kk, 2] for kk in DB.s.XSTABS}
            taz = {d: v for d, v in dz.items() if d[1] in (3, 4)}
            tax = {d: v for d, v in dx.items() if d[1] in (3, 4)}
            for ch, ko in (("XB_unk", None), ("XB_kno", onset)):
                dt = decide_mixed(DB, Z0, taz, tax, bz, bx, ko)
                dk = decide_mixed(DB, Z0, dz, dx, {}, {}, ko)
                acc[ch]["thin"][k] += prior.cred(dt, truth) / 4.0
                acc[ch]["thick"][k] += prior.cred(dk, truth) / 4.0

        for DD in (D2, DA, DB):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if len(Z0.mcache) > 400000:
            Z0.mcache.clear()
        if cid % 20000 == 0:
            print(f"MIXED {name} cid={cid} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts_cfg, weights))

    gains = {}
    gains_by_k = {}
    for ch in chans:
        by_k = [100.0 * (acc[ch]["thick"][k] - acc[ch]["thin"][k]) * weights[k] / mass for k in range(3)]
        gains_by_k[ch] = by_k
        gains[ch] = sum(by_k)

    def summarize(tag):
        gXX = gains[f"XX_{tag}"]
        gXZ = gains[f"XZ_{tag}"]
        gXA = gains[f"XA_{tag}"]
        gXB = gains[f"XB_{tag}"]
        g0 = G0_unframed
        # Same-species background-subtracted
        xx_net = gXX - g0
        xa_net = gXA - g0
        xb_net = gXB - g0
        dG_xx = xx_net - (xa_net + xb_net)
        R_xx = xx_net / (xa_net + xb_net) if abs(xa_net + xb_net) > 1e-12 else None
        # Opposite-species cross-talk (Z_B alone has G(Z_B) = G0 on logical_Z)
        xz_net = gXZ - g0
        dG_xz = gXZ - gXA
        R_xz = xz_net / xa_net if abs(xa_net) > 1e-12 else None
        return dict(
            G0_unframed_pp=g0,
            G_XA_pp=gXA, G_XB_pp=gXB, G_XX_pp=gXX, G_XZ_pp=gXZ,
            same_species_XX=dict(
                net_sum_pp=xa_net + xb_net, net_XX_pp=xx_net,
                dG_true_pp=dG_xx, R_true=R_xx, by_k_pp=gains_by_k[f"XX_{tag}"],
            ),
            opposite_species_XZ=dict(
                net_XA_pp=xa_net, net_XZ_pp=xz_net,
                dG_cross_pp=dG_xz, R_cross=R_xz, by_k_pp=gains_by_k[f"XZ_{tag}"],
            ),
        )

    out = dict(
        pair=name, patch=patch_name, regime=cfg["regime"], qubits=[qA, qB],
        n_qubits=code.NDATA, configs_by_weight=counts_cfg,
        config_stream_sha256=h.hexdigest(),
        unknown_t0=summarize("unk"),
        known_t0=summarize("kno"),
        validation=checks, elapsed_seconds=round(time.time() - start, 2),
    )
    if not max_configs:
        out_path = OUT_DIR / f"{name}_mixed_species.json"
        out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"COMPLETE MIXED {name} ({'SELFTEST' if max_configs else 'FULL'}) in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for tag, key in (("UNK_t0", "unknown_t0"), ("KNO_t0", "known_t0")):
        s = out[key]
        xx, xz = s["same_species_XX"], s["opposite_species_XZ"]
        print(
            f"  [{tag}] Same(X+X): R_true={xx['R_true']} (dG={xx['dG_true_pp']:+.6f}, k={[round(x,6) for x in xx['by_k_pp']]}) | "
            f"Opp(X+Z): R_cross={xz['R_cross']} (dG_cross={xz['dG_cross_pp']:+.6f})",
            flush=True,
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--target", choices=list(TARGETS))
    args = ap.parse_args()
    if args.selftest:
        run_target("Pen_touch", max_configs=20)
    elif args.target:
        run_target(args.target)
