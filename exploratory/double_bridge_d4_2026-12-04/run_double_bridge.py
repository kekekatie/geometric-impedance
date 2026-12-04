"""Fast Known-t0, unframed, background-corrected runner for Claude's {4:2} Double-Bridge
Collision Test: AB_2scar (q10, q12) [b4=2, b5=7, ovR1=1, ovR12=5] vs. AB_coll (q10, q20) [b4=1].
"""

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


def run_double_bridge():
    start = time.time()
    patch_name = "AB_2scar"
    qA, qB = 10, 12
    code = CorrectedPatchCode(ensure_patch(patch_name))
    g0_data = json.loads((GHOST_DIR / "results" / "zero_erasure_background.json").read_text())
    G0 = g0_data[patch_name]["unframed"]

    D2 = Indexed2(code, qA, qB)
    DA = Indexed(code, qA)
    DB = Indexed(code, qB)

    acc = {who: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for who in ("AB", "A", "B")}
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)
    h = hashlib.sha256()

    for cid, k, extra in prior.config_stream(pool):
        h.update((json.dumps([cid, k, extra], separators=(",", ":")) + "\n").encode())
        counts[k] += 1

        for onset, vxA, vxB in X_VARIANTS_2:
            loss = ([("X", qA, onset)] if vxA else []) + ([("X", qB, onset)] if vxB else [])
            dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
            dt, dk = eval_arms(D2, dz, bz, None, onset)
            acc["AB"]["thin"][k] += prior.cred(dt, truth) / 8.0
            acc["AB"]["thick"][k] += prior.cred(dk, truth) / 8.0

            if cid % 5003 == 0 and cid > 0 and onset == 1 and vxA == 1 and vxB == 1:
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

        for who, DD, q in (("A", DA, qA), ("B", DB, qB)):
            for onset, vx in X_VARIANTS_1:
                loss = [("X", q, onset)] if vx else []
                dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DD.s.ZSTABS}
                dt, dk = eval_arms(DD, dz, bz, None, onset)
                acc[who]["thin"][k] += prior.cred(dt, truth) / 4.0
                acc[who]["thick"][k] += prior.cred(dk, truth) / 4.0

        for DD in (D2, DA, DB):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if cid % 20000 == 0:
            print(f"COLL2 AB(q10,q12) cid={cid} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))
    by_k = {
        who: [100.0 * (acc[who]["thick"][k] - acc[who]["thin"][k]) * weights[k] / mass for k in range(3)]
        for who in ("AB", "A", "B")
    }
    gAB, gA, gB = sum(by_k["AB"]), sum(by_k["A"]), sum(by_k["B"])
    ab_net, a_net, b_net = gAB - G0, gA - G0, gB - G0
    dG_true = ab_net - (a_net + b_net)
    R_true = ab_net / (a_net + b_net)

    out = dict(
        pair="AB_coll2", patch=patch_name, qubits=[qA, qB],
        bridges=dict(b4=2, b5=7, b6=5), ovR1=1, ovR12=5,
        G0_unframed_pp=G0,
        G_A_pp=gA, G_B_pp=gB, G_AB_pp=gAB,
        net_sum_pp=a_net + b_net, net_AB_pp=ab_net,
        dG_true_pp=dG_true, R_true=R_true,
        AB_by_k_pp=by_k["AB"], A_by_k_pp=by_k["A"], B_by_k_pp=by_k["B"],
        config_stream_sha256=h.hexdigest(),
        validation=checks, elapsed_seconds=round(time.time() - start, 2),
    )
    out_path = OUT_DIR / "AB_coll2_result.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"COMPLETE AB_coll2 (q10,q12) in {out['elapsed_seconds']}s | "
        f"net_sum={a_net+b_net:.6f} pp | net_AB={ab_net:.6f} pp | "
        f"dG_true={dG_true:+.6f} pp | R_true={R_true:.3f}x | "
        f"AB_by_k={[round(x,6) for x in by_k['AB']]} | checks={checks}",
        flush=True,
    )


if __name__ == "__main__":
    run_double_bridge()
