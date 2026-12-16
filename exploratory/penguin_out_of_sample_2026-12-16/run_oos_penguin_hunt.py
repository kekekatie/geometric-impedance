"""Out-of-Sample Replication of Astra's Penguin Discoveries (Beyond World 7).

Branch: experiment/penguin-out-of-sample-2026-12-16 (off untouched engine commit 84130b97).
Tests Astra's two explicit open challenges outside World 7:
  1. Window-empty vs. window-positive census across fresh worlds k in 0..24 (k != 7):
     - Does a window-empty branch ever reach another free choice ('guess') before jamming?
     - What is the causal delay (steps from window loss to local jam)?
     - Do window-positive sibling controls ever jam in the same horizon?
  2. Single-world constraint-handoff detector + mid-chain delay intervention (h = 0..7)
     on independent non-World-7 jamming trajectories:
     - Does the singleton->binary->singleton handoff accuracy stay near 99-100%?
     - Does withholding a mid-chain tile produce the half-speed head-on collision law?
"""

import collections as C
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
PF_DIR = REPO / "exploratory" / "accretion_pilot" / "expansion_front_paper" / "paired-front"
OUT_DIR = ROOT / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(PF_DIR))
import paired_front as P  # noqa: E402

L, D, SN, Sl = P.L, P.D, P.SN, P.SN.Sl
EPS = 1e-9


def win_area(tris, rank):
    try:
        reg = Sl.region(Sl.constraints(tris, rank))
        return float(Sl.area(reg))
    except Exception:
        return 0.0


def ekey(e):
    """6-decimal rounded edge key matching Astra's location-key convention."""
    a, b = e[0], e[1]
    p1 = (round(a.real, 6), round(a.imag, 6))
    p2 = (round(b.real, 6), round(b.imag, 6))
    return (p1, p2) if p1 <= p2 else (p2, p1)


def vkey(z):
    return (round(z.real, 6), round(z.imag, 6))


def run_forced_to_stop(start_tris, rank, max_steps=45, seed=12345, keep_win_pos=False):
    """Run ordinary SN.patient growth from start_tris, recording events until jam or max_steps.
    If keep_win_pos=True, at any subsequent guess pick a window-positive candidate so the control
    stays strictly window-positive.
    """
    q = L.Patch(list(start_tris))
    rng = random.Random(seed)
    first_guess = None
    first_jam = None
    for step in range(1, max_steps + 1):
        before = L.Patch(q.tris)
        if keep_win_pos and len(before.tris) > 1200:
            break
        status, _, mode = SN.patient(q, rng)
        if status != "ok":
            first_jam = dict(step=step, tris=len(before.tris), status=status, area_at_jam=win_area(before.tris, rank) if len(before.tris) <= 900 else None)
            break
        if mode == "guess":
            if first_guess is None:
                first_guess = dict(step=step, tris=len(q.tris))
            if keep_win_pos and len(q.tris) <= 900 and win_area(q.tris, rank) < EPS:
                # Switch to the other candidate on the same guess edge if it keeps window positive
                fr = before.frontier()
                opts = SN.ordered(D.candidates(before, *fr[0][:3]))
                for t in opts:
                    if win_area(before.tris + [t], rank) >= EPS:
                        q = L.Patch(before.tris + [t])
                        break
    return dict(
        start_tris=len(start_tris),
        end_tris=len(q.tris),
        first_guess=first_guess,
        first_jam=first_jam,
    )


def scan_fresh_worlds(world_ids, max_entry_steps=35, follow_steps=85):
    """Part 1: Scan fresh worlds (excluding World 7) for window-empty / window-positive sibling forks."""
    t0 = time.time()
    cs_all = P.centres(80)
    forks = []
    worlds_checked = 0

    for k in world_ids:
        if k == 7:
            continue
        cs = P.common_state(k, cs_all[k])
        if cs is None:
            continue
        worlds_checked += 1
        base, _, _, pair, meta = cs
        rank = Sl.rank_of(base)

        for arm_idx, arm_name in ((0, "A"), (1, "B")):
            q = L.Patch(base + [pair[arm_idx]])
            rng = random.Random(P.SEED0 * 1000 + k * 7919 + arm_idx)
            a0 = win_area(q.tris, rank)
            if a0 < EPS:
                continue

            found_here = False
            for step in range(1, max_entry_steps + 1):
                before = L.Patch(q.tris)
                if len(before.tris) > 650:
                    break
                status, _, mode = SN.patient(q, rng)
                if status != "ok":
                    break
                if mode != "guess":
                    continue
                # At this guess step, test both options on frontier()[0] and frontier()[-1]
                fr = before.frontier()
                for end_lbl, edge in (("first", fr[0]), ("last", fr[-1])):
                    opts = SN.ordered(D.candidates(before, *edge[:3]))
                    if len(opts) != 2:
                        continue
                    areas = [win_area(before.tris + [t], rank) for t in opts]
                    if (areas[0] < EPS) != (areas[1] < EPS):
                        empty_i = 0 if areas[0] < EPS else 1
                        pos_i = 1 - empty_i
                        # Follow BOTH siblings forward!
                        res_empty = run_forced_to_stop(before.tris + [opts[empty_i]], rank, max_steps=follow_steps, seed=9000 + k * 17 + arm_idx, keep_win_pos=False)
                        res_pos = run_forced_to_stop(before.tris + [opts[pos_i]], rank, max_steps=follow_steps, seed=9000 + k * 17 + arm_idx, keep_win_pos=True)
                        rec = dict(
                            world=k, arm=arm_name, entry_step=step, end_lbl=end_lbl,
                            entry_tris=len(before.tris) + 1,
                            parent_area=win_area(before.tris, rank),
                            empty_opt_idx=empty_i, pos_opt_idx=pos_i,
                            pos_area=areas[pos_i],
                            empty_outcome=res_empty,
                            pos_outcome=res_pos,
                        )
                        forks.append(rec)
                        eg = res_empty["first_guess"]["step"] if res_empty["first_guess"] else None
                        ej = res_empty["first_jam"]["step"] if res_empty["first_jam"] else None
                        pg = res_pos["first_guess"]["step"] if res_pos["first_guess"] else None
                        pj = res_pos["first_jam"]["step"] if res_pos["first_jam"] else None
                        print(
                            f"  FOUND w={k:2d}{arm_name} step={step:2d} ({end_lbl:5s}) tris={len(before.tris)+1:4d} | "
                            f"EMPTY: guess={eg} jam={ej} | POS: guess={pg} jam={pj}",
                            flush=True,
                        )
                        found_here = True
                        break
                if found_here:
                    break

        if k % 5 == 0:
            print(f"  [scanned up to world {k}, forks={len(forks)}, sec={round(time.time()-t0,1)}]", flush=True)
    summary = dict(
        worlds_checked=worlds_checked,
        total_sibling_forks=len(forks),
        empty_jams=sum(1 for f in forks if f["empty_outcome"]["first_jam"] is not None),
        empty_guess_before_jam=sum(
            1 for f in forks
            if f["empty_outcome"]["first_guess"] is not None
            and (f["empty_outcome"]["first_jam"] is None or f["empty_outcome"]["first_guess"]["step"] < f["empty_outcome"]["first_jam"]["step"])
        ),
        empty_pure_forced_to_jam=sum(
            1 for f in forks
            if f["empty_outcome"]["first_jam"] is not None and f["empty_outcome"]["first_guess"] is None
        ),
        pos_jams=sum(1 for f in forks if f["pos_outcome"]["first_jam"] is not None),
        elapsed_seconds=round(time.time() - t0, 2),
    )
    print("\n=== PART 1 SUMMARY ===", flush=True)
    print(json.dumps(summary, indent=2), flush=True)
    return dict(summary=summary, forks=forks)


def forced_batch_step(patch, skip_dkeys=None, skip_blocked=False):
    """One standard forced batch (matching Astra's engine rule):
    scan all frontier edges, collect singleton proposals (deduplicated by dkey),
    optionally withhold tiles in skip_dkeys, check legality before insertion.
    Returns (added_tris, blocked_edges, singletons_by_ek, binaries_by_ek).
    """
    skip_dkeys = skip_dkeys or set()
    fr = patch.frontier()
    forced = {}
    blocked = []
    singletons = {}
    binaries = {}
    for e in fr:
        ek = ekey(e)
        cs = D.candidates(patch, *e[:3])
        if not cs:
            blocked.append(ek)
        elif len(cs) == 1:
            singletons[ek] = cs[0]
            k = P.dk(cs[0])
            if k not in skip_dkeys:
                forced.setdefault(k, cs[0])
        elif len(cs) == 2:
            binaries[ek] = cs

    if blocked and not skip_blocked:
        return [], blocked, singletons, binaries

    added = []
    for k, t in forced.items():
        if patch.legal(t):
            patch.add(t)
            added.append(t)
    return added, blocked, singletons, binaries


def analyze_one_world_handoffs_and_delay(fork_rec):
    """Part 2: Run Astra's exact single-world handoff detector + mid-chain delay h=0..7 on a fresh world."""
    k = fork_rec["world"]
    arm_idx = 0 if fork_rec["arm"] == "A" else 1
    cs_all = P.centres(80)
    base, _, _, pair, _ = P.common_state(k, cs_all[k])
    q = L.Patch(base + [pair[arm_idx]])
    rng = random.Random(P.SEED0 * 1000 + k * 7919 + arm_idx)

    # Replay to entry_step
    for step in range(1, fork_rec["entry_step"]):
        status, _, _ = SN.patient(q, rng)
        assert status == "ok"
    before = L.Patch(q.tris)
    fr = before.frontier()
    edge = fr[0] if fork_rec["end_lbl"] == "first" else fr[-1]
    opts = SN.ordered(D.candidates(before, *edge[:3]))
    start_tris = list(before.tris) + [opts[fork_rec["empty_opt_idx"]]]

    # Run pure forced batches until first jam, recording snapshots
    q = L.Patch(list(start_tris))
    snapshots = []
    jam_step = None
    max_s = (fork_rec["empty_outcome"]["first_jam"]["step"] if fork_rec["empty_outcome"]["first_jam"] else 60) + 2

    for s in range(1, max_s + 1):
        snap_before = L.Patch(q.tris)
        added, blocked, singles, bins = forced_batch_step(q, skip_blocked=False)
        snapshots.append(dict(step=s, before=snap_before, added=added, blocked=blocked, singles=singles, bins=bins))
        if blocked:
            jam_step = s
            break
        if not added:
            break

    # Run Astra's exact single-world handoff detector across steps 1 .. jam_step-1
    preds_total = 0
    preds_matched = 0
    # Store confirmed directed edges: (step, src_ek, src_dk) -> (step+1, dst_ek, dst_dk)
    links = []
    for idx in range(len(snapshots) - 1):
        cur = snapshots[idx]
        nxt = snapshots[idx + 1]
        snap = cur["before"]
        # Map vertex -> binary edges touching it
        v_to_bins = C.defaultdict(list)
        for bek in cur["bins"]:
            v_to_bins[bek[0]].append(bek)
            v_to_bins[bek[1]].append(bek)

        # Build edge lookup for exact geometry
        fr_map = {ekey(e): e for e in snap.frontier()}
        nxt_singles_dk = {ek: P.dk(t) for ek, t in nxt["singles"].items()}

        for sek, st in cur["singles"].items():
            adj_bins = set(v_to_bins[sek[0]]) | set(v_to_bins[sek[1]])
            if not adj_bins:
                continue
            # Add compulsory tile alone to a scratch copy
            scratch = L.Patch(list(snap.tris))
            if not scratch.legal(st):
                continue
            scratch.add(st)
            for bek in adj_bins:
                be = fr_map[bek]
                rem = D.candidates(scratch, *be[:3])
                if len(rem) == 1:
                    preds_total += 1
                    pdk = P.dk(rem[0])
                    if nxt_singles_dk.get(bek) == pdk:
                        preds_matched += 1
                        links.append((cur["step"], sek, P.dk(st), bek, pdk))

    # Build longest chain in DAG of confirmed links: node = (step, ek, dk)
    adj = C.defaultdict(list)
    nodes = set()
    for s, sek, sdk, bek, bdk in links:
        u = (s, sek, sdk)
        v = (s + 1, bek, bdk)
        adj[u].append(v)
        nodes.add(u)
        nodes.add(v)

    memo = {}
    def longest_from(u):
        if u in memo:
            return memo[u]
        best = [u]
        for v in adj[u]:
            cand = [u] + longest_from(v)
            if len(cand) > len(best):
                best = cand
        memo[u] = best
        return best

    # Find longest chain overall AND longest chain ending right at jam_step - 1 (feeding the jam!)
    all_chains = [longest_from(u) for u in nodes]
    longest_overall = max(all_chains, key=len) if all_chains else []
    jam_feeding = [c for c in all_chains if c[-1][0] == jam_step - 1]
    best_jam_chain = max(jam_feeding, key=len) if jam_feeding else longest_overall

    # Mid-chain delay intervention (h = 0..7) on best_jam_chain!
    delay_results = None
    if len(best_jam_chain) >= 6:
        mid_idx = len(best_jam_chain) // 2
        target_step, target_ek, target_dk = best_jam_chain[mid_idx]
        jam_steps_by_h = []
        blocked_counts_by_h = []
        for h in range(8):
            q_d = L.Patch(list(start_tris))
            j_s = None
            b_cnt = 0
            for s in range(1, max_s + 20):
                skip = {target_dk} if (target_step <= s < target_step + h) else set()
                added, blocked, _, _ = forced_batch_step(q_d, skip_dkeys=skip, skip_blocked=False)
                if blocked:
                    j_s = s
                    b_cnt = len(blocked)
                    break
                if not added:
                    break
            jam_steps_by_h.append(j_s)
            blocked_counts_by_h.append(b_cnt)
        delay_results = dict(
            chain_len=len(best_jam_chain),
            chain_start_step=best_jam_chain[0][0],
            chain_end_step=best_jam_chain[-1][0],
            withheld_index=mid_idx,
            withheld_step=target_step,
            jam_steps_h0_to_h7=jam_steps_by_h,
            blocked_counts_h0_to_h7=blocked_counts_by_h,
        )

    out = dict(
        world=k, arm=fork_rec["arm"], entry_step=fork_rec["entry_step"], end_lbl=fork_rec["end_lbl"],
        jam_step=jam_step,
        handoff_predictions_total=preds_total,
        handoff_predictions_matched=preds_matched,
        handoff_accuracy=round(preds_matched / preds_total, 6) if preds_total else None,
        longest_chain_len=len(longest_overall),
        best_jam_chain_len=len(best_jam_chain),
        delay_intervention=delay_results,
    )
    print(f"\n=== PART 2: World {k}{fork_rec['arm']} (jam at +{jam_step}) ===", flush=True)
    print(f"  Handoffs: {preds_matched}/{preds_total} ({out['handoff_accuracy']}) | longest_chain={len(longest_overall)} | jam_chain={len(best_jam_chain)}", flush=True)
    if delay_results:
        print(f"  Delay h=0..7 (withheld step {delay_results['withheld_step']}): jam_steps = {delay_results['jam_steps_h0_to_h7']}", flush=True)
    return out


def main():
    p1 = scan_fresh_worlds(list(range(25)), max_entry_steps=25, follow_steps=45)
    # Select up to 4 clean non-World-7 pure-forced-to-jam trajectories with distinct (entry_tris, jam_step) and delay >= 10
    cands = [
        f for f in p1["forks"]
        if f["empty_outcome"]["first_jam"] is not None
        and f["empty_outcome"]["first_guess"] is None
        and f["empty_outcome"]["first_jam"]["step"] >= 10
    ]
    seen_sig = set()
    selected = []
    for f in sorted(cands, key=lambda x: (-x["empty_outcome"]["first_jam"]["step"], x["world"])):
        sig = (f["entry_tris"], f["empty_outcome"]["first_jam"]["step"], round(f["parent_area"], 8))
        if sig not in seen_sig:
            seen_sig.add(sig)
            selected.append(f)
        if len(selected) == 4:
            break

    p2 = [analyze_one_world_handoffs_and_delay(f) for f in selected]
    full_out = dict(part1_census=p1, part2_handoff_and_delay=p2)
    out_path = OUT_DIR / "oos_penguin_hunt.json"
    out_path.write_text(json.dumps(full_out, indent=2) + "\n", encoding="utf-8")
    print(f"\nSAVED -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
