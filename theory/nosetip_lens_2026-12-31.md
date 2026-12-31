# Nose-to-tip lens count (2026-12-31)

Status: INCOMPLETE. Active: the phase of C(r) on the lens surface, the three supplied choices, and merge conservation. Not active: contact readings of P1, P2, P3 and P6. INCOMPLETE, never null.

Sealed before computing: PRESEAL.md, sha256 b3689b4edff5bc13d35e93a8a32abecd00f4efd2cd133c8fd7a701789e7e32cc. Conservative reading: the lens count is the floor of the range of the chosen distance over the lens surface, divided by one full-turn distance; this range definition is an assumption. Assumptions kept: stretch 1, 2, 4; teardrop equatorial radius equal to nose radius, 4 spherical or 8 flat. Numerical surface sampling, DERIVED numerical. Hc denotes the half-turn constant.

| Rate | Profile | Stretch | Nose centre | Teardrop centre, axial | Teardrop centre, radial | Axis path |
|---|---|---|---|---|---|---|
| spherical | T1, T2 | 1 | 1 only at depth 4; 0 after | equals axis | 1 only at depth 4; 0 after | 1 from depth 4, 2 at depth 8 |
| spherical | T1, T2 | 2, 4 | 1 only at depth 4; 0 after | equals axis | equals axis | same |
| flat | T1, T2 | 1 | 1 only at depth 8; 0 after | equals axis | 1 only at depth 8; 0 after | 1 from depth 8, 2 at depth 16 |
| flat | T1, T2 | 2, 4 | 1 only at depth 8; 0 after | equals axis | equals axis | same |

Once the depth exceeds the nose radius, the nose centre lies inside the teardrop, and the range of distance from the nose centre over the lens surface shrinks below one turn, so the count drops to zero. T1 and T2 give the same tables.

Conservation: the merge conserves counts in every case. Euclidean comparison, observation only: every count is a step function, zero near contact; no contact power 2, 3 or 4 appears, and the derivative is not minus the disk area.

Agreement with the axis path: the teardrop-centre axial reading agrees in all cases; the nose-centre reading agrees only up to the nose radius; the radial reading agrees for stretch 2 and 4 and differs for stretch 1.

Seal scores: N1 MISS, N2 HIT, N3 HIT, N4 MISS (T1 and T2 do not differ), N5 HIT, N6 HIT.

Old constants were reference points only.
