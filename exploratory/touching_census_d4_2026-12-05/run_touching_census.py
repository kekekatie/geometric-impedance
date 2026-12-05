"""Touching-Pair Census runner for experiment/touching-census-d4-2026-12-05 (frozen C1-C3).

Evaluates all 9 touching pairs on Pen_d4_mid (n=26) and a 6-pair stratified ladder
on AB_2scar (n=31) using the calibrated known-onset, unframed, background-corrected
same-species (X_A + X_B) microscope. Shares one cached w_dec=3 table per patch.
"""

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
GHOST_DIR = REPO / "exploratory" / "separated_ghost_d4_2026-11-30"
OUT_DIR = ROOT / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(GHOST_DIR))
from run_two_scar import CorrectedPatchCode, Indexed, Indexed2, ensure_patch, prior, same  # noqa: E402
from run_ghost_forensic import X_VARIANTS_1, X_VARIANTS_2, eval_arms  # noqa: E402

CENSUS = {
    "Pen_d4_mid": [
        # (qA, qB, b5, b6, ovR1, ovR12)
        (4,  9, 0, 0, 0, 1),
        (5,  9, 0, 0, 0, 1),
        (3,  9, 0, 0, 0, 3),
        (3, 13, 0, 1, 0, 4),
        (3,  5, 0, 1, 0, 5),
        (5, 13, 0, 1, 1, 5),
        (3, 11, 0, 2, 0, 4),
        (3,  4, 0, 2, 1, 5),
        (4, 11, 0, 2, 1, 5),
    ],
    "AB_2scar": [
        (5,  17, 0, 0, 0, 1),
        (10, 17, 0, 0, 0, 2),
        (5,  10, 0, 0, 0, 4),
        (12, 20, 0, 1, 1, 5),
        (5,  20, 1, 5, 0, 3),
        (5,  12, 2, 3, 0, 3),
    ],
}


def score_single(code, patch_name, q):
    out_path = OUT_DIR / f"{patch_name}_single_q{q}.json"
    if out_path.exists():
        return json.loads(out_path.read_text())
    t0 = time.time()
    D = Indexed(code, q)
    acc = {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")}
    counts = [0, 0, 0]
    pool = prior.ordinary_pool(code)
    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1
        for onset, vx in X_VARIANTS_1:
            loss = [("X", q, onset)] if vx else []
            dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D.s.ZSTABS}
            dt, dk = eval_arms(D, dz, bz, None, onset)
            acc["thin"][k] += prior.cred(dt, truth) / 4.0
            acc["thick"][k] += prior.cred(dk, truth) / 4.0
        if len(D._mcache) > 400000:
            D._mcache.clear()
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))
    by_k = [100.0 * (acc["thick"][k] - acc["thin"][k]) * weights[k] / mass for k in range(3)]
    out = dict(patch=patch_name, qubit=q, G_pp=sum(by_k), by_k_pp=by_k, elapsed_seconds=round(time.time() - t0, 2))
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"SINGLE {patch_name} q{q} in {out['elapsed_seconds']}s | G={out['G_pp']:.6f} pp", flush=True)
    return out


def score_pair(code, patch_name, G0, singles, row):
    qA, qB, b5, b6, ov1, ov12 = row
    out_path = OUT_DIR / f"{patch_name}_pair_q{qA}_q{qB}.json"
    if out_path.exists():
        return json.loads(out_path.read_text())
    t0 = time.time()
    D2 = Indexed2(code, qA, qB)
    acc = {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")}
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)
    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1
        for onset, vxA, vxB in X_VARIANTS_2:
            loss = ([("X", qA, onset)] if vxA else []) + ([("X", qB, onset)] if vxB else [])
            dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
            dt, dk = eval_arms(D2, dz, bz, None, onset)
            acc["thin"][k] += prior.cred(dt, truth) / 8.0
            acc["thick"][k] += prior.cred(dk, truth) / 8.0
            if cid % 15013 == 0 and cid > 0 and onset == 1 and vxA == 1 and vxB == 1:
                method, cache = D2._marginal_compute, D2._mcache
                D2._marginal_compute = D2._marginal_fullscan
                D2._mcache = {}
                try:
                    rt, rk = eval_arms(D2, dz, bz, None, onset)
                    for rr, fa in ((rt, dt), (rk, dk)):
                        checks["direct_fullscan_checks"] += 1
                        checks["direct_fullscan_mismatches"] += not same(rr, fa)
                        checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))
                finally:
                    D2._marginal_compute, D2._mcache = method, cache
        if len(D2._mcache) > 400000:
            D2._mcache.clear()
    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))
    by_k = [100.0 * (acc["thick"][k] - acc["thin"][k]) * weights[k] / mass for k in range(3)]
    gAB = sum(by_k)
    gA = singles[qA]["G_pp"]
    gB = singles[qB]["G_pp"]
    ab_net, a_net, b_net = gAB - G0, gA - G0, gB - G0
    dG_true = ab_net - (a_net + b_net)
    R_true = ab_net / (a_net + b_net)
    out = dict(
        patch=patch_name, qubits=[qA, qB], b5=b5, b6=b6, ovR1=ov1, ovR12=ov12,
        G0_pp=G0, G_A_pp=gA, G_B_pp=gB, G_AB_pp=gAB,
        net_sum_pp=a_net + b_net, net_AB_pp=ab_net,
        dG_true_pp=dG_true, R_true=R_true, by_k_pp=by_k,
        validation=checks, elapsed_seconds=round(time.time() - t0, 2),
    )
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"PAIR {patch_name} (q{qA},q{qB}) [b5={b5},b6={b6},ov1={ov1},ov12={ov12}] in {out['elapsed_seconds']}s | "
        f"R_true={R_true:.4f}x | dG={dG_true:+.6f} pp | checks={checks['direct_fullscan_checks']}/{checks['direct_fullscan_mismatches']}mm",
        flush=True,
    )
    return out


def run_patch(patch_name: str):
    code = CorrectedPatchCode(ensure_patch(patch_name))
    g0_data = json.loads((GHOST_DIR / "results" / "zero_erasure_background.json").read_text())
    G0 = g0_data[patch_name]["unframed"]
    rows = CENSUS[patch_name]
    unique_qs = sorted({q for r in rows for q in (r[0], r[1])})
    singles = {q: score_single(code, patch_name, q) for q in unique_qs}
    results = [score_pair(code, patch_name, G0, singles, r) for r in rows]
    print(f"\nCOMPLETE CENSUS {patch_name}: {len(results)} pairs finished!", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--patch", choices=list(CENSUS), required=True)
    args = ap.parse_args()
    run_patch(args.patch)
