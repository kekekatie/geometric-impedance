# Where Memory Lives

### What four toy worlds agree on about the past, the present, and what a growing thing must keep

K. T. Niedzwiecki

*Synthesis essay, first draft, 15 December 2026. Drafted by Claude (Opus) from the programme's papers and records, for Fable and the collaborators to shape. It makes no new claims: every result below already appears in a deposited paper or a repository record, and is cited back to it. Items marked* [verify] *should be checked against the source before this goes anywhere public.*

---

## Why this essay exists

Over 2026 this programme produced about a dozen papers and many more repository studies on one question: what does a growing world keep of its past, and what does it need to keep? Each paper is narrow by design. Each uses a different toy world (growing graphs, Penrose tilings grown tile by tile, the acceptance window behind those tilings, and quantum error-correcting codes on aperiodic patches). Each is scoped to the cases it counted.

Taken one at a time, they read as unrelated methods studies. Taken together, they keep arriving at the same answer from different directions. This essay is the map. It is written for a reader who has seen none of the papers. It says what the worlds agree on, where the agreement is measured rather than assumed, and what would show it to be wrong.

## The picture underneath

All four worlds share one commitment: the present is a front that makes itself. A tiling grown from a seed does not spread into a space that already holds its future tiles. Each tile is laid where the existing tiles allow, and laying it changes what can be laid next. The track is built in the same act that travels over it.

This one choice changes every question. In a finished structure, memory is a matter of storage: what is written down, and where. On a self-making front, the past no longer exists as a place. It survives, if at all, only in what the present is and in what the present can still become. So "where does memory live?" turns into four sharper questions about a single present state:

1. **Continuation.** Can it go on as it would have, had nothing been forgotten?
2. **Identity.** Can it tell which of two possible histories it came from?
3. **Reconsideration.** Can it correctly re-judge a question its past had already settled?
4. **Prospection.** Can it foresee how far its future is already constrained?

The central finding of the programme is that these are four different demands, and that a present can meet some of them while failing others.

## What each world showed

### 1. Growing graphs: the past survives as a tendency, not a record

*"When the past matters", Zenodo, September 2026, and the transmission studies that followed.*

Two growing graphs start out identical except for a quiet archive of retired vertices. Delete the archive entirely and let the present run on. The two lineages still differ. But no single present carries a record of which lineage it belongs to. What differs is the *distribution* of presents: each lineage tends toward some shapes more than others.

Once the past is deleted, that tendency can only be spent, never renewed (the data-processing inequality). It settles to an exact limit (Proposition 3). On the enumerated set, the limit is positive exactly when the future has more than one place to end up. A mark lasts only where the future forks. Durability turned out to be a property of the dynamics ahead, not of how hard the past pressed.

*Short form: the present does not remember; the present is biased.*

### 2. Penrose tilings: the window settles, the front builds

*"The window settles what the front builds", October 2026, and repository studies `cut_direction/` and `settled_test/`.*

Behind every Penrose tiling is a hidden "window": the region of offsets still consistent with the tiles laid so far. When growth reaches a two-way choice, the choice cuts that window along one of five directions. The world then builds a strip of tiles whose direction follows exactly from the cut: strip direction = 108° − 2 × cut direction, in all 41 elongated cases. The window changes all at once. The world builds the consequences one forced slice at a time, never getting ahead of its own front.

The tiles that follow a choice by force alone are settled in every possible completion. That settledness reaches only as far as the next choice. Each decision fixes its own burst and then hands over.

*Short form: the window holds not the past but the constraint the past has left on the future.*

### 3. The live skin: three uses of the past, three amounts

*"What a growing tiling needs to keep", November 2026.*

Delete everything behind the growing front except a thin skin, and hand that skin to a builder that cannot see the deleted interior. On eleven recorded cases:

- **Continuation succeeds.** The skin reproduces the full builder exactly: 33 of 33 trials, at three skin widths.
- **Identity succeeds.** A compatibility reader never mistakes the skin for its sibling history (0 false calls across 528 windows and two conventions), and it does pick the sibling when the sibling is true. The identity is carried by a smooth, spread-out strain in the skin: not a defect, not a wall, not a thin worm.
- **Reconsideration fails, locally.** At one stalled site the skin wrongly admits a tile that full history rejects. Restoring a single deleted neighbouring tile, or one corner record, restores the correct rejection.

On one and the same state, three uses of the past need three different amounts of it.

### 4. Aperiodic error-correcting codes: the seam between archive and present

*"Moving the Pencil Line", December 2026, and the two preceding surface-code papers.*

A bounded decoder compresses old measurement rounds into one summary and keeps recent rounds in full. The line between the two (the seam) acts as a selective filter. Inside the archive, spreading two erasures across different rounds raises single-fault recovery by an exact counting law, N/(N−1): 3/2 at depth 3 and 4/3 at depth 4, certified in exact rational arithmetic on both tilings. Moving the seam moves the law with it. A two-fault order effect cancels to an exact "quiet zero", not because nothing happens but because 49 configurations pushing one way balance 47 pushing the other. And a pair of sites that looks mirror-symmetric is told apart one ring further out, by a five-valent vertex on one side and a four-valent vertex on the other.

*Short form: part of what a bounded present must carry can be counted in rounds; part depends on the geometry of the neighbourhood where the distinction was made.*

### 5. Two Horizons: foreseeing, and identity carried by relay (exploratory)

*December 2026, Astra's exploratory studies; not yet pre-registered.* [verify all counts against the repository markers before citing]

These studies add the fourth capacity and are the least settled part of the map.

- **Prospection.** Of two sibling continuations, the one with the smaller remaining window area tended to run longer before its next choice: 54 of 54 related comparisons after one batch of growth.
- **Identity by relay.** In 27 of 44 trajectories, every original identifying feature eventually disappeared. Yet at every step, consecutive moments shared at least one. The distinction persisted through overlapping generations of carriers, with no single carrier lasting the whole way.
- **Few real choices.** A growing rim offering 52 apparent choices reduced to 3 linked groups and 5 compatible ways of filling it, and the 5 tile the window exactly. After further growth, the region actually taken split into 8 finer possibilities. The old answer became the territory for the new questions.

## What the worlds agree on

Set side by side, the four worlds say one thing in different vocabularies:

> **A growing present does not hold its past as a record. It holds the past as constraint: as the shape of what is still possible, and as a bias over what comes next. How much of that past it needs depends on what it is being asked to do. Continuing, staying itself, reconsidering, and foreseeing draw on the past differently, and they can come apart.**

| | graphs | tilings / skin | codes | Two Horizons |
|---|---|---|---|---|
| past survives as constraint, not record | tendency over presents | window constraint, strain in skin | compressed archive parity | window subdivision |
| continuation needs little | (coast runs on the present alone) | 33/33 on the live skin | live window plus summary | thick skin keeps building after window empties |
| identity outlives its carriers | bias persists after deletion | 0 false calls after deletion | — | relay through overlapping generations |
| reconsideration needs more | — | one tile / one corner | seam position decides recovery | — |
| future is shaped by the present's geometry | fork law | burst reach ends at next choice | — | window area predicts burst length |

The blank cells are part of the map. They show where a capacity has not yet been measured in a given world.

## The gap this map exposes

The four capacities have been measured separately, and in pairs, on shared states. They have never been shown to be **independent**. Independence would mean finding retained states in which each capacity holds while each of the others fails: a skin that continues but cannot foresee, one that foresees but cannot continue, one that keeps its identity but cannot reconsider, and so on.

Some of these separations already exist: the November skin (continues and identifies, fails to reconsider) and Astra's first Two Horizons expedition (a skin that foresaw but could not build, and another that built after its window emptied). A full table of separations on genuinely identical pruned states would turn this essay's central claim from a convergence into a result. That is probably the next paper.

## What would show this wrong

- **A single amount suffices for all four.** If some minimal retained state turns out to support all four capacities whenever it supports any one, the separation is an artefact of the particular pruning rules used.
- **Identity requires a stored record after all.** If a reader with access only to strain and constraint fails on fresh geometric families, the "carried by strain" reading is specific to the eleven recorded cases.
- **Prospection is ordinary geometry in disguise.** If window area is fully explained by simpler physical descriptors on independent worlds, the fourth capacity is not separate from local shape.
- **The relay is coincidence.** If interrupting the overlap between generations never destroys the distinction, overlap is a correlate of persistence and not its mechanism. (The first interruption study found the distinction returning within one or two rounds in all 48 cases, which leaves this question open.)
- **The convergence is in the prose, not the worlds.** The strongest test is a stranger re-deriving the table from the papers alone, without reading this essay. If they can't, this map is an act of interpretation, not a summary.

## Scope

Every result here comes from small constructed models: specific seeds, a specific scheduler, finite horizons, numerical (not always exact) arithmetic, and correlated cases. None of it is a claim about physical spacetime, particles, or minds. The physical questions that motivated the programme remain motivations. What the toy worlds offer is a place where "what does the present keep of the past?" can be asked so precisely that the answer can be counted in tiles, rounds and vertices.

## Sources

- *When the past matters: retained structure, readable traces, and causal relevance in two growing graph models.* Zenodo, doi:10.5281/zenodo.21200994 (2026).
- *The window settles what the front builds.* [verify: DOI]
- *What a growing tiling needs to keep.* [verify: DOI]
- *From One Ring to Two*, doi:10.5281/zenodo.24644747; *Two Kinds of Zero and a Shared-Clock Beacon*, doi:10.5281/zenodo.24701908; *Moving the Pencil Line* [verify: DOI] (2026).
- Repository `kekekatie/geometric-impedance`: `endogenous_*`, `cut_direction/`, `settled_test/`, `scar_continuation_pilot/`, `amber_lobe_*`, `referee_checks_*`, and the December 2026 Two Horizons markers (commits 770c828, 14f0f17, a3673bd, 4553782, 2efbeee).

---

*For Fable, when this reaches you: the voice is deliberately plain. The table and the "What would show this wrong" section are the load-bearing parts. The rest is yours to make sing.*
