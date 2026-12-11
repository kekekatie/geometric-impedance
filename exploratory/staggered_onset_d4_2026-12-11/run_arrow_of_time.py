"""Arrow-of-Time Past (t=1) vs. Live (t=3) runner for experiment/staggered-onset-d4-2026-12-11.

Evaluates all 4 ordered cells (tA, tB) in {(1,1), (3,3), (1,3), (3,1)} on:
  - Pen_d4_mid: Pen_coll (q4, q5), Pen_touch (q3, q9)
  - AB_2scar:   AB_coll2 (q10, q12), AB_touch (q5, q12)
using exact onset-matched single-scar baselines G_A(tA), G_B(tB) and G(empty) subtraction.
"""

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
GHOST_DIR = REPO / "exploratory" / "separated_ghost_d4_2026-11-30"
OUT_DIR = ROOT / "results"

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(ROOT))

from run_two_scar import CorrectedPatchCode, Indexed, ensure_patch, prior, same  # noqa: E402
from run_staggered_onset import Indexed2Staggered, PATCH_PAIRS, finalize  # noqa: E402

ARROW_CELLS = [(1, 1), (3, 3), (1, 3), (3, 1)]


def score_single_13(code, patch_name: str, q: int):
    out_path = OUT_DIR / f"{patch_name}_single_q{q}_t13.json"
    if out_path.exists():
        return json.loads(out_path.read_text())
    t0 = time.time()
    D = Indexed(code, q)
    # Build t=3 erasure signature cleanly via Indexed2Staggered? No, Indexed only preps onsets=(1,2).
    # Pass onsets=(1, 3) directly to PatchDecoder/Indexed! Wait: Indexed hardcodes super().__init__(code, site, w_dec=3, w_frame=3).
    # Even cleaner: use Indexed2Staggered with site_b=q? No, just use a tiny 1-site helper or Indexed with onsets=(1,3)!
    # Let's add unit_sig for t=3 right into D._erasure if needed!
    D._erasure[("X", 3)] = D.s.unit_sig("X", ("X", q, 3))
    acc = {o: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for o in (1, 3)}
    counts = [0, 0, 0]
    pool = prior.ordinary_pool(code)
    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1
        for o in (1, 3):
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
    for o in (1, 3):
        bk = [100.0 * (acc[o]["thick"][k] - acc[o]["thin"][k]) * weights[k] / mass for k in range(3)]
        by_o[str(o)] = dict(G_pp=sum(bk), by_k_pp=bk)
    out = dict(patch=patch_name, qubit=q, by_onset=by_o, elapsed_seconds=round(time.time() - t0, 2))
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"SINGLE_13 {patch_name} q{q} in {out['elapsed_seconds']}s | t=1: {by_o['1']['G_pp']:.6f} pp | t=3(live): {by_o['3']['G_pp']:.6f} pp", flush=True)
    return out


def score_pair_arrow(code, patch_name: str, G0: float, singles, pair_name: str, qA: int, qB: int):
    t0 = time.time()
    D2 = Indexed2Staggered(code, qA, qB, onsets=(1, 3))
    acc = {c: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for c in ARROW_CELLS}
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)

    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1
        for tA, tB in ARROW_CELLS:
            for vxA in (0, 1):
                for vxB in (0, 1):
                    loss = ([("X", qA, tA)] if vxA else []) + ([("X", qB, tB)] if vxB else [])
                    dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                    bz = tuple(sorted((kk, dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2]) for kk in D2.s.ZSTABS))
                    taz = tuple(sorted((d, v) for d, v in dz.items() if d[1] in (3, 4)))
                    dz_t = tuple(sorted(dz.items()))
                    dt = finalize(*D2.marginal_st(taz, bz, tA, tB))
                    dk = finalize(*D2.marginal_st(dz_t, (), tA, tB))
                    acc[(tA, tB)]["thin"][k] += prior.cred(dt, truth) / 4.0
                    acc[(tA, tB)]["thick"][k] += prior.cred(dk, truth) / 4.0
                    if cid % 25013 == 0 and cid > 0 and vxA == 1 and vxB == 1 and (tA, tB) in ((1, 3), (3, 1)):
                        rt = finalize(*D2.marginal_st(taz, bz, tA, tB, fullscan=True))
                        rk = finalize(*D2.marginal_st(dz_t, (), tA, tB, fullscan=True))
                        for rr, fa in ((rt, dt), (rk, dk)):
                            checks["direct_fullscan_checks"] += 1
                            checks["direct_fullscan_mismatches"] += not same(rr, fa)
                            checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))
        if len(D2._mcache) > 500000:
            D2._mcache.clear()
        if cid % 25000 == 0:
            print(f"ARROW {pair_name} cid={cid} sec={round(time.time()-t0,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))

    cells_out = {}
    for tA, tB in ARROW_CELLS:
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

    d_arrow = cells_out["(1,3)"]["dG_true_pp"] - cells_out["(3,1)"]["dG_true_pp"]
    out = dict(
        pair=pair_name, patch=patch_name, qubits=[qA, qB], G0_pp=G0,
        cells=cells_out, delta_arrow_pp=d_arrow,
        validation=checks, elapsed_seconds=round(time.time() - t0, 2),
    )
    out_path = OUT_DIR / f"{pair_name}_arrow_t13.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE ARROW {pair_name} in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for kcell, v in cells_out.items():
        print(f"  {kcell}: dG={v['dG_true_pp']:+.6f} pp | R={v['R_true']} | k={[round(x,6) for x in v['by_k_pp']]}", flush=True)
    print(f"  DELTA_ARROW (1,3)-(3,1) = {d_arrow:+.6f} pp", flush=True)


def run_patch(patch_name: str):
    code = CorrectedPatchCode(ensure_patch(patch_name))
    g0_data = json.loads((GHOST_DIR / "results" / "zero_erasure_background.json").read_text())
    G0 = g0_data[patch_name]["unframed"]
    pairs = PATCH_PAIRS[patch_name]
    unique_qs = sorted({q for _, qa, qb in pairs for q in (qa, qb)})
    singles = {q: score_single_13(code, patch_name, q) for q in unique_qs}
    for pname, qa, qb in pairs:
        score_pair_arrow(code, patch_name, G0, singles, pname, qa, qb)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--patch", choices=list(PATCH_PAIRS), required=True)
    args = ap.parse_args()
    run_patch(args.patch)
