"""Held-out Multi-World Penguin Replication (k in 25..79) + Out-of-Sample Agreement Check.

Protocol frozen in PROTOCOL_OOS_MULTIWORLD.md (P1-P4).
1. Scans held-out worlds k in 25..79 (55 fresh worlds) for window-empty / window-positive forks.
2. Runs single-world constraint-handoff detector + half-speed delay (h=0..7) on every newly
   discovered DISTINCT entry geometry (distinct from World 7 and World 1B).
3. Runs Astra's exact two-sided Redundant Agreement scan (12-16-AGREEMENT) on World 1B and
   every newly discovered distinct geometry, plus saves chain coordinates for Figure 2!
"""

import collections as C
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "results"
sys.path.insert(0, str(ROOT))

import run_oos_penguin_hunt as H  # noqa: E402

L, D, SN, Sl, P = H.L, H.D, H.SN, H.Sl, H.P


def run_agreement_and_chain_coords(fork_rec):
    """Run Astra's exact two-sided Agreement scan (12-16-AGREEMENT) + extract chain geometry."""
    k = fork_rec["world"]
    arm_idx = 0 if fork_rec["arm"] == "A" else 1
    cs_all = P.centres(80)
    base, _, _, pair, _ = P.common_state(k, cs_all[k])
    q = L.Patch(base + [pair[arm_idx]])
    rng = random.Random(P.SEED0 * 1000 + k * 7919 + arm_idx)

    for step in range(1, fork_rec["entry_step"]):
        status, _, _ = SN.patient(q, rng)
        assert status == "ok"
    before = L.Patch(q.tris)
    fr = before.frontier()
    edge = fr[0] if fork_rec["end_lbl"] == "first" else fr[-1]
    opts = SN.ordered(D.candidates(before, *edge[:3]))
    start_tris = list(before.tris) + [opts[fork_rec["empty_opt_idx"]]]

    # Run pure forced batches until jam
    q = L.Patch(list(start_tris))
    snaps = []
    jam_step = None
    max_s = (fork_rec["empty_outcome"]["first_jam"]["step"] if fork_rec["empty_outcome"]["first_jam"] else 50) + 2
    for s in range(1, max_s + 1):
        sb = L.Patch(q.tris)
        added, blocked, singles, bins = H.forced_batch_step(q, skip_blocked=False)
        snaps.append(dict(step=s, before=sb, added=added, blocked=blocked, singles=singles, bins=bins))
        if blocked:
            jam_step = s
            break
        if not added:
            break

    # 1. Astra's Agreement scan: on each binary edge, look for two actual placements in the
    #    following batch touching DIFFERENT endpoints of that edge, each leaving 1 candidate alone.
    occ_total = 0
    occ_agree = 0
    occ_conflict = 0
    occ_placed_next = 0
    distinct_edges = set()
    type_counts = C.Counter()

    for idx in range(len(snaps) - 2):
        cur = snaps[idx]
        nxt = snaps[idx + 1]
        snap = cur["before"]
        # Map vertex -> added triangles touching that vertex in cur["added"]
        v_to_added = C.defaultdict(list)
        for t in cur["added"]:
            # triangle vertices are t[1], t[2], t[3]
            for v in (t[1], t[2], t[3]):
                v_to_added[H.vkey(v)].append(t)

        fr_map = {H.ekey(e): e for e in snap.frontier()}
        nxt_placed_dks = {P.dk(t) for t in nxt["added"]}

        for bek in cur["bins"]:
            v0, v1 = bek[0], bek[1]
            cands0 = v_to_added.get(v0, [])
            cands1 = v_to_added.get(v1, [])
            if not cands0 or not cands1:
                continue
            be = fr_map[bek]
            dec0 = []
            for t in cands0:
                sc = L.Patch(list(snap.tris))
                if sc.legal(t):
                    sc.add(t)
                    rem = D.candidates(sc, *be[:3])
                    if len(rem) == 1:
                        dec0.append((t, rem[0]))
            if not dec0:
                continue
            dec1 = []
            for t in cands1:
                if any(P.dk(t) == P.dk(t0) for t0, _ in dec0):
                    continue
                sc = L.Patch(list(snap.tris))
                if sc.legal(t):
                    sc.add(t)
                    rem = D.candidates(sc, *be[:3])
                    if len(rem) == 1:
                        dec1.append((t, rem[0]))
            if not dec1:
                continue
            # Check first decisive pair
            t0, r0 = dec0[0]
            t1, r1 = dec1[0]
            occ_total += 1
            distinct_edges.add(bek)
            if P.dk(r0) == P.dk(r1):
                occ_agree += 1
                type_counts[int(r0[0])] += 1
                if P.dk(r0) in nxt_placed_dks:
                    occ_placed_next += 1
            else:
                occ_conflict += 1

    # 2. Extract final-patch geometry + jam-feeding chain edge midpoints for plotting Figure 2
    jam_snap = snaps[-1]
    patch_tris_xy = [
        [int(t[0]), [round(t[1].real, 5), round(t[1].imag, 5)],
         [round(t[2].real, 5), round(t[2].imag, 5)],
         [round(t[3].real, 5), round(t[3].imag, 5)]]
        for t in jam_snap["before"].tris
    ]
    blocked_xy = [[list(ek[0]), list(ek[1])] for ek in jam_snap["blocked"]]

    # Re-collect confirmed links to export the longest jam-feeding chain coordinates
    links = []
    for idx in range(len(snaps) - 1):
        cur = snaps[idx]
        nxt = snaps[idx + 1]
        snap = cur["before"]
        v_to_bins = C.defaultdict(list)
        for bek in cur["bins"]:
            v_to_bins[bek[0]].append(bek)
            v_to_bins[bek[1]].append(bek)
        fr_map = {H.ekey(e): e for e in snap.frontier()}
        nxt_singles_dk = {ek: P.dk(t) for ek, t in nxt["singles"].items()}
        for sek, st in cur["singles"].items():
            adj_bins = set(v_to_bins[sek[0]]) | set(v_to_bins[sek[1]])
            if not adj_bins:
                continue
            sc = L.Patch(list(snap.tris))
            if not sc.legal(st):
                continue
            sc.add(st)
            for bek in adj_bins:
                rem = D.candidates(sc, *fr_map[bek][:3])
                if len(rem) == 1 and nxt_singles_dk.get(bek) == P.dk(rem[0]):
                    links.append((cur["step"], sek, bek))

    adj = C.defaultdict(list)
    nodes = set()
    for s, sek, bek in links:
        u = (s, sek)
        v = (s + 1, bek)
        adj[u].append(v)
        nodes.add(u)
        nodes.add(v)

    memo = {}
    def lfrom(u):
        if u in memo:
            return memo[u]
        best = [u]
        for v in adj[u]:
            c = [u] + lfrom(v)
            if len(c) > len(best):
                best = c
        memo[u] = best
        return best

    all_ch = [lfrom(u) for u in nodes]
    longest_ch = max(all_ch, key=len) if all_ch else []
    jam_ch = max([c for c in all_ch if c[-1][0] == jam_step - 1], key=len) if any(c[-1][0] == jam_step - 1 for c in all_ch) else longest_ch

    def ser_chain(ch):
        return [dict(step=s, p0=list(ek[0]), p1=list(ek[1])) for s, ek in ch]

    out = dict(
        world=k, arm=fork_rec["arm"], jam_step=jam_step,
        agreement=dict(
            occurrences_total=occ_total,
            agree=occ_agree,
            conflict=occ_conflict,
            placed_in_next_batch=occ_placed_next,
            distinct_edges=len(distinct_edges),
            type_counts=dict(type_counts),
        ),
        longest_chain_coords=ser_chain(longest_ch),
        jam_chain_coords=ser_chain(jam_ch),
        blocked_edges_xy=blocked_xy,
        n_patch_tris=len(patch_tris_xy),
        patch_tris_xy=patch_tris_xy,
    )
    print(f"AGREEMENT World {k}{fork_rec['arm']}: {out['agreement']}", flush=True)
    return out


import argparse


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=25)
    ap.add_argument("--end", type=int, default=80)
    ap.add_argument("--with-w1b", action="store_true")
    ap.add_argument("--tag", default="25_79")
    args = ap.parse_args()

    t0 = time.time()
    prev = json.loads((OUT_DIR / "oos_penguin_hunt.json").read_text(encoding="utf-8"))
    w1b_fork = prev["part1_census"]["forks"][0]
    known_sigs = {(w1b_fork["entry_tris"], w1b_fork["empty_outcome"]["first_jam"]["step"], round(w1b_fork["parent_area"], 8))}

    w1b_extra = None
    if args.with_w1b:
        print("Running Agreement & chain export on World 1B...", flush=True)
        w1b_extra = run_agreement_and_chain_coords(w1b_fork)

    print(f"\nScanning held-out worlds k={args.start}..{args.end-1}...", flush=True)
    p1_held = H.scan_fresh_worlds(list(range(args.start, args.end)), max_entry_steps=25, follow_steps=45)

    new_distinct = []
    for f in sorted(p1_held["forks"], key=lambda x: (-(x["empty_outcome"]["first_jam"]["step"] if x["empty_outcome"]["first_jam"] else 0), x["world"])):
        ej = f["empty_outcome"]["first_jam"]
        if ej is None or f["empty_outcome"]["first_guess"] is not None or ej["step"] < 10:
            continue
        sig = (f["entry_tris"], ej["step"], round(f["parent_area"], 8))
        if sig not in known_sigs:
            known_sigs.add(sig)
            new_distinct.append(f)

    print(f"\nFound {len(new_distinct)} NEW distinct entry geometries in k={args.start}..{args.end-1}!", flush=True)
    new_p2 = []
    new_agr = []
    for f in new_distinct[:3]:
        new_p2.append(H.analyze_one_world_handoffs_and_delay(f))
        new_agr.append(run_agreement_and_chain_coords(f))

    out = dict(
        range=[args.start, args.end],
        heldout_census=p1_held,
        world_1B_agreement_and_geom=w1b_extra,
        new_distinct_handoff_delay=new_p2,
        new_distinct_agreement_and_geom=new_agr,
        elapsed_seconds=round(time.time() - t0, 2),
    )
    out_path = OUT_DIR / f"heldout_{args.tag}.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"\nCOMPLETE {args.tag} in {out['elapsed_seconds']}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
