# Three counting paths compared (2026-12-31)

Status: INCOMPLETE. Active: the phase of C(r) along the supplied paths, both rates separately, the three supplied choices, and the merge conservation check. Not active: operational readings of P1, P2, P3 and P6, and the core reduction beyond identity and conservation. INCOMPLETE, never null.

Sealed before reading: PRESEAL.md, sha256 87e579f2c7ac0370ebd6b894d6aa1c9735435d033c071d767d7a137b299c0478. Conservative reading: a turn is a completed full phase of C along the path, radial distance from the counting body's centre; completed means the floor of the phase change over a full turn. The lens path uses the phase range over the lens surface (assumption). Supplied choices (Brian, t186u): radial unit in lattice steps, m = 1, one count per completed turn. Paths supplied (Brian, t187u). Hc denotes the half-turn constant.

## Results (exact integers)
Radii from the first two supplied choices: 4 steps spherical, 8 flat. The unequal ratio one half is an assumption.
- Sphere-sphere equal, spherical: axis path per centre 0 for depth 0 to 3, 1 for depth 4 to 8. Sum reading 0, then 1 from depth 2, 2 from depth 4. Ring path 0. Lens path equals the axis path per centre.
- Sphere-sphere equal, flat: axis path per centre 0 up to depth 7, 1 from depth 8 to 16. Sum reading 1 from depth 4, 2 from depth 8. Ring path 0. Lens path equals axis path.
- Sphere-sphere ratio one half: the larger centre jumps to 1 at depth 4 (spherical) or 8 (flat); the smaller centre stays 0; sum reading 1 from depth 2 or 4. Ring path 0.
- Nose-to-tip, T1 and T2, stretch 1, 2, 4 (free): axis path floor of rate times depth, independent of profile and stretch; first jump at depth 4 or 8; 2 at full depth. Ring path 0 from the nose centre; undetermined from the teardrop centre under an axial reading. Lens path on the teardrop not computed; undetermined.
- Merge check: counts moved equal counts received in every row.

The system derivative of every nonzero path is a step function, zero near contact, not proportional to minus the intersection-disk area, and shows no contact power 2, 3 or 4.

## Comparison
| Path | Contact | Spherical rate | Flat rate |
|---|---|---|---|
| axis | sphere-sphere equal | per centre 1 from depth 4; sum 2 from depth 4 | per centre 1 from depth 8; sum 2 from depth 8 |
| axis | sphere-sphere one half | larger centre 1 at depth 4 | larger centre 1 at depth 8 |
| axis | nose-to-tip | 1 from depth 4, 2 at depth 8 | 1 from depth 8, 2 at depth 16 |
| ring | sphere-sphere | 0 | 0 |
| ring | nose-to-tip | 0 from nose centre | 0 from nose centre |
| lens | sphere-sphere | equals axis | equals axis |
| lens | nose-to-tip | undetermined | undetermined |

## Verdict
The paths do not agree. The ring path gives zero; the axis and lens paths on sphere-sphere give a determined step transfer once the centre reading is chosen. No path reproduces a Euclidean signature.

Remaining free choices: centre reading, phase rate, unequal ratio, teardrop stretch and radius, axial versus radial distance on the teardrop, lens definition, postulate readings.

## Seal scores
Ring HIT for sphere-sphere. Axis HIT, with the note that per centre the full-depth value is 1 and the sum reading gives 2. Lens MISS: predicted a different first jump; it matches the axis path. Disagreement HIT. No Euclidean signature HIT.

Old constants were reference points only.
