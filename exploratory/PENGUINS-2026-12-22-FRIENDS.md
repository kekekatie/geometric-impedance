# 🐧 A lone 7, and an 8 with friends

22 December 2026 · Katie and Claude (Opus 5.6) · exploratory follow-up to [Mirror](PENGUINS-2026-12-21-MIRROR.md) and [Four steps](PENGUINS-2026-12-21-FOUR-STEPS.md)

**For Katie, when you come back.** Two worlds never differ by just one tile along a walk. A change always has a partner. An unchanged tile in the middle works like a closed door, so each side has to balance by itself. That is why most 8s come with friends. About 18% of the 8s have no door and still never come alone. That is the open mystery. Start at **Next**, below.

![A lone 7 beside an 8 with friends](penguin_friends_2026-12-22/lone_7_and_8_with_friends.png)

## Set-up

Take two pentagrid tilings with nearby offsets in one fixed lift. Join two half-tiles found in both worlds with a straight line. Write down the type of each half-tile crossed: 0 thick, 1 thin. Compare the two strings. This is new C++ code written from the notes, not the FourStepsStudy engine. It works in floating point and rejects lines that pass within 0.000001 of a vertex of a crossed tile (0.02 when choosing the pictured examples).

A **lone swap** means equal-length strings with exactly two mismatches, 0/1 at one and 1/0 at the other. The **gap** is the distance between them in tiles.

## 1. The five-position dial is a quarter-turn rhythm

With the relabelling from Four steps, the dial updates as s' = 3s + 4 + 2b modulo 5. Modulo 5, 3 × 3 = −1, so 3 behaves like a quarter turn (like *i*). The dial therefore holds the sum of b × i^(tiles remaining), reduced modulo 5, plus a term depending only on length. In pictures, each type 1 tile gives a push, and the push direction turns a quarter each step.

- Checked on all 131,070 strings of length 1 to 16: 0 mismatches (`dial.py`).
- It restates the known blindness to swaps four apart: those pushes point the same way.
- The five comes from quarter turns fitting modulo 5. Nothing here ties it to fivefold symmetry.

## 2. Which gaps occur alone

| Run (patch radius, endpoint radius, offset pairs, seed) | Walks | 2 | 3 | 4 | 5 | 7 | 11 | 13 | 25 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 24, 21, 170, seed 11 | 161,903,414 | 9,619,404 | 2,638,387 | 1,998 | 17,938 | 37,587 | 102 | 730 | 2 |
| 34, 30, 28, seed 12 | 105,461,602 | 4,173,781 | 1,076,974 | 797 | 6,193 | 16,200 | 80 | 333 | 6 |

No other gap occurred alone. Every gap-4 case inspected (1,683, in the two `gaps` runs) was 00001 against 10000, the pattern reported in Mirror with the type labels exchanged.

**Withdrawn the same morning.** The first runs gave only 2, 3, 4, 5, 7, 11 and 13, all Fibonacci or Lucas numbers, with 8 "missing". Larger patches then gave 25, which is neither. The golden reading is dropped. 8 is not special either: 6, 9, 10 and 12 are also never alone.

The types along single lines do not forbid a lone 8. For 26 candidate patterns, both versions occur somewhere (`language.cpp`). They were never found in the same place in two worlds.

## 3. Changes have partners, and an unchanged tile is a closed door

- **No walk differed at exactly one tile**: 0 of 23,852,370 equal-length differing walks (`single_change.cpp`).
- **No lone swap had an unchanged tile between its ends**: 0 of 6,097,030 (seeds 21 and 22).
- Neighbouring opposite mismatches eight apart are common: 9,529,054 in the two runs above. None was a lone swap. In about 98% the nearest other mismatch was one or two tiles away.
- In about 82% of the gap-8 pairs (seeds 21 and 22; 78% in the larger-patch run) an unchanged tile lies between the two.

Reading: if an unchanged tile lies between two mismatches, each side has to balance by itself, so each needs its own partner. This accounts for the 82%. It rests on the counted rule that one mismatch never occurs alone. That rule is not proved here.

## Limits

- Walks overlap and share tiles and offsets, so counts are not independent trials. Gap 25 rests on eight walks from four offset pairs.
- These are completed tilings, compared after the fact. Nothing here shows a change moving along a growing front.
- "Never" means never in these runs.
- The two pictured walks were chosen for being short and clear.

## Next

1. **The stubborn 18%.** These 8s cross one unbroken rearrangement, as a lone 7 does, yet always have company. What stops them lining up? Compare them with the lone 7s, starting from `company.cpp`.
2. **Prove or break the partner rule.** Can two fixed-lift tilings ever differ at exactly one half-tile along a line between shared tiles? For Astra.
3. **Half-believed idea, untested.** The smallest memory that can tell where it has been in an aperiodic world is a rhythm, not a store. It is wrong if small dials with no rhythm do as well. The stronger version, that better dials prefer a golden rhythm, has no evidence yet.
4. Do the lone gaps continue past 25, and is there a rule in 2, 3, 4, 5, 7, 11, 13, 25?

## Replay

In `penguin_friends_2026-12-22`, with g++ and Python 3 (`draw.py` also needs cairocffi and the Inter font):

```sh
python3 dial.py
for f in gaps language company single_change pick_examples; do g++ -std=c++17 -O3 -march=native $f.cpp -o $f; done
./gaps 24 21 60 78          # patch radius, endpoint radius, offset pairs, seed
./company 24 21 170 11      # section 2; also 34 30 28 12
./company 24 21 40 21       # section 3; also seed 22
./single_change 24 21 40 31
./language 20 17 24 5
./pick_examples > ex.json && python3 draw.py
```

Saved outputs are in `results/`. In the `company` output the columns are lone swaps (offset pairs containing one), all neighbouring opposite pairs, and those with no unchanged tile between.
