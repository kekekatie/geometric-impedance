# Pre-Registered Protocol: Dissecting the Separated-Control Ghost on `d=(4,4)`

*Branch: `experiment/separated-ghost-d4-2026-11-30`. Frozen before running any forensic scoring.*

## 1. Scientific Question
In `experiment/two-scar-lightcone-d4-2026-11-28` (`16832d2`), even after revealing the true erasure onset $t_0 \in \{1, 2\}$, both spatially separated control pairs (`ovR12 = 0`, zero shared $X$-logical bridges of weight $\le 6$) retained a genuine pure-$k=2$ super-additive residual:
- **`Pen_sep (q9, q11)`** on `Pen_d4_mid` (`n=26`): Known-$t_0$ $R_{AB} = 1.090\times$ ($\Delta G_{AB} = +0.000644\text{ pp}$).
- **`AB_sep (q12, q18)`** on `AB_2scar` (`n=31`): Known-$t_0$ $R_{AB} = 1.266\times$ ($\Delta G_{AB} = +0.001279\text{ pp}$).

Before testing mixed defect species (#1) or dynamic propagation (#2), we dissect the exact mechanism of this background residual.

## 2. Three Pre-Registered Suspects
- **G1 (Global Committed-Frame Coupling, `frames[0]`):** Removing the global committed-logical MAP frame (`frame=None`) collapses $R_{AB}$ toward `1.000×`, proving the ghost is mediated by `frames[0]`.
- **G2 (Higher-Weight Logical Bridges, $w \ge 7$):** Excess survives `frame=None` and is driven by $k=2$ fault pairs lying along longer logical chains passing through both scars.
- **G3 (Split-Site "1+1" Fault Pairs Confusing `thin`):** Excess survives `frame=None` and is driven by $k=2$ fault pairs placing 1 fault near scar A and 1 fault near scar B (each harmless to single-scar `thin`, but jointly confusing dual-erasure `thin` while `thick` solves both).

## 3. Exact Diagnostic Method
Using the untouched `(3,3)` decoder (`nd_infer.py`), `CorrectedPatchCode`, and `Indexed`/`Indexed2` 128-bit prefilters at `p = 0.001` over the exhaustive $k \le 2$ ensemble (`0` full-table mismatches):
1. Score both **`framed` (`frame = frames[0]`)** and **`unframed` (`frame = None`)** Known-$t_0$ `thin` and `thick` for `pair(qA, qB)`, `single(qA)`, and `single(qB)` on the exact same `cid` stream.
2. Compute exact per-config excess $\Delta g(\text{cid}) = g_{AB}(\text{cid}) - [g_A(\text{cid}) + g_B(\text{cid})]$ for both `framed` and `unframed`.
3. Categorize all nonzero-excess configs spatially (`split_A_B`, `both_near_A`, `both_near_B`, `remote_involved`) and decompose `thin` vs. `thick` credit shifts.
