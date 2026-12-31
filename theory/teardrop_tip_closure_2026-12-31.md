# Teardrop tip closure (2026-12-31)

Status: 3D teardrop branch. INCOMPLETE. Active: supplied teardrop geometry, curvature integrals, Euclidean nose-to-tip overlap. Not active: integer counts from C(r), the merge on counts, core-reduction count constraints, operational readings of P1, P2, P3 and P6. INCOMPLETE, never null.

Sealed before reading: PRESEAL.md, sha256 5e0791db9a2a36ca8b2c247d14f467b46b1506c27ea64fd85a6350c635aa4e87. Conservative reading: the teardrop is a body of revolution from the frame profile family; profiles from the rework run (stretched_sphere_rework_2026-12-30/findings.md:20-24), assumed there; nose radius and stretch free unless forced. Hc denotes the half-turn constant. Frame :18 defines the tip as closure at a point.

## Results (exact)
- Curvature split, total 4 Hc and characteristic 2 in every case. Spheroid: smooth part 4 Hc, tip term 0. T1 cone tip: smooth part 2 Hc + 2 Hc sin(beta), tip term 2 Hc (1 - sin(beta)), with b the axial half-length and sin(beta) = a/sqrt(a^2 + b^2). T2 cusp tip: smooth part 2 Hc, tip term 2 Hc. DERIVED given supplied surfaces. No new integer.
- Tip-integer candidates: a cone deficit equal to a rational part of a full turn needs a chosen stretch and ratio; phase closure from nose to tip relates the stretch to m and fixes neither; matching the phase of C at the tip needs a phase origin and the radial unit. None forced; m stays free.
- Winding of C on the teardrop surface: 0, also when axial distance replaces radial distance (assumption).
- Nose-to-tip contact, leading order: spheroid tip k = 2 with the sphere-sphere coefficient using tip curvature radius a^2/b; T1 cone tip k = 3, V ~ Hc a^2 h^3/(3 b^2), dV/dD ~ -Hc a^2 h^2/b^2; T2 cusp tip k = 4, V ~ Hc a^2 h^4/(8 b^3), dV/dD ~ -Hc a^2 h^3/(2 b^3). Prior records agree (recompute findings :37-39; two-body overlap findings :14). DERIVED Euclidean geometry, not an EGT count.

## Three missing pieces
m: open. C(r)-to-count link: open. Supplied sphere closure X3: open; the teardrop is topologically a sphere and inherits characteristic 2 only as a supplied surface.

## Seal scores
TP1 HIT. TP2 HIT. TP3 HIT. TP4 HIT. TP5 PARTIAL: cone tip power 3 and spheroid power 2 as predicted; cusp tip predicted between, found 4. TD1 HIT: nonzero tip term on T1 and T2, absent on the sphere, selects no integer.

Still free: nose radius, stretch, m, profile choice, radial-unit identification, count link. Old constants were reference points only.
