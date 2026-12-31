# Three supplied closure choices (2026-12-31)

Status: INCOMPLETE for every case. Active: the phase of C(r), both rates reported separately, and the supplied choices as stated. The merge and core reduction supply identity and count conservation only (theory/egt-core-reduction.md:34-46). Not active: operational readings of P1, P2, P3 and P6 (code/two_rocks_silicon.py:7-9,12), and a counting path on the two-body contact. INCOMPLETE, never null.

Sealed before reading: PRESEAL.md, sha256 280d3b79c810433cf9697ccff2972826484ce09a3e16d72a2ed9e4467f5943f2. Conservative reading: each supplied choice is applied exactly as stated and nothing beyond it; silence is recorded as a remaining free choice. Supplied choices (Brian, t186u): S-A, r in lattice steps; S-B, m = 1; S-C, one merge count per completed phase turn. Hc denotes the half-turn constant. Fit criteria F1 to F5 as sealed; matching an old constant is not a criterion.

## Exact results
- One full turn: spherical rate at radial value 4 (theory/spherical_promotion_2026-12-08.md:22), flat rate at 8 (code/two_rocks_silicon.py:10). Journal lines 3366 and 3384 record the spherical rate as current.
- S-A with S-B: sphere radius 4 lattice steps (spherical) or 8 (flat).
- S-B with S-C: one turn from centre to surface, one count per sphere body, both rates.
- S-C without S-B: count per body is the floor of the radius over 4 (spherical) or over 8 (flat), radius free.
- Teardrop, reading the radial coordinate along the axis (assumption): one axial turn needs axial half-length 2 (spherical) or 4 (flat). With the equatorial radius at 4 steps (spherical), that needs stretch one half, below the stretched range. So carrying sphere closure onto the teardrop axis conflicts with a stretched teardrop under that reading.
- Two-body contact: completed turns depend on the counting path, which no supplied choice fixes. Overlap counts and the system transfer stay undetermined for sphere-sphere and nose-to-tip.

## Fit table
| Case | F1 | F2 | F3 | F4 | F5 | Remaining free choices |
|---|---|---|---|---|---|---|
| S-A | gap named | no | holds, no counts | no | yes | m, count rule, path, phase rate, alignment |
| S-B | gap named | no | holds, no counts | no | teardrop axial reading conflicts | r-unit, count rule, path, phase rate |
| S-C | gap named | no | holds if counts are turns | no | path-dependent | r-unit, m, path, phase rate |
| S-A + S-B | gap named | no | holds, no counts | no | as S-B | count rule, path, phase rate |
| S-A + S-C | gap named | no | holds if counts are turns | no | path-dependent | m, path, phase rate |
| S-B + S-C | gap named | no | holds, one count per sphere body | no | teardrop as above | r-unit, path, phase rate |
| all three | gap named | no | holds, one count per sphere body | no | teardrop as above | path, phase rate, profile and stretch, alignment, postulate readings |

## Verdict
None of the seven cases fits: F2 and F4 fail in all. The three choices are mutually consistent on the sphere and not over-determined. Under the axial reading the combination does not extend consistently to a stretched teardrop.

## System output
All three together: one count per sphere body; sphere radius 4 or 8 lattice steps by phase rate. System transfer and its derivative against the Euclidean laws: undetermined.

## Seal scores
Single choices, pairs and triple: HIT. Not predicted: the teardrop axial-reading conflict.

Old constants were reference points only.
