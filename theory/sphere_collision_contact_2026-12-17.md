# Sphere-collision contact count, cold run at three depths (t137u), 2026-12-17

Labels: DERIVED, SUPPLIED (BASE POSTULATE), SUPPLIED (INTERNAL EXTRA), EJECTED, OPEN HINGE. Zero ASSERTED.
No target framework. Nothing here is graded against any external theory.
Name used in prose: A_contact = the integer under test (the four-hundred-two count). The script tests the exact integer.

## 0. Seal and run
- PRESEAL.md sealed 2026-12-17 07:11:58 EST, before any repo file was read or any check run. SHA-256 d5ae95fb17a55993a73f67bf30c75b3292aab500b566eb7a4c9cd0453f17d6cf.
- Script: /workspace/egt_audit/sphere_collision_2026-12-17/sphere_collision_check.py (sympy + Fraction, zero floats). Output run.txt.
- Result: 67,973 exact checks, 0 failures, runs in under 60 s.
- Base layer: Two Rocks primitives (two hands, non-negative integer counts, emptying merge) and P1 to P6 of code/two_rocks_silicon.py (fixed in 898cec2). SUPPLIED (BASE POSTULATE).

## 1. Link A: does the floor close a sphere?
- A1 DERIVED. Every full binary tree shape with N = 1..9 internal nodes (6,917 shapes, 1+2N nodes each, P6): V - E = 1, acyclic, N+1 leaves, no 2-cells. Euler characteristic 2 never occurs.
- A2 DERIVED. P1+P2+P3 with real amplitudes: a0^2 + a1^2 = 1 is a circle S^1 (rational parametrisation exact, P2 rotations keep it, 1,959 rational points checked). One free angle only.
- A3 DERIVED, conditional on handout X1. If the P4 phase factor multiplies one amplitude (relative phase), the Bloch map gives u^2+v^2+w^2 = 1 exactly: a 2-sphere of states (180 rational points checked). If it multiplies both amplitudes it is a global phase and drops out exactly; real amplitudes give v = 0 (one great circle). This is a sphere of states, not a spatial bubble (handout X2).
- A4 DERIVED. Two P6 trees glued along their N+1 leaves (N = 1..40): V = 3N+1, E = 4N, cycle rank N. Filling every independent cycle gives Euler characteristic 1; reaching 2 needs one extra supplied face (handout X3).
- A5 DERIVED. Identifying the P2 angle after one full turn closes a circle (half-angle form needs two turns, with a sign flip after one). Never a 2-sphere.
- Link A verdict: "closed sphere from P6 alone" EJECTED (J1). A state-space 2-sphere exists only with X1; a spatial closed boundary needs X2 or X3.

## 2. Link B: contact counts from colliding spheres
- B1 DERIVED (given spheres in an ambient space, handout X4). Integer radii up to 12 and centre gaps up to 25: 276 tangent configurations, each with exactly 1 contact point; 1,156 transverse configurations, each meeting in a circle (Euler characteristic 0).
- B2 DERIVED configurations: 2 neighbours on a line, 6 in the plane (Eisenstein norm, exact), 12 in 3D (FCC first shell, all pairwise gaps at least the radius gap). Maximality of 6 and 12 is a cited theorem, not re-proved (X5). Picking 12 needs dimension 3 (X4).
- B3 DERIVED (arithmetic). 32 shell, polyhedral, tree and contact families, indices 1..1000 (powers to 20, FCC shells to 80). A_contact is hit exactly six times, never at a selected index:

| Family | Index giving A_contact | Index selected by floor? |
|---|---|---|
| octahedral geodesic vertices 4k^2+2 | k = 10 | no |
| hexagonal ring 6k | k = 67 | no |
| tree edges 2N | N = 201 | no |
| leaf-glued edge family 2N-2 | N = 202 | no |
| leaf-glued 6N-12 | N = 69 | no |
| planar contact graph 3K-6 | K = 136 | no |

  No hit in: icosahedral 10k^2+2, 20k^2, 30k^2; tetrahedral 2k^2+2, 4k^2, 6k^2; octahedral faces 8k^2 and edges 12k^2; cube 6k^2+2, 24k^2+2; cuboctahedral shell and cumulative magic counts; centered hexagonal and square; 1+2N, 2N+1, 4N, 3N+1; 2^k, 2^k - 1, 2^(k+1) - 1, 2^(k+1) - 2; 12k, 12^k; FCC shell counts.
- B3b DERIVED. Goldberg-Coxeter form m T + 2 with T = h^2+hk+k^2: icosahedral needs T = 40 (no (h,k)), tetrahedral T = 200 (no (h,k)), octahedral T = 100 has only (10,0). So the octahedral k = 10 hit is the only polyhedral route.
- B4 DERIVED. Selected index set I1 = {2, 3, 4, 6, 8, 12}: zero hits over all families. One-operation set I2 (sums, products, differences, whole quotients over I1 and 5/2), 26 indices: one hit, octahedral at k = 10. Seven one-operation routes give 10 (2+8, 4+6, 6+4, 8+2, 12-2, 4·5/2, 5/2·4); nothing picks one of them. Look-elsewhere: families over I2 reach 29 of the 201 integers from 300 to 500, so one hit carries no selection.
- B5 DERIVED. A_contact = 2·3·67 (exact). Three-depth products of selected-index depth counts: 0 hits in 73,150 triples. Three-depth sums: 141 hits (for example 2+14+386), so the sum reading cannot tell A_contact from its neighbours.
- B6 DERIVED. P4 weights (1+2r)e^(-r/3) for r = 1..20, their squares and their 20-term sum are non-constant polynomials in e^(-1/3), so they are transcendental (Lindemann) and never a whole count. |C(5/2)|^2 = 36e^(-5/3) lies strictly in (6, 7) (exact rational bounds on e).
- B7 DERIVED. The earlier lens route (spherical_promotion_2026-12-08.md:36, radius 32, depth 1, surface 128 times the half-turn constant) lies strictly between A_contact and A_contact + 1 (rational bounds 333/106 and 355/113 on the half-turn constant; gap above A_contact more than 6/53). With integer radius and depth the lens is never a whole number (192 pairs checked). A lens surface is not a contact count.

## 3. Link C: three depths (depth 1 solar-to-solar, depth 2 galactic, depth 3 universal)
- C1 Regime 1, P5 plus a local depth reset (handout X8), DERIVED conditional: if every depth applies the same collision map to its own spheres, the per-collision count is identical at depths 1, 2, 3. Checked for every count 1..40 and for A_contact, general k recursion to 12, cumulative C, C^2, C^3 and (1+2N)^k exact, plus the symbolic fixed point. The invariance holds for every value, so it does not select A_contact.
- C2 Regime 2, one global r under P4, DERIVED: d|C|/dr has the sign of (5 - 2r), so |C| strictly falls past 5/2. With depths at r = (5/2)s^k, s in I1, all 18 depth-to-depth ratios are strictly below 1 (exact series lower bound on e^x). At depth 3 with s = 12, |C| < 10^-600. Invariance across three depths fails.
- C3 OPEN HINGE (P4 vs P5): P5 asks for the same structure at every depth; P4 at one global r breaks scale. They agree only if r is reset at each depth (X8). Same hinge as H4 in core_rebuild_open_hinges_2026-12-17.md. Both readings are reported; neither is ejected.
- Depth names (solar, galactic, universal) are labels on tree depths 1, 2, 3 (X9). Nothing on the floor fixes which depth is which scale.

## 4. Link D: prior files (read after seal)
- level8_sphere_2026-12-10.md: closed 2-sphere already EJECTED from the floor (tree V - E = 1; octahedron only after admitting the two constant colourings, Y2). Same result as A1 and A4. Not a contact count.
- spherical_promotion_2026-12-08.md:36, theory/aegt_*_recalculation_2026-12-09.md:45-47,148 (the A_EGT recalculation file), cmb_bubble_overlap_2026-12-09.md:41,46: lens surface on two radius-32 shells with depth 1, geometry labeled supplied in those files; the lens depth is a non-whole number of polar steps there. B7 shows it is not an integer count.
- address_seam_2026-12-17.md / flipped_burden_2026-12-17.md:45: 12 = transactions of the minimal flag 2-sphere (internal-extra closure). Not A_contact.
- Prior closures of A_contact as a sphere-collision contact count: 0.

## 5. Ledger
DERIVED (15 rows): A1, A2, A3 (conditional on X1), A4, A5, B1 (conditional on X4), B2 configurations, B3, B3b, B4, B5, B6, B7, C1 (conditional on X8), C2.

SUPPLIED (BASE POSTULATE): Two Rocks primitives; P1 to P6.

SUPPLIED (INTERNAL EXTRA), every handout:
- X1 the P4 phase multiplies one amplitude (relative phase), needed for the state 2-sphere.
- X2 the state 2-sphere is a spatial bubble.
- X3 the extra face or closure rule that turns a glued tree into a closed surface.
- X4 ambient dimension 3 (for 12, for octahedra, for spatial spheres to collide).
- X5 kissing maximality theorem (cited, not re-proved).
- X6 choice of the octahedral geodesic family over icosahedral, tetrahedral, cube.
- X7 the frequency index k = 10, or a rule such as k = 4·(5/2); nothing on the floor maps a coupling distance to a shell frequency.
- X8 the local depth reset (regime 1).
- X9 assignment of solar, galactic, universal to depths 1, 2, 3.

EJECTED:
- J1 "a closed 2-sphere derives from P6 alone". Failure step: V - E = 1 with no 2-cells in all 6,917 shapes. Closed successors: (i) real P1+P2+P3 closes only S^1; (ii) leaf-glued double tree reaches Euler characteristic 1, not 2, without X3; (iii) P2 angle identification closes only S^1; (iv) complex relative phase gives a state 2-sphere only with X1, and not a spatial one without X2.
- J2 "A_contact derives parameter-free from Two Rocks + P1 to P6". Failure step: zero hits at selected indices I1 across 32 families, zero three-depth product hits. Closed successors: (i) octahedral 4k^2+2 lands at k = 10 only with X4, X6, X7; (ii) tree and glued families need N = 201, 202, 69 or K = 136, none selected; (iii) Goldberg-Coxeter has no icosahedral or tetrahedral route, octahedral only (10,0); (iv) P4-weighted shells are transcendental; (v) the lens route is non-integer; (vi) the one-operation route to 10 is one of seven, and families over I2 reach 29 of 201 nearby integers, so it selects nothing; three-depth sums hit 141 times.
- J3 "three-depth invariance fixes the value A_contact". Failure step: regime 1 invariance holds for every count tested. Closed successors: (i) regime 2 destroys invariance; (ii) cumulative C^3 cannot equal A_contact (A_contact = 2·3·67 is not a cube); (iii) (1+2N)^k is odd and A_contact is even.

OPEN HINGE: C3 (P4 global r vs P5).

## 6. Verdict
- Sphere termination: not from P6 alone (EJECTED). A 2-sphere of states needs X1; a spatial closed bubble needs X2 or X3.
- Same geometry at every depth: DERIVED with X8, and it holds for any count, so it does not pick a value. Without X8, P4 breaks it (OPEN HINGE).
- A_contact as an actual contact count: it is exactly the octahedral geodesic vertex count at frequency 10 (4·10^2 + 2) and appears in five other families at other unselected indices. The floor selects none of these indices. A_contact derived from the floor: EJECTED. The index and family needed: SUPPLIED (INTERNAL EXTRA) X4, X6, X7.
