# Sealed 3D promotion of the flat layer (2026-12-31)

Status: 3D PROMOTION STEP. INCOMPLETE. Active: the phase of C(r) on the radial coordinate, the closed-sphere surface as supplied geometry, and the Euclidean two-sphere lens volume. Not active: integer counts set by C(r), the merge acting on counts, core-reduction count constraints, and operational readings of P1, P2, P3 and P6. INCOMPLETE, never null.

Sealed before reading: PRESEAL.md, sha256 feafb5ac9d860c284acf73e78214f316422fa4d17668643481c4ff8de7905c46. Conservative reading: the 3D frame is the stretched-sphere family of the frame file; the flat two-circle contact is its slice; a quantity is closed only if canon or the floor forces it with no free choice. Hc denotes the half-turn constant.

## Results (exact)
- The closed sphere has Euler characteristic 2, and the Gauss-Bonnet integral is 4 Hc, giving 2. DERIVED given the supplied closed surface. This nonzero integer was absent from the flat layer, whose winding of C was zero. It is not a count from C(r) or from the floor: P6 trees give one and leaf-glued double trees give one (theory/sphere_geometry_check_2026-12-27.md:95,102,111; theory/sphere_collision_contact_2026-12-17.md:14,17); reaching two needs a supplied extra face-closure rule (theory/sphere_collision_contact_2026-12-17.md:62). The phase of C depends on r only and C never vanishes, so the winding of C on the sphere stays zero.
- Two-sphere lens volume: its derivative with respect to separation equals minus the area of the disk of intersection, exactly. Near external contact the volume scales as the square of the gap, with coefficient Hc rho/(1+rho). DERIVED Euclidean geometry, not an EGT count. Flat layer: derivative minus L, contact power three halves.
- Phase closure in radial units: the spherical rate closes m full turns at rho = 4m; the flat rate at 8m. The frame form with denominator Hc (frame :38) is a circumference closure, a different object. m is not selected (frame :38).

## Per-gap verdicts
| Gap | 3D verdict | Label | Evidence |
|---|---|---|---|
| G1 open form of A_EGT | open | EMPIRICAL INPUT | frame :21, :36, :37, :43 |
| G2 scale in radial units | partially closed, m free | DERIVED (closure) | rho = 4m spherical, 8m flat; frame :38 |
| G3 count rule | open | DERIVED | characteristic 2 belongs to the supplied surface; floor gives 1 |
| G4 phase rate | open, selected by record only | MEASURED (conflict) | theory/spherical_promotion_2026-12-08.md:12,20-21; code/two_rocks_silicon.py:10; journal lines 3366 and 3384 |
| G5 readings of P1, P2, P3, P6 | open | DERIVED (absence) | theory/sphere_geometry_check_2026-12-27.md:94,112; theory/sphere_collision_contact_2026-12-17.md:60-63 |
| G6 closure available | partially closed | DERIVED / MEASURED | closed sphere given supplied surface; ring-shrink wall frame :41; sphere only closed transfer frame :18 |

No integer count from C(r) is forced, so the merge has no counts; the transferred count and the system derivative stay undetermined.

## Missing piece
The link from C(r) to an integer count, the integer m in the radial closure, and behind both the supplied closure of the sphere that the floor does not give.

## Seal scores
G1 HIT, G2 HIT, G3 PARTIAL (predicted partial; open as a floor count), G4 HIT, G5 HIT, G6 HIT. PP1 HIT with qualification (nonzero integer on the supplied surface, not produced by the stack). PP2 HIT. PP3 HIT.

Old constants were reference points only.
