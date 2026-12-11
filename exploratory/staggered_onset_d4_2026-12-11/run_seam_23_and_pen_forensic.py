"""One-Beat Seam Check ((2,3) vs (3,2)) + Pen_coll (q4, q5) Symmetry Forensic
for experiment/staggered-onset-d4-2026-12-11 (frozen S1, S2, S3).

Reuses saved t=2 (from *_by_onset.json) and t=3 (from *_t13.json) single-scar
baselines to score ONLY the two new seam cells (2,3) and (3,2) per pair, plus
runs a matched per-config forensic lineup on Pen_coll (q4, q5) for both
(1,3)-(3,1) and (2,3)-(3,2).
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
GHOST_DIR = REPO / "exploratory" / "separated_ghost_d4_2026-11-30"
OUT_DIR = ROOT / "results"

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(ROOT))

from run_two_scar import CorrectedPatchCode, Indexed, ensure_patch, prior, same  # noqa: E402
from run_staggered_onset import Indexed2Staggered, PATCH_PAIRS, finalize  # noqa: E402

SEAM_CELLS = [(2, 3), (3, 2)]


def load_single_g(patch_name: str, q: int, t: int) -> float:
    if t in (1, 2):
        d = json.loads((OUT_DIR / f"{patch_name}_single_q{q}_by_onset.json").read_text())
        return d["by_onset"][str(t)]["G_pp"]
    if t == 3:
        d = json.loads((OUT_DIR / f"{patch_name}_single_q{q}_t13.json").read_text())
        return d["by_onset"]["3"]["G_pp"]
    raise ValueError(t)


def score_pair_seam(code, patch_name: str, G0: float, pair_name: str, qA: int, qB: int):
    t0 = time.time()
    D2 = Indexed2Staggered(code, qA, qB, onsets=(1, 2, 3))
    acc = {c: {arm: [0.0, 0.0, 0.0] for arm in ("thin", "thick")} for c in SEAM_CELLS}
    counts = [0, 0, 0]
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)

    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1
        for tA, tB in SEAM_CELLS:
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
                    if cid % 25013 == 0 and cid > 0 and vxA == 1 and vxB == 1:
                        rt = finalize(*D2.marginal_st(taz, bz, tA, tB, fullscan=True))
                        rk = finalize(*D2.marginal_st(dz_t, (), tA, tB, fullscan=True))
                        for rr, fa in ((rt, dt), (rk, dk)):
                            checks["direct_fullscan_checks"] += 1
                            checks["direct_fullscan_mismatches"] += not same(rr, fa)
                            checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(rr["p0"] - fa["p0"]))
        if len(D2._mcache) > 500000:
            D2._mcache.clear()
        if cid % 25000 == 0:
            print(f"SEAM23 {pair_name} cid={cid} sec={round(time.time()-t0,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))

    cells_out = {}
    for tA, tB in SEAM_CELLS:
        bk = [100.0 * (acc[(tA, tB)]["thick"][k] - acc[(tA, tB)]["thin"][k]) * weights[k] / mass for k in range(3)]
        gAB = sum(bk)
        gA = load_single_g(patch_name, qA, tA)
        gB = load_single_g(patch_name, qB, tB)
        ab_net, a_net, b_net = gAB - G0, gA - G0, gB - G0
        dG = ab_net - (a_net + b_net)
        R = ab_net / (a_net + b_net) if abs(a_net + b_net) > 1e-12 else None
        cells_out[f"({tA},{tB})"] = dict(
            tA=tA, tB=tB, G_AB_pp=gAB, G_A_pp=gA, G_B_pp=gB,
            net_sum_pp=a_net + b_net, net_AB_pp=ab_net,
            dG_true_pp=dG, R_true=R, by_k_pp=bk,
        )

    d_seam = cells_out["(2,3)"]["dG_true_pp"] - cells_out["(3,2)"]["dG_true_pp"]
    out = dict(
        pair=pair_name, patch=patch_name, qubits=[qA, qB], G0_pp=G0,
        cells=cells_out, delta_arrow_seam_pp=d_seam,
        validation=checks, elapsed_seconds=round(time.time() - t0, 2),
    )
    out_path = OUT_DIR / f"{pair_name}_seam_t23.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE SEAM23 {pair_name} in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for kcell, v in cells_out.items():
        print(f"  {kcell}: dG={v['dG_true_pp']:+.6f} pp | R={v['R_true']} | k={[round(x,6) for x in v['by_k_pp']]}", flush=True)
    print(f"  DELTA_ARROW_SEAM (2,3)-(3,2) = {d_seam:+.6f} pp", flush=True)


def run_pen_coll_forensic(code):
    """S3: Exact per-configuration forensic check on Pen_coll (q4, q5) for (1,3)-(3,1) and (2,3)-(3,2)."""
    t0 = time.time()
    qA, qB = 4, 5
    hz = [{j for j, v in enumerate(r) if v} for r in code.json["HZ"]]
    nx = len(code.json["HX"])
    DA = Indexed(code, qA)
    DB = Indexed(code, qB)
    DA._erasure[("X", 3)] = DA.s.unit_sig("X", ("X", qA, 3))
    DB._erasure[("X", 3)] = DB.s.unit_sig("X", ("X", qB, 3))
    D2 = Indexed2Staggered(code, qA, qB, onsets=(1, 2, 3))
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

    def spatial_key(extra):
        out = []
        for ptype, idx, _t in extra:
            if ptype == "X":
                zf = [f"Z{zi}" for zi, s in enumerate(hz) if idx in s]
                out.append(f"X{idx}({','.join(zf)})")
            elif ptype == "MZ":
                out.append(f"MZ{idx-nx}")
            else:
                out.append(f"{ptype}{idx}")
        return " + ".join(out)

    tallies = {}
    for key in ("arrow13_dG", "arrow13_gAB", "arrow23_dG", "arrow23_gAB"):
        tallies[key] = dict(
            nonzero=0, pos=0, neg=0, sum_pos_w=0.0, sum_neg_w=0.0,
            by_spatial=C.defaultdict(lambda: dict(cnt=0, pos=0, neg=0, net_w=0.0, sample=None)),
        )
    counts = [0, 0, 0]

    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1
        gA, gB = {}, {}
        for who, D, q in ((gA, DA, qA), (gB, DB, qB)):
            for o in (1, 2, 3):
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
                who[o] = g

        gAB = {}
        for tA, tB in ((1, 3), (3, 1), (2, 3), (3, 2)):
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
            gAB[(tA, tB)] = g

        w = prior.ODDS ** k
        sk = None
        for tag, (c1, c2) in (("arrow13", ((1, 3), (3, 1))), ("arrow23", ((2, 3), (3, 2)))):
            d_gAB = gAB[c1] - gAB[c2]
            d_dG  = d_gAB - ((gA[c1[0]] + gB[c1[1]]) - (gA[c2[0]] + gB[c2[1]]))
            for sub, val in ((f"{tag}_dG", d_dG), (f"{tag}_gAB", d_gAB)):
                if abs(val) > 1e-12:
                    if sk is None:
                        sk = spatial_key(extra)
                    t = tallies[sub]
                    t["nonzero"] += 1
                    sp = t["by_spatial"][sk]
                    sp["cnt"] += 1
                    sp["net_w"] += val * w
                    if val > 0:
                        t["pos"] += 1; t["sum_pos_w"] += val * w; sp["pos"] += 1
                    else:
                        t["neg"] += 1; t["sum_neg_w"] += val * w; sp["neg"] += 1
                    if sp["sample"] is None:
                        sp["sample"] = dict(
                            cid=cid, val=round(val, 4), faults=fmt_faults(extra),
                            gAB_c1=round(gAB[c1], 4), gAB_c2=round(gAB[c2], 4),
                            gA_1=round(gA[c1[0]], 4), gB_1=round(gB[c1[1]], 4),
                            gA_2=round(gA[c2[0]], 4), gB_2=round(gB[c2[1]], 4),
                        )
        for DD in (DA, DB, D2):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if cid % 25000 == 0:
            print(f"PEN_S3 cid={cid} sec={round(time.time()-t0,1)}", flush=True)

    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))
    out = dict(pair="Pen_coll", qubits=[4, 5], total_configs=sum(counts), elapsed_seconds=round(time.time() - t0, 2), tallies={})
    for key, t in tallies.items():
        pos_pp = 100.0 * t["sum_pos_w"] / mass
        neg_pp = 100.0 * t["sum_neg_w"] / mass
        fams = [
            dict(spatial=sk, count=sp["cnt"], pos=sp["pos"], neg=sp["neg"], net_pp=100.0 * sp["net_w"] / mass, sample=sp["sample"])
            for sk, sp in sorted(t["by_spatial"].items(), key=lambda x: -abs(x[1]["net_w"]))
        ]
        out["tallies"][key] = dict(
            nonzero=t["nonzero"], pos=t["pos"], neg=t["neg"],
            gross_pos_pp=pos_pp, gross_neg_pp=neg_pp, net_pp=pos_pp + neg_pp,
            top_families=fams[:12],
        )
    out_path = OUT_DIR / "Pen_coll_seam_forensic.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE PEN_S3 in {out['elapsed_seconds']}s", flush=True)
    for key, s in out["tallies"].items():
        print(f"  {key:12s}: nonzero={s['nonzero']:4d} (+{s['pos']} {s['gross_pos_pp']:+.6f} / -{s['neg']} {s['gross_neg_pp']:+.6f} -> net {s['net_pp']:+.6f} pp)", flush=True)
        for f in s["top_families"][:5]:
            print(f"    {f['spatial']:38s} cnt={f['count']:2d} (+{f['pos']}/-{f['neg']}) net={f['net_pp']:+.6f} pp", flush=True)


def run_patch(patch_name: str, with_s3: bool = False):
    code = CorrectedPatchCode(ensure_patch(patch_name))
    g0_data = json.loads((GHOST_DIR / "results" / "zero_erasure_background.json").read_text())
    G0 = g0_data[patch_name]["unframed"]
    for pname, qa, qb in PATCH_PAIRS[patch_name]:
        score_pair_seam(code, patch_name, G0, pname, qa, qb)
    if with_s3:
        run_pen_coll_forensic(code)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--patch", choices=list(PATCH_PAIRS), required=True)
    ap.add_argument("--with-s3", action="store_true")
    args = ap.parse_args()
    run_patch(args.patch, with_s3=args.with_s3)
