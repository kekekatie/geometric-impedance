"""Astra's Forensic Addendum for experiment/staggered-onset-d4-2026-12-11:
  1. Hidden-Seesaw Check on delta_order = 0 (Pen_coll and AB_coll2):
     Lines up every matched config cid under (tA=1, tB=2) vs (tA=2, tB=1),
     tallying gross positive and gross negative per-config differences separately
     for BOTH raw g_AB(1,2) - g_AB(2,1) AND interaction dg_true(1,2) - dg_true(2,1).
  2. Pen_coll (1,1) vs (2,2) Clue (+0.000206 pp):
     Extracts the exact configs where q4(t=1) != q4(t=2) and where Pen_coll
     g_AB(1,1) != g_AB(2,2) or g_AB(1,2) != g_AB(2,1), checking whether they
     involve the live-archive boundary (t=2 adjacent to t=3).
"""

import argparse
import collections as C
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
OUT_DIR = ROOT / "results"

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(ROOT))

from run_two_scar import CorrectedPatchCode, Indexed, ensure_patch, prior, same  # noqa: E402
from run_staggered_onset import Indexed2Staggered, finalize  # noqa: E402

TARGETS = {
    "Pen_coll": dict(patch="Pen_d4_mid", qubits=(4, 5)),
    "AB_coll2": dict(patch="AB_2scar",   qubits=(10, 12)),
}


def run_forensic(name: str):
    start = time.time()
    cfg = TARGETS[name]
    patch_name = cfg["patch"]
    qA, qB = cfg["qubits"]
    code = CorrectedPatchCode(ensure_patch(patch_name))
    hz = [{j for j, v in enumerate(r) if v} for r in code.json["HZ"]]
    nx = len(code.json["HX"])

    DA = Indexed(code, qA)
    DB = Indexed(code, qB)
    D2 = Indexed2Staggered(code, qA, qB)
    pool = prior.ordinary_pool(code)

    def fmt_faults(extra):
        out = []
        for ptype, idx, t in extra:
            if ptype == "X":
                zf = [f"Z{zi}" for zi, s in enumerate(hz) if idx in s]
                out.append(f"X{idx}@t{t}({','.join(zf)})")
            elif ptype == "MZ":
                out.append(f"MZ{idx-nx}@t{t}")
            else:
                out.append(f"{ptype}{idx}@t{t}")
        return out

    def make_tally():
        return dict(nonzero=0, pos=0, neg=0, sum_pos_w=0.0, sum_neg_w=0.0, examples_pos=[], examples_neg=[])

    tallies = {
        "order_dG": make_tally(),      # dg_true(1,2) - dg_true(2,1) = [gAB(1,2)-gAB(2,1)] - [(gA1-gA2)-(gB1-gB2)]
        "order_gAB": make_tally(),     # gAB(1,2) - gAB(2,1)
        "sim_11_vs_22_dG": make_tally(),   # dg_true(2,2) - dg_true(1,1)
        "sim_11_vs_22_gAB": make_tally(),  # gAB(2,2) - gAB(1,1)
        "single_A_1_vs_2": make_tally(),   # gA(1) - gA(2)
        "single_B_1_vs_2": make_tally(),   # gB(1) - gB(2)
    }
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)

    def record(key, val, cid, k, extra, detail):
        if abs(val) <= 1e-12:
            return
        t = tallies[key]
        w = prior.ODDS ** k
        t["nonzero"] += 1
        rec = dict(cid=cid, k=k, val=round(val, 6), faults=fmt_faults(extra), **detail)
        if val > 0:
            t["pos"] += 1
            t["sum_pos_w"] += val * w
            if len(t["examples_pos"]) < 10:
                t["examples_pos"].append(rec)
        else:
            t["neg"] += 1
            t["sum_neg_w"] += val * w
            if len(t["examples_neg"]) < 10:
                t["examples_neg"].append(rec)

    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1

        # Singles qA, qB at t=1 and t=2
        gA = {}
        gB = {}
        for who_g, D, q in ((gA, DA, qA), (gB, DB, qB)):
            for o in (1, 2):
                g = 0.0
                for vx in (0, 1):
                    loss = [("X", q, o)] if vx else []
                    dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                    bz = tuple(sorted((kk, dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2]) for kk in D.s.ZSTABS))
                    taz = tuple(sorted((d, v) for d, v in dz.items() if d[1] in (3, 4)))
                    dz_t = tuple(sorted(dz.items()))
                    dt = finalize(*D._marginal("X", taz, bz, None, o, True))
                    dk = finalize(*D._marginal("X", dz_t, (), None, o, True))
                    g += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 2.0
                who_g[o] = g

        # Pairs at (1,1), (2,2), (1,2), (2,1)
        gAB = {}
        for tA, tB in ((1, 1), (2, 2), (1, 2), (2, 1)):
            g = 0.0
            for vxA in (0, 1):
                for vxB in (0, 1):
                    loss = ([("X", qA, tA)] if vxA else []) + ([("X", qB, tB)] if vxB else [])
                    dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                    bz = tuple(sorted((kk, dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2]) for kk in D2.s.ZSTABS))
                    taz = tuple(sorted((d, v) for d, v in dz.items() if d[1] in (3, 4)))
                    dz_t = tuple(sorted(dz.items()))
                    dt = finalize(*D2.marginal_st(taz, bz, tA, tB))
                    dk = finalize(*D2.marginal_st(dz_t, (), tA, tB))
                    g += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 4.0
                    if cid % 25013 == 0 and cid > 0 and vxA == 1 and vxB == 1 and (tA, tB) == (1, 2):
                        rt = finalize(*D2.marginal_st(taz, bz, tA, tB, fullscan=True))
                        rk = finalize(*D2.marginal_st(dz_t, (), tA, tB, fullscan=True))
                        for rr, fa in ((rt, dt), (rk, dk)):
                            checks["direct_fullscan_checks"] += 1
                            checks["direct_fullscan_mismatches"] += not same(rr, fa)
                            checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))
            gAB[(tA, tB)] = g

        # Exact differences (notice g0 cancels identically when taking differences of dg_true!)
        d_ord_gAB = gAB[(1, 2)] - gAB[(2, 1)]
        d_ord_dG  = d_ord_gAB - ((gA[1] - gA[2]) - (gB[1] - gB[2]))
        d_sim_gAB = gAB[(2, 2)] - gAB[(1, 1)]
        d_sim_dG  = d_sim_gAB - ((gA[2] - gA[1]) + (gB[2] - gB[1]))

        det = dict(gAB12=round(gAB[(1,2)],4), gAB21=round(gAB[(2,1)],4), gAB11=round(gAB[(1,1)],4), gAB22=round(gAB[(2,2)],4),
                   gA1=round(gA[1],4), gA2=round(gA[2],4), gB1=round(gB[1],4), gB2=round(gB[2],4))
        record("order_dG",  d_ord_dG,  cid, k, extra, det)
        record("order_gAB", d_ord_gAB, cid, k, extra, det)
        record("sim_11_vs_22_dG",  d_sim_dG,  cid, k, extra, det)
        record("sim_11_vs_22_gAB", d_sim_gAB, cid, k, extra, det)
        record("single_A_1_vs_2", gA[1] - gA[2], cid, k, extra, det)
        record("single_B_1_vs_2", gB[1] - gB[2], cid, k, extra, det)

        for DD in (DA, DB, D2):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if cid % 25000 == 0:
            print(f"STAG_FOR {name} cid={cid} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))

    summary = {}
    for key, t in tallies.items():
        pos_pp = 100.0 * t["sum_pos_w"] / mass
        neg_pp = 100.0 * t["sum_neg_w"] / mass
        summary[key] = dict(
            nonzero=t["nonzero"], pos=t["pos"], neg=t["neg"],
            gross_pos_pp=pos_pp, gross_neg_pp=neg_pp, net_pp=pos_pp + neg_pp,
            examples_pos=t["examples_pos"], examples_neg=t["examples_neg"],
        )

    out = dict(pair=name, patch=patch_name, qubits=[qA, qB], total_configs=sum(counts), tallies=summary, validation=checks, elapsed_seconds=round(time.time() - start, 2))
    out_path = OUT_DIR / f"{name}_staggered_forensic.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE STAG_FOR {name} in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for kname, s in summary.items():
        print(f"  {kname:18s}: nonzero={s['nonzero']:5d} (pos={s['pos']:4d} [{s['gross_pos_pp']:+.6f}], neg={s['neg']:4d} [{s['gross_neg_pp']:+.6f}], net={s['net_pp']:+.6f} pp)", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", choices=list(TARGETS), required=True)
    args = ap.parse_args()
    run_forensic(args.target)
