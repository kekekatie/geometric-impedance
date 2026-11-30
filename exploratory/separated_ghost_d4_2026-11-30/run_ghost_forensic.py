"""Fast exact forensic dissector for the Separated-Control Ghost (Pen_sep & AB_sep).

Evaluates pair(qA, qB), single(qA), and single(qB) on the EXACT same config_stream
under Known-t0 for BOTH:
  - framed   (frame = frames[0], reproducing 16832d2 to 15 decimal places)
  - unframed (frame = None, testing Suspect G1: global committed-frame coupling)

Records exact per-config excess dG(cid) = g_AB(cid) - (g_A(cid) + g_B(cid)),
classifies every excess-driving k=2 config spatially (split_A_B vs same-scar vs remote),
and decomposes thin vs thick credit movements.
"""

import argparse
import collections as C
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
OUT_DIR = ROOT / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(TWO_DIR))
import run_two_scar as two  # noqa: E402
import run_known_t0_ablation as kt0  # noqa: E402
from run_two_scar import CorrectedPatchCode, Indexed, Indexed2, ensure_patch, prior, same  # noqa: E402
import patch_decoder as pd  # noqa: E402

TARGETS = {
    "Pen_sep": dict(patch="Pen_d4_mid", qubits=(9, 11)),
    "AB_sep":  dict(patch="AB_2scar",   qubits=(12, 18)),
}

# Under known t0, Z-erasure bits (vzA, vzB) never affect DZ, truth, or frames[0],
# and the Z-sector marginal cancels identically from p0/(p0+p1).
# Evaluating the 8 X-sector variants (pair) / 4 X-sector variants (single) is exact;
# full-table spot checks explicitly verify all 32 / 8 variants with verify_z=True.
X_VARIANTS_2 = [(o, vxA, vxB) for o in (1, 2) for vxA in (0, 1) for vxB in (0, 1)]
X_VARIANTS_1 = [(o, vx) for o in (1, 2) for vx in (0, 1)]


def decide_t0(D, az, bz, frame_val, onset: int):
    q0, q1 = D._marginal("X", tuple(sorted(az.items())), tuple(sorted(bz.items())), frame_val, onset, True)
    tot = q0 + q1
    if tot <= 0:
        raise ValueError("zero evidence")
    p0n, p1n = q0 / tot, q1 / tot
    tie = abs(p0n - p1n) <= pd.EPS
    label = 0 if (tie or p0n >= p1n) else 1
    return dict(label=label, p0=p0n, p1=p1n, tie=bool(tie))


def eval_arms(D, dz, bz, frame_val, onset: int):
    thin_az = {d: v for d, v in dz.items() if d[1] in (3, 4)}
    d_thin = decide_t0(D, thin_az, bz, frame_val, onset)
    d_thick = decide_t0(D, dz, {}, frame_val, onset)
    return d_thin, d_thick


def build_qubit_zones(code: CorrectedPatchCode, qA: int, qB: int):
    d = code.json
    hz = [{j for j, v in enumerate(r) if v} for r in d["HZ"]]

    def rings_for(q):
        r1 = {i for i, s in enumerate(hz) if q in s}
        r1_qs = set().union(*(hz[i] for i in r1))
        r2 = {i for i, s in enumerate(hz) if i not in r1 and (s & r1_qs)}
        r2_qs = set().union(*(hz[i] for i in r2))
        return r1, r2, r1_qs, (r1_qs | r2_qs)

    r1A, r2A, qs1A, qs12A = rings_for(qA)
    r1B, r2B, qs1B, qs12B = rings_for(qB)

    def fault_zone(f):
        ptype, idx, t = f
        if ptype in ("X", "Z"):
            inA = idx in qs12A
            inB = idx in qs12B
            if inA and inB:
                return "both_R12"
            if inA:
                return "near_A_R1" if idx in qs1A else "near_A_R2"
            if inB:
                return "near_B_R1" if idx in qs1B else "near_B_R2"
            return "remote"
        elif ptype == "MZ":
            zi = idx - len(d["HX"])
            if zi in r1A:
                return "near_A_R1"
            if zi in r2A:
                return "near_A_R2"
            if zi in r1B:
                return "near_B_R1"
            if zi in r2B:
                return "near_B_R2"
            return "remote"
        else:
            return "X_meas"

    def classify_pair(extra):
        if len(extra) != 2:
            return f"k={len(extra)}"
        zs = [fault_zone(f) for f in extra]
        side = lambda z: "A" if z.startswith("near_A") else ("B" if z.startswith("near_B") else z)
        s0, s1 = side(zs[0]), side(zs[1])
        if {s0, s1} == {"A", "B"}:
            return "split_A_B"
        if s0 == "A" and s1 == "A":
            return "both_near_A"
        if s0 == "B" and s1 == "B":
            return "both_near_B"
        if "both_R12" in (s0, s1):
            return "shared_boundary_qubit"
        return f"other({s0},{s1})"

    return fault_zone, classify_pair, hz


def run_target(name: str, max_configs: int = 0):
    start = time.time()
    cfg = TARGETS[name]
    patch_name = cfg["patch"]
    qA, qB = cfg["qubits"]
    patch_path = ensure_patch(patch_name)
    code = CorrectedPatchCode(patch_path)
    fault_zone, classify_pair, hz = build_qubit_zones(code, qA, qB)

    # Share the cached w_dec=3 tables across all 3 decoders via CorrectedPatchCode!
    D2 = Indexed2(code, qA, qB)
    DA = Indexed(code, qA)
    DB = Indexed(code, qB)

    modes = ("framed", "unframed")
    # Per-mode credit accumulators by k: [k0, k1, k2]
    acc = {
        m: {
            who: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")}
            for who in ("AB", "A", "B")
        }
        for m in modes
    }
    counts_cfg = [0, 0, 0]
    zone_dG = {m: C.defaultdict(float) for m in modes}
    zone_cnt = {m: C.Counter() for m in modes}
    thin_vs_thick = {m: dict(d_thick=0.0, d_thin=0.0) for m in modes}
    top_cfgs = {m: [] for m in modes}  # store all nonzero configs (k, dg, d_thick, d_thin, zone, extra, gAB, gA, gB)

    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)
    h = hashlib.sha256()
    check_mod = 5 if max_configs else 5003

    for cid, k, extra in prior.config_stream(pool):
        if max_configs and cid >= max_configs:
            break
        h.update((json.dumps([cid, k, extra], separators=(",", ":")) + "\n").encode())
        counts_cfg[k] += 1

        # Per-config mean credits (in [0, 1]) for AB, A, B under framed & unframed
        c_cfg = {m: {who: dict(thin=0.0, thick=0.0) for who in ("AB", "A", "B")} for m in modes}

        # 1. Pair (qA, qB): 8 X-sector variants (each represents 4 identical Z-sector variants)
        for onset, vxA, vxB in X_VARIANTS_2:
            loss = ([("X", qA, onset)] if vxA else []) + ([("X", qB, onset)] if vxB else [])
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
            f0 = D2.observed_frames(dz, dx)[0]
            for m, fv in (("framed", f0), ("unframed", None)):
                dt, dk = eval_arms(D2, dz, bz, fv, onset)
                c_cfg[m]["AB"]["thin"] += prior.cred(dt, truth) / 8.0
                c_cfg[m]["AB"]["thick"] += prior.cred(dk, truth) / 8.0

        # 2. Single qA: 4 X-sector variants
        for onset, vx in X_VARIANTS_1:
            loss = [("X", qA, onset)] if vx else []
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DA.s.ZSTABS}
            f0 = DA.observed_frames(dz, dx)[0]
            for m, fv in (("framed", f0), ("unframed", None)):
                dt, dk = eval_arms(DA, dz, bz, fv, onset)
                c_cfg[m]["A"]["thin"] += prior.cred(dt, truth) / 4.0
                c_cfg[m]["A"]["thick"] += prior.cred(dk, truth) / 4.0

        # 3. Single qB: 4 X-sector variants
        for onset, vx in X_VARIANTS_1:
            loss = [("X", qB, onset)] if vx else []
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DB.s.ZSTABS}
            f0 = DB.observed_frames(dz, dx)[0]
            for m, fv in (("framed", f0), ("unframed", None)):
                dt, dk = eval_arms(DB, dz, bz, fv, onset)
                c_cfg[m]["B"]["thin"] += prior.cred(dt, truth) / 4.0
                c_cfg[m]["B"]["thick"] += prior.cred(dk, truth) / 4.0

        for m in modes:
            for who in ("AB", "A", "B"):
                for arm in ("thin", "thick"):
                    acc[m][who][arm][k] += c_cfg[m][who][arm]
            gAB = c_cfg[m]["AB"]["thick"] - c_cfg[m]["AB"]["thin"]
            gA = c_cfg[m]["A"]["thick"] - c_cfg[m]["A"]["thin"]
            gB = c_cfg[m]["B"]["thick"] - c_cfg[m]["B"]["thin"]
            dg = gAB - (gA + gB)
            if abs(dg) > 1e-12:
                # Decompose dg = (thick_AB - (thick_A + thick_B - 1)) - (thin_AB - (thin_A + thin_B - 1))
                d_thick = c_cfg[m]["AB"]["thick"] - (c_cfg[m]["A"]["thick"] + c_cfg[m]["B"]["thick"] - 1.0)
                d_thin = (c_cfg[m]["A"]["thin"] + c_cfg[m]["B"]["thin"] - 1.0) - c_cfg[m]["AB"]["thin"]
                zcat = classify_pair(extra)
                zone_dG[m][zcat] += dg * (prior.ODDS ** k)
                zone_cnt[m][zcat] += 1
                thin_vs_thick[m]["d_thick"] += d_thick * (prior.ODDS ** k)
                thin_vs_thick[m]["d_thin"] += d_thin * (prior.ODDS ** k)
                top_cfgs[m].append((dg, k, d_thick, d_thin, zcat, extra, gAB, gA, gB))

        # Full-table + Z-sector spot check across a Z-erasure variant too!
        if cid % check_mod == 0 and cid > 0:
            onset, vxA, vzA, vxB, vzB = 1, 1, 1, 1, 1
            loss = [("X", qA, onset), ("Z", qA, onset), ("X", qB, onset), ("Z", qB, onset)]
            dz, dx, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
            bx = {kk: dx[kk, 0] ^ dx[kk, 1] ^ dx[kk, 2] for kk in D2.s.XSTABS}
            frames = D2.observed_frames(dz, dx)
            thin_az = {d: v for d, v in dz.items() if d[1] in (3, 4)}
            thin_ax = {d: v for d, v in dx.items() if d[1] in (3, 4)}
            method, cache = D2._marginal_compute, D2._mcache
            D2._marginal_compute = D2._marginal_fullscan
            D2._mcache = {}
            try:
                # Check framed thin & thick with verify_z=True
                rr_t = kt0.decide_known_t0(D2, thin_az, thin_ax, bz, bx, frames, onset, verify_z=True)
                rr_k = kt0.decide_known_t0(D2, dz, dx, {}, {}, frames, onset, verify_z=True)
                D2._marginal_compute, D2._mcache = method, cache
                fa_t, fa_k = eval_arms(D2, dz, bz, frames[0], onset)
                for rr, fa in ((rr_t, fa_t), (rr_k, fa_k)):
                    checks["direct_fullscan_checks"] += 1
                    checks["direct_fullscan_mismatches"] += not same(rr, fa)
                    checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))
            finally:
                D2._marginal_compute, D2._mcache = method, cache

        for DD in (D2, DA, DB):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if cid % 20000 == 0:
            print(f"GHOST {name} cid={cid} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts_cfg, weights))

    summary = {}
    for m in modes:
        def gain_pp(who):
            num = sum((acc[m][who]["thick"][k] - acc[m][who]["thin"][k]) * weights[k] for k in range(3))
            return 100.0 * num / mass

        gAB = gain_pp("AB")
        gA = gain_pp("A")
        gB = gain_pp("B")
        dG = gAB - (gA + gB)
        R = gAB / (gA + gB) if abs(gA + gB) > 1e-12 else None

        zones_out = {
            z: dict(
                n_configs=zone_cnt[m][z],
                dG_pp=100.0 * val / mass,
                pct_of_dG=100.0 * (100.0 * val / mass) / dG if abs(dG) > 1e-12 else None,
            )
            for z, val in sorted(zone_dG[m].items(), key=lambda x: -abs(x[1]))
        }
        d_thick_pp = 100.0 * thin_vs_thick[m]["d_thick"] / mass
        d_thin_pp = 100.0 * thin_vs_thick[m]["d_thin"] / mass

        sorted_top = sorted(top_cfgs[m], key=lambda x: -abs(x[0]))[:15]
        top_list = []
        for dg, kk, dthk, dthn, zcat, ext, gab_c, ga_c, gb_c in sorted_top:
            top_list.append(
                dict(
                    k=kk,
                    zone=zcat,
                    dg_pp=100.0 * dg * weights[kk] / mass,
                    pct_of_dG=100.0 * (100.0 * dg * weights[kk] / mass) / dG if abs(dG) > 1e-12 else None,
                    d_thick_raw=dthk,
                    d_thin_raw=dthn,
                    gAB_raw=gab_c, gA_raw=ga_c, gB_raw=gb_c,
                    faults=[
                        dict(pauli=f[0], idx=f[1], round=f[2], zone=fault_zone(f))
                        for f in ext
                    ],
                )
            )

        summary[m] = dict(
            G_A_pp=gA, G_B_pp=gB, G_sum_pp=gA + gB, G_AB_pp=gAB,
            dG_pp=dG, R_AB=R,
            d_thick_contribution_pp=d_thick_pp,
            d_thin_contribution_pp=d_thin_pp,
            pct_from_thin_failure=100.0 * d_thin_pp / dG if abs(dG) > 1e-12 else None,
            pct_from_thick_boost=100.0 * d_thick_pp / dG if abs(dG) > 1e-12 else None,
            nonzero_configs=len(top_cfgs[m]),
            by_zone=zones_out,
            top_configs=top_list,
        )

    out = dict(
        pair=name, patch=patch_name, qubits=[qA, qB], n_qubits=code.NDATA,
        configs_by_weight=counts_cfg, config_stream_sha256=h.hexdigest(),
        modes=summary, validation=checks, elapsed_seconds=round(time.time() - start, 2),
    )
    if not max_configs:
        out_path = OUT_DIR / f"{name}_ghost_forensic.json"
        out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"COMPLETE GHOST {name} ({'SELFTEST' if max_configs else 'FULL'}) in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for m in modes:
        s = summary[m]
        print(
            f"  [{m:8s}] sum={s['G_sum_pp']:.6f} AB={s['G_AB_pp']:.6f} dG={s['dG_pp']:+.6f} R={s['R_AB']} | "
            f"from_thin={s['pct_from_thin_failure']}% from_thick={s['pct_from_thick_boost']}% | "
            f"zones={[(z, v['n_configs'], round(v['pct_of_dG'],1) if v['pct_of_dG'] else None) for z, v in s['by_zone'].items()]}",
            flush=True,
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--target", choices=list(TARGETS))
    args = ap.parse_args()
    if args.selftest:
        run_target("Pen_sep", max_configs=20)
    elif args.target:
        run_target(args.target)
