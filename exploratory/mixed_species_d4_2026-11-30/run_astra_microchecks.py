"""Astra's Two Forensic Micro-Checks for Paper 4 (on branch experiment/mixed-species-d4-2026-11-30):

1. Per-Config Zero Check (--zero-check Pen_sep | AB_sep):
   Folds the exact matched zero-erasure background g0(cid) into every configuration
   under unframed Known-t0:
       dg_corr(cid) = [g_AB(cid) + g_0(cid)] - [g_A(cid) + g_B(cid)]
   Determines cleanly whether the 0.000000 pp aggregate zero is exact on every
   individual history or a net cancellation of opposite-sign histories.

2. Timing-Beacon Replay (--beacon Pen_touch | AB_touch):
   Under Unknown-t0 unframed decoding, compares X_A alone vs. X_A + Z_B separately
   for `thin` and `thick`, decomposing dG_cross = d_thick - d_thin, and extracts
   concrete witness histories with exact round-1 vs. round-2 onset odds before and
   after B's Z-sector reading showing how B's timing clue flips A's logical_Z verdict.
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
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(GHOST_DIR))
sys.path.insert(0, str(ROOT))

from run_two_scar import CorrectedPatchCode, Indexed, Indexed2, ensure_patch, prior, same  # noqa: E402
from run_ghost_forensic import X_VARIANTS_1, X_VARIANTS_2, build_qubit_zones, decide_t0, eval_arms  # noqa: E402
from run_mixed_species import NoErasureSector, VARIANTS_XZ, finalize_decision  # noqa: E402

ZERO_TARGETS = {
    "Pen_sep": dict(patch="Pen_d4_mid", qubits=(9, 11)),
    "AB_sep":  dict(patch="AB_2scar",   qubits=(12, 18)),
}

BEACON_TARGETS = {
    "Pen_touch": dict(patch="Pen_d4_mid", qubits=(3, 9)),
    "AB_touch":  dict(patch="AB_2scar",   qubits=(5, 12)),
}


def run_zero_check(name: str, max_configs: int = 0):
    start = time.time()
    cfg = ZERO_TARGETS[name]
    patch_name = cfg["patch"]
    qA, qB = cfg["qubits"]
    code = CorrectedPatchCode(ensure_patch(patch_name))
    fault_zone, classify_pair, _ = build_qubit_zones(code, qA, qB)

    D2 = Indexed2(code, qA, qB)
    DA = Indexed(code, qA)
    DB = Indexed(code, qB)
    X0 = NoErasureSector(DA, "X")

    counts_cfg = [0, 0, 0]
    nonzero_cnt = 0
    pos_cnt = 0
    neg_cnt = 0
    sum_pos_w = 0.0
    sum_neg_w = 0.0
    zone_cnt = C.Counter()
    zone_pos = C.Counter()
    zone_neg = C.Counter()
    zone_net = C.defaultdict(float)
    pos_examples = []
    neg_examples = []
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)

    pool = prior.ordinary_pool(code)
    check_mod = 5 if max_configs else 10007

    for cid, k, extra in prior.config_stream(pool):
        if max_configs and cid >= max_configs:
            break
        counts_cfg[k] += 1

        # 0. Zero-erasure background g0(cid) (unframed)
        dz0, _, truth0, _ = code.simulate(*prior.nd_run.compose(extra))
        bz0 = {kk: dz0[kk, 0] ^ dz0[kk, 1] ^ dz0[kk, 2] for kk in DA.s.ZSTABS}
        taz0 = tuple(sorted((d, v) for d, v in dz0.items() if d[1] in (3, 4)))
        dz0_t = tuple(sorted(dz0.items()))
        bz0_t = tuple(sorted(bz0.items()))
        dt0 = finalize_decision(*X0.marginal(taz0, bz0_t, True))
        dk0 = finalize_decision(*X0.marginal(dz0_t, (), True))
        g0 = prior.cred(dk0, truth0) - prior.cred(dt0, truth0)

        if cid % check_mod == 0 and cid > 0:
            rt0 = finalize_decision(*X0.marginal(taz0, bz0_t, True, fullscan=True))
            rk0 = finalize_decision(*X0.marginal(dz0_t, (), True, fullscan=True))
            for r_ref, r_fast in ((rt0, dt0), (rk0, dk0)):
                checks["direct_fullscan_checks"] += 1
                checks["direct_fullscan_mismatches"] += not same(r_ref, r_fast)
                checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(r_ref["p0"] - r_fast["p0"]))

        # 1. Pair (qA, qB): 8 X-sector variants (unframed, known t0)
        gAB = 0.0
        for onset, vxA, vxB in X_VARIANTS_2:
            loss = ([("X", qA, onset)] if vxA else []) + ([("X", qB, onset)] if vxB else [])
            dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in D2.s.ZSTABS}
            dt, dk = eval_arms(D2, dz, bz, None, onset)
            gAB += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 8.0

        # 2. Single qA: 4 X-sector variants
        gA = 0.0
        for onset, vx in X_VARIANTS_1:
            loss = [("X", qA, onset)] if vx else []
            dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DA.s.ZSTABS}
            dt, dk = eval_arms(DA, dz, bz, None, onset)
            gA += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 4.0

        # 3. Single qB: 4 X-sector variants
        gB = 0.0
        for onset, vx in X_VARIANTS_1:
            loss = [("X", qB, onset)] if vx else []
            dz, _, truth, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss)))
            bz = {kk: dz[kk, 0] ^ dz[kk, 1] ^ dz[kk, 2] for kk in DB.s.ZSTABS}
            dt, dk = eval_arms(DB, dz, bz, None, onset)
            gB += (prior.cred(dk, truth) - prior.cred(dt, truth)) / 4.0

        dg_corr = (gAB + g0) - (gA + gB)
        if abs(dg_corr) > 1e-12:
            nonzero_cnt += 1
            w = prior.ODDS ** k
            zcat = classify_pair(extra)
            zone_cnt[zcat] += 1
            zone_net[zcat] += dg_corr * w
            rec = dict(
                cid=cid, k=k, zone=zcat, dg_corr_raw=dg_corr,
                gAB=gAB, gA=gA, gB=gB, g0=g0,
                faults=[dict(pauli=f[0], idx=f[1], round=f[2], zone=fault_zone(f)) for f in extra],
            )
            if dg_corr > 0:
                pos_cnt += 1
                sum_pos_w += dg_corr * w
                zone_pos[zcat] += 1
                if len(pos_examples) < 10:
                    pos_examples.append(rec)
            else:
                neg_cnt += 1
                sum_neg_w += dg_corr * w
                zone_neg[zcat] += 1
                if len(neg_examples) < 10:
                    neg_examples.append(rec)

        for DD in (D2, DA, DB):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if len(X0.mcache) > 400000:
            X0.mcache.clear()
        if cid % 25000 == 0:
            print(f"ZEROCHK {name} cid={cid} nonzero={nonzero_cnt} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts_cfg, weights))
    pos_pp = 100.0 * sum_pos_w / mass
    neg_pp = 100.0 * sum_neg_w / mass
    net_pp = pos_pp + neg_pp

    out = dict(
        pair=name, patch=patch_name, qubits=[qA, qB],
        total_configs=sum(counts_cfg), configs_by_weight=counts_cfg,
        nonzero_configs=nonzero_cnt, positive_configs=pos_cnt, negative_configs=neg_cnt,
        exact_zero_every_config=(nonzero_cnt == 0),
        sum_positive_pp=pos_pp, sum_negative_pp=neg_pp, net_dG_true_pp=net_pp,
        by_zone={
            z: dict(
                total=zone_cnt[z], pos=zone_pos[z], neg=zone_neg[z],
                net_pp=100.0 * zone_net[z] / mass,
            )
            for z in sorted(zone_cnt)
        },
        positive_examples=pos_examples,
        negative_examples=neg_examples,
        validation=checks, elapsed_seconds=round(time.time() - start, 2),
    )
    if not max_configs:
        out_path = OUT_DIR / f"{name}_per_config_zero_check.json"
        out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"COMPLETE ZEROCHK {name} ({'SELFTEST' if max_configs else 'FULL'}) in {out['elapsed_seconds']}s | "
        f"total={out['total_configs']} nonzero={nonzero_cnt} (pos={pos_cnt} [{pos_pp:+.6f} pp], neg={neg_cnt} [{neg_pp:+.6f} pp], net={net_pp:+.6f} pp) | "
        f"zones={out['by_zone']}",
        flush=True,
    )


def decide_with_odds(DX_dec, DZ_dec, az, ax, bz, bx, fullscan: bool = False):
    """Unframed unknown-t0 posterior returning decision PLUS exact per-onset (q0, q1, r) and onset probabilities."""
    az_t = tuple(sorted(az.items()))
    bz_t = tuple(sorted(bz.items()))
    ax_t = tuple(sorted(ax.items()))
    bx_t = tuple(sorted(bx.items()))
    per_o = {}
    p0 = p1 = 0.0
    for o in (1, 2):
        q0, q1 = (
            DX_dec._marginal_fullscan("X", az_t, bz_t, None, o, True)
            if fullscan
            else DX_dec._marginal("X", az_t, bz_t, None, o, True)
        )
        if isinstance(DZ_dec, NoErasureSector):
            r = DZ_dec.marginal(ax_t, bx_t, False, fullscan=fullscan)
        else:
            r = (
                DZ_dec._marginal_fullscan("Z", ax_t, bx_t, None, o, False)
                if fullscan
                else DZ_dec._marginal("Z", ax_t, bx_t, None, o, False)
            )
        per_o[o] = dict(q0=q0, q1=q1, q_tot=q0 + q1, r=r, w=r * (q0 + q1))
        p0 += r * q0
        p1 += r * q1
    dec = finalize_decision(p0, p1)
    wtot = per_o[1]["w"] + per_o[2]["w"]
    dec["P_t0_eq_1"] = per_o[1]["w"] / wtot if wtot > 0 else 0.5
    dec["P_t0_eq_2"] = per_o[2]["w"] / wtot if wtot > 0 else 0.5
    dec["r_ratio_1_over_2"] = (per_o[1]["r"] / per_o[2]["r"]) if per_o[2]["r"] > 0 else None
    dec["per_onset"] = per_o
    return dec


def run_beacon(name: str, max_configs: int = 0):
    start = time.time()
    cfg = BEACON_TARGETS[name]
    patch_name = cfg["patch"]
    qA, qB = cfg["qubits"]
    code = CorrectedPatchCode(ensure_patch(patch_name))
    DA = Indexed(code, qA)
    DB = Indexed(code, qB)
    Z0 = NoErasureSector(DA, "Z")

    counts_cfg = [0, 0, 0]
    d_thick_by_k = [0.0, 0.0, 0.0]
    d_thin_by_k = [0.0, 0.0, 0.0]
    flip_stats = {
        arm: C.Counter() for arm in ("thin", "thick")
    }
    witnesses = {arm: [] for arm in ("thin", "thick")}
    checks = dict(direct_fullscan_checks=0, direct_fullscan_mismatches=0, max_posterior_difference=0.0)

    pool = prior.ordinary_pool(code)
    check_mod = 5 if max_configs else 10007

    for cid, k, extra in prior.config_stream(pool):
        if max_configs and cid >= max_configs:
            break
        counts_cfg[k] += 1

        for onset, vxA, vzB in VARIANTS_XZ:
            # Before B: X_A alone (exact same extra, onset, vxA; NO Z_B loss!)
            loss_A = [("X", qA, onset)] if vxA else []
            dzA, dxA, truthA, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss_A)))
            bzA = {kk: dzA[kk, 0] ^ dzA[kk, 1] ^ dzA[kk, 2] for kk in DA.s.ZSTABS}
            bxA = {kk: dxA[kk, 0] ^ dxA[kk, 1] ^ dxA[kk, 2] for kk in DA.s.XSTABS}
            tazA = {d: v for d, v in dzA.items() if d[1] in (3, 4)}
            taxA = {d: v for d, v in dxA.items() if d[1] in (3, 4)}

            # After B: X_A + Z_B (adds Z_B loss at same onset!)
            loss_AB = loss_A + ([("Z", qB, onset)] if vzB else [])
            dzAB, dxAB, truthAB, _ = code.simulate(*prior.nd_run.compose(extra + tuple(loss_AB)))
            assert truthA == truthAB and dzA == dzAB
            bxAB = {kk: dxAB[kk, 0] ^ dxAB[kk, 1] ^ dxAB[kk, 2] for kk in DB.s.XSTABS}
            taxAB = {d: v for d, v in dxAB.items() if d[1] in (3, 4)}

            # Evaluate thin & thick separately before vs after B
            dt_before = decide_with_odds(DA, Z0, tazA, taxA, bzA, bxA)
            dt_after  = decide_with_odds(DA, DB, tazA, taxAB, bzA, bxAB)
            dk_before = decide_with_odds(DA, Z0, dzA, dxA, {}, {})
            dk_after  = decide_with_odds(DA, DB, dzA, dxAB, {}, {})

            ct_diff = prior.cred(dt_after, truthA) - prior.cred(dt_before, truthA)
            ck_diff = prior.cred(dk_after, truthA) - prior.cred(dk_before, truthA)
            d_thin_by_k[k] += ct_diff / 8.0
            d_thick_by_k[k] += ck_diff / 8.0

            for arm, dbef, daft, diff in (("thin", dt_before, dt_after, ct_diff), ("thick", dk_before, dk_after, ck_diff)):
                if abs(diff) > 1e-12:
                    tag = f"{prior.cred(dbef, truthA)}->{prior.cred(daft, truthA)}"
                    flip_stats[arm][tag] += 1
                    # Keep rich witness records (prioritize clean 0.0->1.0 or 1.0->0.0 flips)
                    if len(witnesses[arm]) < 25 or (abs(diff) == 1.0 and len([w for w in witnesses[arm] if abs(w["credit_diff"]) == 1.0]) < 15):
                        witnesses[arm].append(
                            dict(
                                cid=cid, k=k, onset_true=onset, vxA=vxA, vzB=vzB, truth=int(truthA),
                                faults=[list(f) for f in extra],
                                credit_before=prior.cred(dbef, truthA),
                                credit_after=prior.cred(daft, truthA),
                                credit_diff=diff,
                                before_B=dict(
                                    label=dbef["label"], tie=dbef["tie"], p0=dbef["p0"], p1=dbef["p1"],
                                    P_t0_eq_1=dbef["P_t0_eq_1"], P_t0_eq_2=dbef["P_t0_eq_2"],
                                    r_ratio_1_over_2=dbef["r_ratio_1_over_2"],
                                    q_r1=[dbef["per_onset"][1]["q0"], dbef["per_onset"][1]["q1"]],
                                    q_r2=[dbef["per_onset"][2]["q0"], dbef["per_onset"][2]["q1"]],
                                ),
                                after_B=dict(
                                    label=daft["label"], tie=daft["tie"], p0=daft["p0"], p1=daft["p1"],
                                    P_t0_eq_1=daft["P_t0_eq_1"], P_t0_eq_2=daft["P_t0_eq_2"],
                                    r_ratio_1_over_2=daft["r_ratio_1_over_2"],
                                    r_B_r1=daft["per_onset"][1]["r"],
                                    r_B_r2=daft["per_onset"][2]["r"],
                                ),
                            )
                        )

            if cid % check_mod == 0 and cid > 0 and onset == 1 and vxA == 1 and vzB == 1:
                for dec_fast, arm_args in (
                    (dt_after, (DA, DB, tazA, taxAB, bzA, bxAB)),
                    (dk_after, (DA, DB, dzA, dxAB, {}, {})),
                ):
                    dec_ref = decide_with_odds(*arm_args, fullscan=True)
                    checks["direct_fullscan_checks"] += 1
                    checks["direct_fullscan_mismatches"] += not same(dec_ref, dec_fast)
                    checks["max_posterior_difference"] = max(checks["max_posterior_difference"], abs(dec_ref["p0"] - dec_fast["p0"]))

        for DD in (DA, DB):
            if len(DD._mcache) > 400000:
                DD._mcache.clear()
        if len(Z0.mcache) > 400000:
            Z0.mcache.clear()
        if cid % 25000 == 0:
            print(f"BEACON {name} cid={cid} sec={round(time.time()-start,1)}", flush=True)

    assert checks["direct_fullscan_mismatches"] == 0, checks
    weights = [prior.ODDS ** k for k in range(3)]
    mass = sum(c * w for c, w in zip(counts_cfg, weights))
    d_thick_pp = 100.0 * sum(d_thick_by_k[k] * weights[k] for k in range(3)) / mass
    d_thin_pp  = 100.0 * sum(d_thin_by_k[k] * weights[k] for k in range(3)) / mass
    dG_cross_pp = d_thick_pp - d_thin_pp

    # Sort witnesses: cleanest 0->1 flips first!
    for arm in ("thin", "thick"):
        witnesses[arm] = sorted(witnesses[arm], key=lambda w: (-w["credit_diff"], w["k"], w["cid"]))[:15]

    out = dict(
        pair=name, patch=patch_name, qubits=[qA, qB],
        configs_by_weight=counts_cfg,
        delta_thick_pp=d_thick_pp,
        delta_thin_pp=d_thin_pp,
        dG_cross_pp=dG_cross_pp,
        delta_thick_by_k_pp=[100.0 * d_thick_by_k[k] * weights[k] / mass for k in range(3)],
        delta_thin_by_k_pp=[100.0 * d_thin_by_k[k] * weights[k] / mass for k in range(3)],
        flip_stats={arm: dict(flip_stats[arm]) for arm in ("thin", "thick")},
        witnesses=witnesses,
        validation=checks, elapsed_seconds=round(time.time() - start, 2),
    )
    if not max_configs:
        out_path = OUT_DIR / f"{name}_timing_beacon.json"
        out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"COMPLETE BEACON {name} ({'SELFTEST' if max_configs else 'FULL'}) in {out['elapsed_seconds']}s | "
        f"d_thick={d_thick_pp:+.6f} pp | d_thin={d_thin_pp:+.6f} pp | dG_cross={dG_cross_pp:+.6f} pp | "
        f"flips_thick={dict(flip_stats['thick'])} flips_thin={dict(flip_stats['thin'])}",
        flush=True,
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--zero-check", choices=list(ZERO_TARGETS))
    ap.add_argument("--beacon", choices=list(BEACON_TARGETS))
    args = ap.parse_args()
    if args.selftest:
        run_zero_check("Pen_sep", max_configs=15)
        run_beacon("Pen_touch", max_configs=15)
    elif args.zero_check:
        run_zero_check(args.zero_check)
    elif args.beacon:
        run_beacon(args.beacon)
