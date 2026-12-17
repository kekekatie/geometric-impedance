# Independent Adversarial Audit of Astra's Rim Sufficiency Proof (`PENGUINS-2026-12-18-RIM.md`)

**Auditor:** Antigravity Neon  
**Branch:** `experiment/penguin-out-of-sample-2026-12-16`  
**Script:** `exploratory/penguin_out_of_sample_2026-12-16/audit_rim_proof.py`  
**Machine-readable results:** `results/rim_proof_audit.json`  
**Overall Verdict:** **PASS — Proof Holds Under Independent Exact $\mathbb{Q}(\sqrt{5})$ Re-Derivation**, with three explicit scope guardrails flagged for the upcoming *"Weave recovers Address"* experiment.

---

## 1. Method of Independent Verification

Because `rim.study.zip` is held locally outside GitHub, we rebuilt the entire de Bruijn regular pentagrid engine, exact $\mathbb{Q}(\sqrt{5})$ field arithmetic (`a + b*sqrt(5)` over `fractions.Fraction`, zero floating-point polygon clipping or sign tests), complete regular star atlas, and 60-case propagation check **completely from scratch** from the mathematical specification in `TWO-FUTURES.md` and `RIM.md`.

---

## 2. Check-by-Check Audit Results

### A. The 20 Face Representatives & 60 Facet Cases — **VERIFIED**
- All `10` axis pairs $0 \le i < j \le 4$ across both valid lower-corner layers $l \in \{1, 2\}$ (`20` representatives) yield **strictly 3-sided** open polygons in `(A, B)` space (`20 × 3 = 60` `(face, facet)` cases, zero 4-sided exceptions).
- All `60` normalized facet inequalities belong to exactly **`10` unique oriented normals** (`6` cases per normal), confirming Astra's 10-bound scalar summary.

### B. Complete Regular Star Atlas (Layers 1–4) — **VERIFIED**
- Independent cell-partition of the `(A, B)` parameter plane around $k_0 = (l, 0, 0, 0, 0)$ yields exact star counts:
  - Layer 1: **`11`** stars, exact total area $= \frac{1}{4} + \frac{1}{20}\sqrt{5} \approx 0.3618033989$
  - Layer 2: **`21`** stars, exact total area $= \frac{1}{2} + \frac{1}{5}\sqrt{5} \approx 0.9472135955$
  - Layer 3: **`21`** stars, exact total area $= \frac{1}{2} + \frac{1}{5}\sqrt{5} \approx 0.9472135955$
  - Layer 4: **`11`** stars, exact total area $= \frac{1}{4} + \frac{1}{20}\sqrt{5} \approx 0.3618033989$
  - Total = **`64`** regular stars, with **exact area cover** and **zero pairwise interior overlap**.

### C. Step 2 Propagation Check Across All 60 Cases — **VERIFIED (60/60 PASS)**
- Testing all `10` exact pentagrid/anti-pentagrid physical directions (`±v_m`, $m=0\dots 4$, exact dot product in $\mathbb{Q}(\sqrt{5})$ using $\sin^2(72^\circ) = (5+\sqrt{5})/8$):
  - **Every single one of the `10` oriented normals has `4` valid common physical directions** for which *all 6 cases* of that normal possess a corner $v$ of $F$ such that **every** complete star $S$ at $v$ containing $F$ and touching facet $r$ along a positive-length segment contains an edge-neighbour $G \in S$ with the **identical normalized facet inequality $r$** and **strictly greater centre score**.
  - **Single global direction failure confirmed:** No single physical direction works for all 60 cases simultaneously (best single axis direction passes `48/60`, failing `12` cases), confirming why normal-dependent directions are necessary.

### D. Step 3 & Step 4 Logical Audit (Propagation & Half-Rhombus Cover) — **SOUND**
- **Step 3 (Star availability on the facet):** Sound. Because the full open polygon is nonempty and convex, a sequence of regular shifts inside it approaches any interior point of facet $r$; since finitely many closed star domains at the chosen corner $v$ cover the regular shift domain, at least one star $S$ meets facet $r$ along a positive-length segment and therefore contains $F$ with $r$ as a facet.
- **Step 4 (Half-rhombus & covered-edge uniqueness):** Sound. A lone half-rhombus exposes its diagonal and is already on the exposed rim. If $F$ is not at an exposed edge, both halves are present and all four exterior edges are covered by patch triangles. Because every shift approaching $r$ from inside the full open polygon defines a regular completion $\mathcal{T}$ containing the entire patch $P$, the patch triangle across a covered exterior edge of $F$ must belong to $\mathcal{T}$ and hence must be a half of the unique neighbour rhombus $G \in \mathcal{T}$, which implies all 6 face inequalities of $G$. Strict increase of the linear centre score forbids cycles, forcing a rim supplier.
- **Empirical stress test:** On a synthetic `250`-face regular patch (`95` rim faces), `Rim == Full` exactly; across `15` single-face holed patches and a `36`-face annular patch with a large interior hole (`29` exposed faces, `20` outer-rim faces), `AllExposedEdges == Full` in every case.

---

## 3. Three Guardrails for the Next Experiment (*"Weave Recovers Address"*)

The proof itself did **not** break. However, three frame/topology assumptions must be respected cleanly when testing whether an **unlabelled connected rim** can recover the 5D address without looking inside:

1. **Global translation ($\sum \Delta k_m = 0$) is free; layer normalization ($\sum k_m \in \{1,2,3,4\}$) is NOT — and is locally recoverable:**
   - Any zero-sum integer shift $k \mapsto k + \Delta k$ ($\sum \Delta k_m = 0$) rigidly translates $(A, B)$ and leaves window shape, area, and all compatibility/extension decisions 100% invariant.
   - Shifting $\sum k_m \pmod 5$ changes decorated star types, so the unlabelled rim must fix exact vertex layers. Because every decorated half-rhombus carries ordered vertex layers `(2, 3, 1)` or `(3, 2, 4)`, a single seed half-rhombus on the rim already pins the layer normalization (up to global 5-fold rotation/reflection of the axis labels `0..4`, which is a symmetry of the pentagrid).
2. **"Exposed edges" means ALL exposed edges (outer rim + any internal hole rims):**
   - For a patch with an internal hole, the outer rim and the hole's inner rim are **disconnected** in the boundary graph. Walking edge-to-edge around an unlabelled outer rim alone cannot recover the relative 5D offset of a disconnected inner hole rim without crossing the interior. Restricting the unlabelled-rim test to **simply connected patches** (topological disks with a single connected boundary cycle, no holes) cleanly avoids this trap.
3. **Consistency precondition (not an inconsistency detector by itself):**
   - The Rim Sufficiency Theorem requires a **strictly feasible full face window** (a subset of a regular completion). On an *already inconsistent* patch (like a window-empty Ghost Ninth branch), an interior contradiction is not guaranteed to survive on the rim alone — though as Astra's `World 1B` distance scan showed, `20` contradicting rim/outer faces can still catch it once the rim grows past the obstruction radius.

**Bottom line:** Astra's 60-case Rim Sufficiency Proof is **independently certified** in exact $\mathbb{Q}(\sqrt{5})$ arithmetic. Green light to proceed to the unlabelled-rim *"Weave recovers Address"* experiment on simply connected rims!
