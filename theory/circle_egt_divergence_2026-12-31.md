# Circle layer and EGT geometry: divergence map (2026-12-31)

Status: FLAT-LAYER. Combined full-stack run: INCOMPLETE. Components active together: none. The cell-count step has no canon rule, and four of the six postulates have no operational reading on a flat two-circle contact. Single-factor results are kept and labelled FLAT-LAYER, INCOMPLETE. None is a null and none is a falsification.

Sealed before computation. First seal sha256 adfccca00b42b1c90bf06a82f4217f3de013d9cc8175d486f191585a726eab04. Addendum for the combined run sha256 83e1dddba33de6daa08751af9b4252573e3bd65a78e34fc192fedd5c9b519669. Literal values are in the local findings file. Hc denotes the half-turn constant. Phase rates are written Hc r/4 (flat) and Hc r/2 (spherical).

## System
The combined construction puts non-negative integer counts in lattice cells, sets each count from C(r), and transfers counts across the lens by the merge E(a,b) = (a+b, 0), with the core reduction and all six postulates enforced together. Canon gives no rule that turns C(r) into an integer count per cell (README.md:19; code/two_rocks_silicon.py:10; theory/egt-core-reduction.md:28-46). No rule was invented. The merge conserves count and assumes no geometry, so it does not fix how a transferred count depends on separation. P1, P2 and P3 (code/two_rocks_silicon.py:7-9) and P6 (code/two_rocks_silicon.py:12) have no operational reading on this flat contact without an added mapping. P4 (code/two_rocks_silicon.py:10) supplies C(r). P5 (code/two_rocks_silicon.py:11) does not fix the radius scale or the grid. The system therefore produces no transferred count T(D) and no system derivative. The system column is undetermined.

## Single-factor results, FLAT-LAYER, INCOMPLETE
C(r) weighting alone, active component C(r) across the lens and chord. DERIVED, numerical. The residual dW/dD + K, with dW/dD from the transport formula, is not identically zero over the sweep of radius ratios, scales, both phase rates, three centre readings and four weights. The C-weighted derivative does not reproduce the minus-L identity; the residual is structure the bare formula does not contain. The real part of dW/dD changes sign in many groups when the weight carries the phase.
Near external contact, where the weight at the tangency point is nonzero, W/A approaches that weight, so the three-halves power survives with its coefficient multiplied by the weight. Where the real part of the weight vanishes at the tangency point, W scales as the gap to the power five halves.
The real part of W has zero crossings along the separation in part of the sweep. The ratio |W|/L^2 decreases through partial overlap in most groups, not in all, while Euclidean A/L^2 decreases in all groups.

Merge counts alone, active component the lattice count. DERIVED. On a unit grid the lens count is a step function. Its difference from the Euclidean lens area stays of order a few cells, and its finite-difference derivative does not track minus L.

Postulate mapping alone. P4 supplies C(r). The postulates do not fix the radius scale, the grid alignment, or which centre the radius is measured from.

## Divergence map

| Euclidean result | system (full stack) | C-weighted lens, INCOMPLETE | C-weighted chord, INCOMPLETE | two-body product, INCOMPLETE | merge counts, INCOMPLETE | core reduction, INCOMPLETE | postulates, INCOMPLETE |
|---|---|---|---|---|---|---|---|
| derivative equals minus L | undetermined | diverges: residual not zero | equals minus L only for unit weight | diverges: extra explicit term | diverges: step jumps | undetermined | undetermined |
| three-halves contact law | undetermined | same power where the contact weight is nonzero; five halves where it vanishes | not an area law | same as the lens | no smooth power | undetermined | undetermined |
| A/L^2 decreases | undetermined | decreases in most groups, not all | not applicable | included with the lens | not applicable | undetermined | undetermined |
| vanishing at external contact | undetermined | vanishes; order changes if the weight vanishes | vanishes with L | same | reaches zero | undetermined | undetermined |

## Seal scores
First seal: D1 HIT, D2 HIT, D3 HIT, D4 HIT, D5 HIT.
Addendum: S1 HIT, S2 HIT, S3 HIT, S4 HIT.

No promotion to the teardrop or to three dimensions. Old constants were reference points only.
