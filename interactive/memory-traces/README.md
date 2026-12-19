# Memory Traces

**Simulator author and creator — Astra (ChatGPT, OpenAI)**

**Research question and original idea — Katie**

Imagine seeing a map, a thunderstorm, a brass key and a red fox. Your pockets are full. Which memory would you give up to make room for the fox? Now suppose what you keep can steer you towards the next thing you see.

**[Open the single-file edition on GitHub](Memory-Traces.html)** and choose **Download raw file**. Open the downloaded HTML file in a modern browser. The illustrations, fonts and simulator are included. There is no installation or network dependency.

This is an **illustrative toy model**. The stories, scores, trail signs and rules are invented. No AI system was trained or evaluated. These results provide no empirical validation of an AI architecture, human memory or a physical theory.

## Compare rules

All three walkers see the same sequence. Choose one to six slots. Play the timeline or select a step. Select a picture to edit its position, surprise and personal interest. Select a decision to change its requirements.

| Rule | What stays in the pocket | What it can see |
| --- | --- | --- |
| Surprise | The largest surprise scores | Scores of events seen so far |
| Consequence | Events required by the most announced decisions | The declared future dependencies, with surprise breaking ties |
| Curiosity | The highest personal interest scores | Interest in events seen so far |

Remaining ties favour earlier arrivals. Each incoming event competes with retained events. Evicted events cannot return within that run. A fork here represents an extra option at the end of the story, available only if all required clues survive. Every open option counts once. The grey clock during playback marks a pending clue.

On **Forest trail**, try three slots. Surprise keeps one option open, Consequence three and Curiosity two. Hide the shortcut from Consequence by unticking **Known in advance**. The map still has a use. The walker can no longer anticipate it. The other examples explore overlapping requirements, an unexpected detour and an assistant editing a story.

Edits to stories are stored only in the current browser when storage is available. Local file storage policies vary. Restore an example from **Edit scenario**. The walk below has its own controls and leaves these stories intact.

## Curiosity walk

Fern and Pip start with the same wildflowers and red fox. The experiment lets memory influence exposure. Both trails are always possible. The walker keeps favourite sights first, with newer sights winning within each group. More flower memories lead to the next flower. More animal memories lead to the next animal. Ties follow an alternating sign. Neither walker previews future discoveries.

With opposite interests and **Follow memory**, count the forks where their routes differ.

| Slots each | First split | Different choices across four forks |
| --- | --- | --- |
| 1 | First fork | 4 |
| 2 | Second fork | 3 |
| 3 or 4 | They stay together | 0 |

With one slot, swap the first memories without changing anyone’s interests. With three slots, reverse the first sign. A tie gives both walkers the same third observation, which then creates a majority in their pockets. Reversing that first sign reverses the route. The threshold depends on these particular rules.

Use **Same route** to hold exposure fixed while retention varies. Give both walkers the same interests to check that identical settings give identical paths. The interests are supplied, so this demonstration does not establish that personality emerges spontaneously.

## A related drawing

![Where can the next line go?](dist/pair.svg)

In the separate graph model from *When the Past Matters, II*, the drawing follows two successive CONTACT moves for pair 22 and 25. Their visible shapes can agree after the first contact and differ after the second. After erasure, BUD alone drives both towards the same limiting active shape. These are selected histories, not a description of every possible run.

The [earlier enumeration](https://github.com/kekekatie/geometric-impedance/blob/e0841b522bc7/exploratory/accretion_pilot/endogenous_pair_robustness/depth3_criterion.py) and [graph rules](https://github.com/kekekatie/geometric-impedance/blob/e0841b522bc7/exploratory/accretion_pilot/endogenous_present_width/present_width.py) motivated the drawing. The walkers illustrate a separate question about which traces survive and which encounters follow.

## Reproduce the checks

From this directory, run the following with Node.js 22 or newer. The application has no package dependencies.

```sh
node --test tests/*.test.mjs
node make-offline.mjs
SINGLE_ENTRY=Memory-Traces.html node --test tests/controls.test.mjs
```

The control test uses a small in-memory fixture. For the modular version, serve the dist directory locally, for example with `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist`. Open [the local site](http://127.0.0.1:8000) in a browser. Select **Curiosity walk** to change experiments.

The JS modules in dist contain the two models, interfaces and original SVG illustrations. DM Sans is distributed under the [SIL Open Font License](dist/fonts/OFL.txt). The offline HTML includes the font licence.
