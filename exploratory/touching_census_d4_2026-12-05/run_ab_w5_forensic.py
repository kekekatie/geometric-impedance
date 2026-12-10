"""Matched per-config forensic lineup for AB_2scar weight-5 bridge pairs:
  - AB (q5, q20) [b5=1, exit Z10 (m=1), +0.001279 pp]
  - AB (q5, q12) [b5=2, exit Z6 Corner Ear (m=2), +0.000256 pp]

Folds in exact g0(cid) under Known-t0, unframed decoding, and groups all nonzero
configs by spatial fault pair to prove whether the 5x flip is Corner-Ear majority
voting on {q11, q13} or Seesaw / cancellation balance.
"""

import collections as C
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
GHOST_DIR = REPO / "exploratory" / "separated_ghost_d4_2026-11-30"
MIXED_DIR = REPO / "exploratory" / "mixed_species_d4_2026-11-30"
OUT_DIR = ROOT / "results"

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(GHOST_DIR))
sys.path.insert(0, str(MIXED_DIR))

from run_two_scar import CorrectedPatchCode, Indexed, Indexed2, ensure_patch, prior, same  # noqa: E402
from run_ghost_forensic import X_VARIANTS_1, X_VARIANTS_2, eval_arms  # noqa: E402
from run_mixed_species import NoErasureSector, finalize_decision  # noqa: E402

PAIRS = [
    ("AB_5_20", 5, 20),
    ("AB_5_12", 5, 12),
]


def run_ab_w5():
    start = time.time()
    patch_name = "AB_2scar"
    code = CorrectedPatchCode(ensure_patch(patch_name))
    hz = [{j for j, v in enumerate(r) if v} for r in code.json["HZ"]]
    nx = len(code.json["HX"])

    D_sing = {q: Indexed(code, q) for q in (5, 12, 20)}
    D_pair = {name: Indexed2(code, qa, qb) for name, qa, qb in PAIRS}
    X0 = NoErasureSector(D_sing[5], "X")

    counts = [0, 0, 0]
    pair_stats = {
        name: dict(
            nonzero=0, pos=0, neg=0, sum_pos_w=0.0, sum_neg_w=0.0,
            by_spatial=C.defaultdict(lambda: dict(cnt=0, pos=0, neg=0, net_w=0.0, sample_terms=None)),
        )
        for name, _, _ in PAIRS
    }
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)
    pool = prior.ordinary_pool(code)

    def spatial_key(extra):
        parts = []
        for ptype, idx, _t in extra:
            if ptype == "X":
                zf = tuple(f"Z{zi}" for zi, s in enumerate(hz) if idx in s)
                parts.append(f"X{idx}({','.join(zf)})")
            elif ptype == "MZ":
                parts.append(f"MZ{idx-nx}")
            else:
                parts.append(f"{ptype}{idx}")
        return " + ".join(parts)

    for cid, k, extra in prior.config_stream(pool):
        counts[k] += 1

        dz0, _, truth0, _ = code.simulate(*prior.nd_run.compose(extra))
        bz0 = {kk: dz0[kk, 0] ^ dz0[kk, 1] ^ dz0[kk, 2] for kk in D_sing[5].s.ZSTABS}
        taz0 = tuple(sorted((d, v) for d, v in dz0.items() if d[1] in (3, 4)))
        dz0_t = tuple(sorted(dz0.items()))
        bz0_t = tuple(sorted(bz0.items()))
        dt0 = finalize_decision(*X0.marginal(taz0, bz0_t, True))
        dk0 = finalize_decision(*X0.marginal(dz0_t, (), True))
        g0 = prior.cred(dk0, truth0) - prior.cred(dt0, truth0)

        g_sing = {}
        for q, D in D_sing.items():
            g = 0.0
            for onset, vx in X_VARIANTS_1:
                loss = [("X", q, onset)] if vx else []
                dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D.s.ZSTABS}
                dt, dk = eval_arms(D, dz, bz, None, onset)
                g += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 4.0
            g_sing[q] = g

        w = prior.ODDS ** k
        sk = None
        for name, qa, qb in PAIRS:
            D2 = D_pair[name]
            gAB = 0.0
            for onset, vxA, vxB in X_VARIANTS_2:
                loss = ([("X", qa, onset)] if vxA else []) + ([("X", qb, onset)] if vxB else [])
                dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
                bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
                dt, dk = eval_arms(D2, dz, bz, None, onset)
                gAB += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 8.0
                if cid % 25013 == 0 and cid > 0 and onset == 1 and vxA == 1 and vxB == 1:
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

            dg = (gAB + g0) - (g_sing[qa] + g_sing[qb])
            if abs(dg) > 1e-12:
                if sk is None:
                    sk = spatial_key(extra)
                st = pair_stats[name]
                st["nonzero"] += 1
                if dg > 0:
                    st["pos"] += 1
                    st["sum_pos_w"] += dg * w
                else:
                    st["neg"] += 1
                    st["sum_neg_w"] += dg * w
                sp = st["by_spatial"][sk]
                sp["cnt"] += 1
                if dg > 0:
                    sp["pos"] += 1
                else:
                    sp["neg"] += 1
                sp["net_w"] += dg * w
                if sp["sample_terms"] is None:
                    sp["sample_terms"] = dict(gAB=round(gAB, 4), gA=round(g_sing[qa], 4), gB=round(g_sing[qb], 4), g0=round(g0, 4))

        for DD in list(D_sing.values()) + list(D_pair.values()):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if len(X0.mcache) > 400000:
            X0.mcache.clear()
        if cid % 25000 == 0:
            print(f"AB_W5 cid={cid} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts, weights))

    out_pairs = {}
    for name, qa, qb in PAIRS:
        st = pair_stats[name]
        fams = [
            dict(
                spatial=sk, count=sp["cnt"], pos=sp["pos"], neg=sp["neg"],
                net_pp=100.0 * sp["net_w"] / mass, sample_terms=sp["sample_terms"],
            )
            for sk, sp in sorted(st["by_spatial"].items(), key=lambda x: -abs(x[1]["net_w"]))
        ]
        out_pairs[name] = dict(
            qubits=[qa, qb],
            nonzero_configs=st["nonzero"], pos_configs=st["pos"], neg_configs=st["neg"],
            sum_pos_pp=100.0 * st["sum_pos_w"] / mass,
            sum_neg_pp=100.0 * st["sum_neg_w"] / mass,
            net_dG_pp=100.0 * (st["sum_pos_w"] + st["sum_neg_w"]) / mass,
            spatial_families=fams,
        )

    out = dict(patch=patch_name, total_configs=sum(counts), pairs=out_pairs, validation=checks, elapsed_seconds=round(time.time() - start, 2))
    out_path = OUT_DIR / "ab_w5_forensic.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE AB_W5 in {out['elapsed_seconds']}s | checks={checks}", flush=True)
    for name, _, _ in PAIRS:
        p = out_pairs[name]
        print(f"  {name} {p['qubits']}: nonzero={p['nonzero_configs']} (pos={p['pos_configs']} [{p['sum_pos_pp']:+.6f}], neg={p['neg_configs']} [{p['sum_neg_pp']:+.6f}], net={p['net_dG_pp']:+.6f} pp)", flush=True)
        for f in p["spatial_families"][:10]:
            print(f"    {f['spatial']:42s} cnt={f['count']:2d} (+{f['pos']}/-{f['neg']}) net={f['net_pp']:+.6f} pp | terms={f['sample_terms']}", flush=True)


if __name__ == "__main__":
    run_ab_w5()
