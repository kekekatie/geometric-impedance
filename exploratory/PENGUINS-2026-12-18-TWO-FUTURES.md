# 🐧 Two futures for the same present

18 December 2026 · [World 1B](PENGUINS-2026-12-18-WORLD-1B.md) · exploratory mathematical note for Katie and Neon

The same 271 decorated triangles occur in at least two infinite ideal Penrose tilings. Across the 49 exposed edges those tilings agree on 35 next neighbours and differ on 14. These are consistent rim fillings, not independent choices or a prediction of which tiles the scheduler places next. The sibling which locally grew for 24 batches before stopping on scan 25 fails the ideal tiling test at entry.

## What justifies going from finite to infinite?

Use de Bruijn's regular pentagrid theorem as the external input. See [Treibergs, Penrose Tiling, slides 64–68](https://www.math.utah.edu/~treiberg/PenroseSlides.pdf#page=64). The theorem supplies the plane tiling. The finite certificate below checks that it contains the requested patch. This is a use of existing theory, with a model-specific check of the decorations.

Let v_j have angle 72j degrees, j=0,...,4. Put gamma_j = A cos(144j°) + B sin(144j°)/sin(72°). The five shifts sum to zero. Use grid coordinates ceil(v_j dot x + gamma_j). Physical vertices are sums of the lifted coordinates times v_j, rotated 18 degrees, scaled and translated for the engine.

A rhombus is represented by its lower integer corner k and two unit steps i,j. Solve v_i dot x + gamma_i = k_i and the analogous j equation. For each other l require

    0 < k_l - v_l dot x - gamma_l < 1.

This pins the other three ceiling coordinates at the crossing. Hence this exact rhombus occurs in the dual tiling. Apply the test to every requested half-rhombus, using the full rhombus it implies. The layer sums of triangle vertices A,B,C (engine labels) must be (2,3,1) or (3,2,4). Split the rhombus along its low-to-high diagonal, with B on the middle layer and C on the outer one. We check physical reconstruction, consistency and these ordered roles. This strengthens our previous common vertex test. We have not proved the two tests interchangeable for arbitrary inputs.

Each inequality is affine in A,B over Q(sqrt(5)). A strict common solution leaves an open neighbourhood. Triple crossings lie on countably many lines, so some choice there is regular. In fact all the crossing residuals have a nonzero coefficient pair, since a direction cannot obey the same linear relation to two other directions in both Fourier planes (the combined four rows have only the all-ones relation). Taking a rational centre plus (sqrt(2),sqrt(3))/10000 avoids every triple line by linear independence of 1,sqrt(2),sqrt(3) over Q(sqrt(5)).

## Reproducible witnesses

The centres are (0.950, −0.016) and (0.990, −0.029). For each complete patch including its rim, verify all inequalities at all four corners of a box of half-width 1/5000 around its centre. Linearity certifies the entire box including the explicit regular point above. The smallest residuals are approximately 0.00203737 and 0.00060781. The 320 half-tiles specify 183 and 177 distinct whole rhombi respectively. The original patch alone specifies 136. The boxes are in grid-shift coordinates, not the old plotted window axes. A wider trial box of half-width 0.001 failed for the enlarged first patch, so we narrowed the box while retaining the two specified regular points.

The rejected sibling has a two-rhombus obstruction in the same lift. With zero-based axes, one face uses (1,3) at k=(4,−1,−2,−1,1), and the entering half requires (2,4) at k=(0,1,3,1,−3). Their centres are about 12.498 edge lengths apart. Take the first face's lower residual on axis 2 and the second's upper residual on axis 0. Adding the first to phi times the second cancels both unknowns and gives (3 sqrt(5) − 7)/2 < 0. Even two nonnegative residuals are impossible. This statement fixes the lift of the connected patch. It says nothing about arbitrary local growth duration or an influence travelling instantaneously.

## Why the engine can follow such an extension

The reference subdivision supplies candidate lists of complete incident faces. Translate each lifted centre to (l,0,0,0,0) with layer l fixed. Its possible shift domain is the projected cube slice of errors between 0 and 1 summing to l. This follows from the ceiling equations by projecting out the physical and constant components. The slice vertices are the zero-one vectors of sum l. The code verifies the projected hull by exact signs, then clips each indexed star domain by all its face inequalities. For layers 1,2,3,4 we checked 11,21,21,11 distinct arrangements. In each layer their closed polygons cover the hull by exact area with zero pairwise overlap area. A missing open set would have positive area. A regular pentagrid avoids equality on any face condition. Each arrangement covers the full turn, and the oriented triangle labels give precisely the engine's eight star types. Thus all incident corners in the regular extension are legal. The finite atlas check uses exact arithmetic on the extracted discrete data. The input geometry and initial lift use the engine's floating point coordinates and tolerances.

Choose a frontier edge and take its neighbour from one fixed extension. Repeating in breadth-first order exhausts the connected infinite tiling. Alternatively, at any stage preserve strict face feasibility. An ideal neighbour always exists and an individually forced candidate must coincide with it. A discretionary choice must preserve feasibility for this argument to continue. This proves ideal extendibility under suitable rules. It does not certify arbitrary guesses, literal unbounded floating point execution, or singular offsets. A line or point from closed inequalities alone needs separate analysis.

## Next check

Compare the old vertex region and the full face region on additional, unrelated patches. Look for a positive vertex region without a valid decorated extension. No claim of a physical law follows from this model.
