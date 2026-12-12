"""Exact Paper 5 Verification Certificates (Items A, D, E, G, H) for Astra & other Neon.

Preserves all frozen decoders and existing result artifacts (strictly read-only on inputs).
Outputs:
  - exploratory/staggered_onset_d4_2026-12-11/results/paper5_certificates.json
Covers:
  A. Exact spot-check & commit ledger accounting across all saved JSONs.
  D. Exact rational (fractions.Fraction) k=1 counting certificate for 3/2 (N_arch=3) and 4/3 (N_arch=4).
  E. Exact rational derivation of the k=2 scoring quantum and verification of the 3|4 collision residuals.
  G. Exploratory follow-up: per-configuration decomposition of AB_touch's +0.000256 pp archive step.
  H. Rooted-neighborhood Ring-1 / Ring-2 mirror-break certificate for Pen_coll (q4 vs. q5).
"""

import collections as C
from fractions import Fraction
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
TWO_DIR = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28"
RES_DIR = ROOT / "results"

sys.path.insert(0, str(TWO_DIR))
sys.path.insert(0, str(ROOT))

from run_two_scar import CorrectedPatchCode, ensure_patch, prior  # noqa: E402
from run_staggered_onset import finalize  # noqa: E402
from run_moving_seam import MovingSeamEngine  # noqa: E402


def cert_A_spot_checks():
    """Item A: Verify exact spot-check counts and max discrepancy across all saved result JSONs."""
    groups = {
        "initial_staggering_D1_D3": [
            "Pen_d4_mid_single_q3_by_onset.json",
            "Pen_d4_mid_single_q4_by_onset.json",
            "Pen_d4_mid_single_q5_by_onset.json",
            "Pen_d4_mid_single_q9_by_onset.json",
            "AB_2scar_single_q5_by_onset.json",
            "AB_2scar_single_q10_by_onset.json",
            "AB_2scar_single_q12_by_onset.json",
            "Pen_coll_staggered.json",
            "Pen_touch_staggered.json",
            "AB_coll2_staggered.json",
            "AB_touch_staggered.json",
        ],
        "within_archive_forensic": [
            "forensic_addendum.json",
        ],
        "past_live_A1_A3": [
            "Pen_d4_mid_single_q3_t13.json",
            "Pen_d4_mid_single_q4_t13.json",
            "Pen_d4_mid_single_q5_t13.json",
            "Pen_d4_mid_single_q9_t13.json",
            "AB_2scar_single_q5_t13.json",
            "AB_2scar_single_q10_t13.json",
            "AB_2scar_single_q12_t13.json",
            "Pen_coll_arrow_t13.json",
            "Pen_touch_arrow_t13.json",
            "AB_coll2_arrow_t13.json",
            "AB_touch_arrow_t13.json",
        ],
        "one_beat_seam_S1_S3": [
            "Pen_coll_seam_t23.json",
            "Pen_touch_seam_t23.json",
            "AB_coll2_seam_t23.json",
            "AB_touch_seam_t23.json",
        ],
        "moving_seam_M1_M3": [
            "Pen_d4_mid_seam_12.json",
            "Pen_d4_mid_seam_34.json",
            "AB_2scar_seam_12.json",
            "AB_2scar_seam_34.json",
        ],
    }

    ledger = {}
    grand_checks = 0
    grand_mism = 0
    grand_maxdiff = 0.0
    for gname, files in groups.items():
        g_checks = 0
        g_mism = 0
        g_max = 0.0
        per_file = {}
        for fn in files:
            p = RES_DIR / fn
            if not p.exists():
                per_file[fn] = {"missing": True}
                continue
            d = json.loads(p.read_text(encoding="utf-8"))
            v = d.get("validation")
            if v is None and "validation_checks" in d:
                v = d["validation_checks"]
            if v is None:
                # check nested keys if forensic_addendum has per-pair validations
                c = m = 0
                md = 0.0
                for kk, vv in d.items():
                    if isinstance(vv, dict) and "direct_fullscan_checks" in vv:
                        c += vv["direct_fullscan_checks"]
                        m += vv["direct_fullscan_mismatches"]
                        md = max(md, vv.get("max_posterior_difference", 0.0))
                per_file[fn] = dict(checks=c, mismatches=m, max_diff=md)
                g_checks += c
                g_mism += m
                g_max = max(g_max, md)
            else:
                c = v.get("direct_fullscan_checks", 0)
                m = v.get("direct_fullscan_mismatches", 0)
                md = v.get("max_posterior_difference", 0.0)
                per_file[fn] = dict(checks=c, mismatches=m, max_diff=md)
                g_checks += c
                g_mism += m
                g_max = max(g_max, md)
        ledger[gname] = dict(checks=g_checks, mismatches=g_mism, max_diff=g_max, files=per_file)
        grand_checks += g_checks
        grand_mism += g_mism
        grand_maxdiff = max(grand_maxdiff, g_max)

    return dict(
        groups=ledger,
        grand_total_checks=grand_checks,
        grand_total_mismatches=grand_mism,
        grand_max_posterior_difference=grand_maxdiff,
        notes=(
            "Every spot check evaluates a distinct (patch, seam, erasure_family, onset_pair, arm) "
            "query at deterministic config IDs (cid = 25013, 50026, ...). Within a single run, "
            "each sampled cid checks both thin and thick arms; across runs on the same patch, "
            "the same ordinary-fault config IDs (25013, 50026, 75039, 100052) are revisited under "
            "different seams and onset combinations (2 unique ordinary-fault configs on Pen_d4_mid "
            "and 4 on AB_2scar per erasure family)."
        ),
    )


def exact_mass_fraction(n_pool: int, p_frac: Fraction = Fraction(1, 1000)):
    """Exact rational total enumerated mass M for k <= 2 over pool of size n_pool."""
    odds = p_frac / (1 - p_frac)  # 1 / 999
    c0 = 1
    c1 = n_pool
    c2 = n_pool * (n_pool - 1) // 2
    M = Fraction(c0) + Fraction(c1) * odds + Fraction(c2) * (odds ** 2)
    return dict(n_pool=n_pool, counts=[c0, c1, c2], odds=odds, M=M)


def cert_D_and_E(codes: dict):
    """Items D & E: Exact rational k=1 counting certificate (3/2 & 4/3) + exact k=2 scoring quantum."""
    p_frac = Fraction(1, 1000)
    odds = p_frac / (1 - p_frac)  # Fraction(1, 999)
    cred_frac = lambda res, truth: Fraction(1, 2) if res["tie"] else (Fraction(1) if res["label"] == truth else Fraction(0))

    cert_D = {}
    cert_E = {}

    for patch_name, pname, qA, qB in [
        ("Pen_d4_mid", "Pen_coll", 4, 5),
        ("AB_2scar", "AB_coll2", 10, 12),
    ]:
        code = codes[patch_name]
        pool = prior.ordinary_pool(code)
        mf = exact_mass_fraction(len(pool), p_frac)
        M = mf["M"]
        # Exact rational units in percentage points (100 * w / M)
        u_k1_full = Fraction(100) * odds / M           # 1 full credit unit at k=1
        u_k2_full = Fraction(100) * (odds ** 2) / M    # 1 full credit unit at k=2
        # Smallest single-variant tie-credit step for a two-erasure pair (4 erasure states, 0.5 tie step):
        # delta_cred = (1/2) / 4 = 1/8 per (config, arm); difference (thick - thin) has quantum 1/8!
        u_k2_atomic = u_k2_full * Fraction(1, 8)
        cert_E[patch_name] = dict(
            n_pool=len(pool),
            counts=mf["counts"],
            M_exact=f"{M.numerator}/{M.denominator}",
            M_float=float(M),
            unit_k1_full_pp=float(u_k1_full),
            unit_k2_full_pp=float(u_k2_full),
            unit_k2_half_pp=float(u_k2_full * Fraction(1, 2)),
            unit_k2_quarter_pp=float(u_k2_full * Fraction(1, 4)),
            unit_k2_atomic_eighth_pp=float(u_k2_atomic),
            note=(
                "For a 2-erasure pair (4 erasure states averaged with weight 1/4) and tie credit 1/2, "
                "the smallest nonzero single-configuration increment is (1/8) * 100 * odds^2 / M. "
                "A full-configuration flip (net +1.0 averaged across the 4 erasure states, e.g. +0.5 on 2 states "
                "or +1.0 on 1 state * 4? Wait: +1.0 averaged = +4 raw credit points across 4 states) equals "
                "1.0 * 100 * odds^2 / M."
            ),
        )

        # Now enumerate ALL k=1 ordinary faults at N_arch=3 and N_arch=4!
        cert_D[pname] = {}
        for n_arch, cells in [(3, [(1, 1), (1, 2), (2, 1)]), (4, [(2, 2), (2, 3), (3, 2)])]:
            eng = MovingSeamEngine(code, n_arch=n_arch)
            e_zero = (0, 0, 0, 0)
            e0 = [e_zero]
            onsets = sorted({t for c in cells for t in c})
            units = {(q, t): eng.unit_packed(("X", q, t)) for q in (qA, qB) for t in onsets}
            single_er = {(q, t): [e_zero, units[(q, t)]] for q in (qA, qB) for t in onsets}
            pair_er = {}
            for tA, tB in cells:
                a, b = units[(qA, tA)], units[(qB, tB)]
                ab = (a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2], a[3] ^ b[3])
                pair_er[(tA, tB)] = [e_zero, b, a, ab]

            def eval_k1_exact(ers):
                """Return dict: fault -> exact Fraction(thick_cred - thin_cred) over k=1 pool."""
                div = Fraction(1, len(ers))
                out = {}
                for f in pool:
                    if f[0] in ("X", "MZ"):
                        lo0, hi0, tk0, tr0 = eng.unit_packed(f)
                    else:
                        lo0 = hi0 = tk0 = tr0 = 0
                    diff = Fraction(0)
                    for elo, ehi, etk, elg in ers:
                        dt = finalize(*eng.marginal_thin_fast(tk0 ^ etk, ers))
                        dk = finalize(*eng.marginal_thick_fast(lo0 ^ elo, hi0 ^ ehi, ers))
                        diff += (cred_frac(dk, tr0 ^ elg) - cred_frac(dt, tr0 ^ elg)) * div
                    if diff != 0:
                        out[f] = diff
                return out

            g0_map = eval_k1_exact(e0)
            s_maps = {(q, t): eval_k1_exact(single_er[(q, t)]) for q in (qA, qB) for t in onsets}

            seam_rec = {}
            for tA, tB in cells:
                p_map = eval_k1_exact(pair_er[(tA, tB)])
                all_f = sorted(set(p_map) | set(g0_map) | set(s_maps[(qA, tA)]) | set(s_maps[(qB, tB)]))
                by_round = C.defaultdict(lambda: Fraction(0))
                by_fault = {}
                total_frac = Fraction(0)
                for f in all_f:
                    d_f = p_map.get(f, Fraction(0)) - s_maps[(qA, tA)].get(f, Fraction(0)) - s_maps[(qB, tB)].get(f, Fraction(0)) + g0_map.get(f, Fraction(0))
                    if d_f != 0:
                        by_round[f[2]] += d_f
                        by_fault[f"{f[0]}{f[1]}@t{f[2]}"] = str(d_f)
                        total_frac += d_f
                total_pp_exact = total_frac * u_k1_full
                seam_rec[f"({tA},{tB})"] = dict(
                    total_credit_units=str(total_frac),
                    total_dG_k1_pp_exact=float(total_pp_exact),
                    by_round_credit_units={str(r): str(v) for r, v in sorted(by_round.items())},
                    by_round_pp={str(r): float(v * u_k1_full) for r, v in sorted(by_round.items())},
                    contributing_faults=by_fault,
                )

            sim_key = "(1,1)" if n_arch == 3 else "(2,2)"
            stag_key = "(1,2)" if n_arch == 3 else "(2,3)"
            sim_u = Fraction(seam_rec[sim_key]["total_credit_units"])
            stag_u = Fraction(seam_rec[stag_key]["total_credit_units"])
            ratio = stag_u / sim_u
            inc_u = stag_u - sim_u
            cert_D[pname][f"N_arch={n_arch}"] = dict(
                cells=seam_rec,
                sim_units=str(sim_u),
                stag_units=str(stag_u),
                increment_units=str(inc_u),
                increment_pp_unrounded=float(inc_u * u_k1_full),
                exact_ratio=f"{ratio.numerator}/{ratio.denominator}",
                exact_ratio_float=float(ratio),
                unit_k1_full_pp_unrounded=float(u_k1_full),
            )

    return cert_D, cert_E


def cert_G_ab_touch_decomp(code_ab):
    """Item G (Exploratory Follow-Up): Per-configuration decomposition of AB_touch's +0.000256 pp step."""
    p_frac = Fraction(1, 1000)
    odds = p_frac / (1 - p_frac)
    pool = prior.ordinary_pool(code_ab)
    M = exact_mass_fraction(len(pool), p_frac)["M"]
    u_k2_full = float(Fraction(100) * (odds ** 2) / M)
    hz = [{j for j, v in enumerate(r) if v} for r in code_ab.json["HZ"]]
    nx = len(code_ab.json["HX"])
    qA, qB = 5, 12

    def fmt_spatial(extra):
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

    def fmt_full(extra):
        out = []
        for ptype, idx, t in extra:
            if ptype == "X":
                zf = [f"Z{zi}" for zi, s in enumerate(hz) if idx in s]
                out.append(f"X{idx}@t{t}({','.join(zf)})")
            elif ptype == "MZ":
                out.append(f"MZ{idx-nx}@t{t}")
            else:
                out.append(f"{ptype}{idx}@t{t}")
        return " + ".join(out)

    out_G = dict(
        label="Exploratory follow-up (outside frozen predictions)",
        unit_k2_full_pp=u_k2_full,
        four_units_pp=4.0 * u_k2_full,
        seams={},
    )

    for n_arch, cells in [(3, [(1, 1), (1, 2)]), (4, [(2, 2), (2, 3)])]:
        eng = MovingSeamEngine(code_ab, n_arch=n_arch)
        pool_packed = [eng.unit_packed(f) if f[0] in ("X", "MZ") else (0, 0, 0, 0) for f in pool]
        e_zero = (0, 0, 0, 0)
        e0 = [e_zero]
        onsets = sorted({t for c in cells for t in c})
        units = {(q, t): eng.unit_packed(("X", q, t)) for q in (qA, qB) for t in onsets}
        single_er = {(q, t): [e_zero, units[(q, t)]] for q in (qA, qB) for t in onsets}
        pair_er = {}
        for tA, tB in cells:
            a, b = units[(qA, tA)], units[(qB, tB)]
            ab = (a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2], a[3] ^ b[3])
            pair_er[(tA, tB)] = [e_zero, b, a, ab]

        cred = prior.cred
        m_thin = eng.marginal_thin_fast
        m_thick = eng.marginal_thick_fast

        def eval_cfg(lo0, hi0, tk0, tr0, ers):
            s = 0.0
            for elo, ehi, etk, elg in ers:
                dt = finalize(*m_thin(tk0 ^ etk, ers))
                dk = finalize(*m_thick(lo0 ^ elo, hi0 ^ ehi, ers))
                s += cred(dk, tr0 ^ elg) - cred(dt, tr0 ^ elg)
            return s / len(ers)

        per_cell = {c: C.defaultdict(lambda: dict(cnt=0, pos=0, neg=0, net_units=0.0, rounds=C.Counter(), sample=None)) for c in cells}
        cell_totals = {c: dict(nonzero=0, pos=0, neg=0, net_units=0.0, pos_units=0.0, neg_units=0.0) for c in cells}
        diff_by_spatial = C.defaultdict(lambda: dict(cnt=0, net_units=0.0, rounds=C.Counter(), sample=None))
        diff_total = dict(nonzero=0, pos=0, neg=0, net_units=0.0)

        n_pool = len(pool)
        # Only k=2 contributes to AB_touch (k=0,1 are 0), scan k=2 directly
        for i in range(n_pool):
            lo1, hi1, tk1, tr1 = pool_packed[i]
            fi = pool[i]
            for j in range(i + 1, n_pool):
                lo2, hi2, tk2, tr2 = pool_packed[j]
                lo0, hi0, tk0, tr0 = lo1 ^ lo2, hi1 ^ hi2, tk1 ^ tk2, tr1 ^ tr2
                g0 = eval_cfg(lo0, hi0, tk0, tr0, e0)
                sA = {t: eval_cfg(lo0, hi0, tk0, tr0, single_er[(qA, t)]) for t in onsets}
                sB = {t: eval_cfg(lo0, hi0, tk0, tr0, single_er[(qB, t)]) for t in onsets}
                vals = {}
                for c in cells:
                    tA, tB = c
                    gAB = eval_cfg(lo0, hi0, tk0, tr0, pair_er[c])
                    d = gAB - sA[tA] - sB[tB] + g0
                    vals[c] = d
                    if abs(d) > 1e-12:
                        extra = (fi, pool[j])
                        sk = fmt_spatial(extra)
                        rk = f"({fi[2]},{pool[j][2]})"
                        ct = cell_totals[c]
                        ct["nonzero"] += 1
                        ct["net_units"] += d
                        if d > 0:
                            ct["pos"] += 1
                            ct["pos_units"] += d
                        else:
                            ct["neg"] += 1
                            ct["neg_units"] += d
                        rec = per_cell[c][sk]
                        rec["cnt"] += 1
                        rec["net_units"] += d
                        rec["rounds"][rk] += 1
                        if d > 0:
                            rec["pos"] += 1
                        else:
                            rec["neg"] += 1
                        if rec["sample"] is None:
                            rec["sample"] = f"{fmt_full(extra)} -> {d:+.4f}"

                d_step = vals[cells[1]] - vals[cells[0]]
                if abs(d_step) > 1e-12:
                    extra = (fi, pool[j])
                    sk = fmt_spatial(extra)
                    rk = f"({fi[2]},{pool[j][2]})"
                    diff_total["nonzero"] += 1
                    diff_total["net_units"] += d_step
                    if d_step > 0:
                        diff_total["pos"] += 1
                    else:
                        diff_total["neg"] += 1
                    rec = diff_by_spatial[sk]
                    rec["cnt"] += 1
                    rec["net_units"] += d_step
                    rec["rounds"][rk] += 1
                    if rec["sample"] is None:
                        rec["sample"] = f"{fmt_full(extra)} -> {d_step:+.4f}"

        seam_entry = {}
        for c in cells:
            top_sp = sorted(
                [(k, dict(cnt=v["cnt"], pos=v["pos"], neg=v["neg"], net_units=round(v["net_units"], 6),
                          net_pp=round(v["net_units"] * u_k2_full, 6), rounds=dict(v["rounds"]), sample=v["sample"]))
                 for k, v in per_cell[c].items()],
                key=lambda x: -abs(x[1]["net_units"]),
            )[:10]
            seam_entry[f"({c[0]},{c[1]})"] = dict(
                totals=dict(
                    nonzero=cell_totals[c]["nonzero"],
                    pos=cell_totals[c]["pos"],
                    neg=cell_totals[c]["neg"],
                    net_units=round(cell_totals[c]["net_units"], 6),
                    net_pp=round(cell_totals[c]["net_units"] * u_k2_full, 6),
                    pos_units=round(cell_totals[c]["pos_units"], 6),
                    neg_units=round(cell_totals[c]["neg_units"], 6),
                ),
                top_spatial_classes=top_sp,
            )
        top_diff = sorted(
            [(k, dict(cnt=v["cnt"], net_units=round(v["net_units"], 6),
                      net_pp=round(v["net_units"] * u_k2_full, 6), rounds=dict(v["rounds"]), sample=v["sample"]))
             for k, v in diff_by_spatial.items()],
            key=lambda x: -abs(x[1]["net_units"]),
        )[:10]
        seam_entry["step_stag_minus_sim"] = dict(
            totals=dict(
                nonzero=diff_total["nonzero"],
                pos=diff_total["pos"],
                neg=diff_total["neg"],
                net_units=round(diff_total["net_units"], 6),
                net_pp=round(diff_total["net_units"] * u_k2_full, 6),
            ),
            top_spatial_classes=top_diff,
        )
        out_G["seams"][f"N_arch={n_arch}"] = seam_entry

    return out_G


def cert_H_ring2_mirror_break(code_pen):
    """Item H: Rooted-neighborhood certificate for Pen_coll (q4 vs. q5) on Pen_d4_mid."""
    d = code_pen.json
    hz = [set(j for j, v in enumerate(row) if v) for row in d["HZ"]]
    hx = [set(j for j, v in enumerate(row) if v) for row in d["HX"]]
    # Find boundary vs interior edges: an edge is on Z-boundary if it touches only 1 Z-face, X-boundary if 1 X-face
    z_deg_q = [sum(1 for s in hz if q in s) for q in range(d["n"])]
    x_deg_q = [sum(1 for s in hx if q in s) for q in range(d["n"])]

    def face_info(zi):
        qs = sorted(hz[zi])
        bnd_edges = [q for q in qs if z_deg_q[q] == 1]
        x_bnd_edges = [q for q in qs if x_deg_q[q] == 1]
        nbr_z = sorted(zj for zj in range(len(hz)) if zj != zi and (hz[zj] & hz[zi]))
        return dict(
            face=f"Z{zi}",
            weight=len(qs),
            qubits=qs,
            z_boundary_edges=bnd_edges,
            x_boundary_edges=x_bnd_edges,
            n_z_boundary_edges=len(bnd_edges),
            n_x_boundary_edges=len(x_bnd_edges),
            neighbor_z_faces=[f"Z{zj}" for zj in nbr_z],
            neighbor_z_weights=sorted(len(hz[zj]) for zj in nbr_z),
            neighbor_z_bnd_counts=sorted(sum(1 for q in hz[zj] if z_deg_q[q] == 1) for zj in nbr_z),
        )

    def rooted(q):
        r1_z = sorted(zi for zi, s in enumerate(hz) if q in s)
        r1_x = sorted(xi for xi, s in enumerate(hx) if q in s)
        r1_z_qs = set().union(*(hz[zi] for zi in r1_z))
        r2_z = sorted(zi for zi in range(len(hz)) if zi not in r1_z and (hz[zi] & r1_z_qs))
        return dict(
            qubit=q,
            r1_z_faces=[face_info(zi) for zi in r1_z],
            r1_x_checks=[dict(check=f"X{xi}", weight=len(hx[xi]), qubits=sorted(hx[xi])) for xi in r1_x],
            r1_z_weights_sorted=sorted(len(hz[zi]) for zi in r1_z),
            r1_x_weights_sorted=sorted(len(hx[xi]) for xi in r1_x),
            r1_z_bnd_counts_sorted=sorted(sum(1 for qq in hz[zi] if z_deg_q[qq] == 1) for zi in r1_z),
            r2_z_count=len(r2_z),
            r2_z_faces=[face_info(zi) for zi in r2_z],
            r2_z_weights_sorted=sorted(len(hz[zi]) for zi in r2_z),
            r2_z_bnd_counts_sorted=sorted(sum(1 for qq in hz[zi] if z_deg_q[qq] == 1) for zi in r2_z),
            r2_z_x_bnd_counts_sorted=sorted(sum(1 for qq in hz[zi] if x_deg_q[qq] == 1) for zi in r2_z),
        )

    r4 = rooted(4)
    r5 = rooted(5)
    # Compare their non-shared exit faces specifically: Z3 (q4's exit) vs Z6 (q5's exit)
    exit_cmp = dict(
        shared_face=face_info(5),
        q4_exit_Z3=face_info(3),
        q5_exit_Z6=face_info(6),
        r1_identical=(
            r4["r1_z_weights_sorted"] == r5["r1_z_weights_sorted"]
            and r4["r1_z_bnd_counts_sorted"] == r5["r1_z_bnd_counts_sorted"]
        ),
        r1_x_weights_diff=(r4["r1_x_weights_sorted"], r5["r1_x_weights_sorted"]),
        r2_z_count_diff=(r4["r2_z_count"], r5["r2_z_count"]),
        r2_z_bnd_diff=(r4["r2_z_bnd_counts_sorted"], r5["r2_z_bnd_counts_sorted"]),
        r2_z_x_bnd_diff=(r4["r2_z_x_bnd_counts_sorted"], r5["r2_z_x_bnd_counts_sorted"]),
    )
    return dict(q4=r4, q5=r5, comparison=exit_cmp)


def main():
    t0 = time.time()
    codes = {
        "Pen_d4_mid": CorrectedPatchCode(ensure_patch("Pen_d4_mid")),
        "AB_2scar": CorrectedPatchCode(ensure_patch("AB_2scar")),
    }
    print("Running Cert A (spot checks)...", flush=True)
    cA = cert_A_spot_checks()
    print(f"  Cert A total: {cA['grand_total_checks']} checks, {cA['grand_total_mismatches']} mismatches, max={cA['grand_max_posterior_difference']}", flush=True)

    print("Running Cert D & E (exact rational k=1 counting + k=2 quantum)...", flush=True)
    cD, cE = cert_D_and_E(codes)
    for pn, pv in cD.items():
        for nk, nv in pv.items():
            print(f"  Cert D {pn} {nk}: sim={nv['sim_units']} stag={nv['stag_units']} ratio={nv['exact_ratio']} inc={nv['increment_pp_unrounded']:.9f} pp", flush=True)
    for pn, pv in cE.items():
        print(f"  Cert E {pn}: M={pv['M_float']:.9f} | 1-unit k2={pv['unit_k2_full_pp']:.9f} pp | atomic(1/8)={pv['unit_k2_atomic_eighth_pp']:.9f} pp", flush=True)

    print("Running Cert H (Pen_coll Ring-1/Ring-2 mirror break)...", flush=True)
    cH = cert_H_ring2_mirror_break(codes["Pen_d4_mid"])
    print(f"  Cert H: r1_z_identical={cH['comparison']['r1_identical']} | r1_x={cH['comparison']['r1_x_weights_diff']} | r2_z_cnt={cH['comparison']['r2_z_count_diff']}", flush=True)

    print("Running Cert G (exploratory AB_touch +0.000256 pp decomposition)...", flush=True)
    cG = cert_G_ab_touch_decomp(codes["AB_2scar"])
    for nk, nv in cG["seams"].items():
        print(f"  Cert G {nk}: step_stag_minus_sim = {nv['step_stag_minus_sim']['totals']}", flush=True)

    out = dict(
        cert_A_spot_checks=cA,
        cert_D_k1_counting=cD,
        cert_E_k2_quantum=cE,
        cert_G_ab_touch_exploratory=cG,
        cert_H_pen_coll_mirror_break=cH,
        elapsed_seconds=round(time.time() - t0, 2),
    )
    out_path = RES_DIR / "paper5_certificates.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nALL CERTIFICATES COMPLETE in {out['elapsed_seconds']}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
