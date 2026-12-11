# All-Scales Non-Linear Expansion (t115u) — EGT / Two Rocks

Pre-seal: `PRE_SEAL.md` (2026-12-11 13:49:36 EST, sha256 164d4516…ffc66), written before any computation.
Script: `all_scales_test.py` — exact sympy + Fraction, zero decimal literals, 10,297 checks, 0 failures, under 1 s.
Base: local commit 90c1818. Nothing pushed. The lattice is co-primitive by standing canon and is not re-derived here.

## Verdict
- **Target 1 (resistance from accumulated count): EARNED as energy-density inertia, KILLED as quantity blocking.**
  R_eff = 1 + Q_acc/q_p exactly at every scale. Quantity is never refused; the energy carried is independent of Q_acc.
  Real flux crowding appears only for simultaneous outgoing moves from one hand, at m = ceil(1/f).
- **Target 2 (directional feel): KILLED on scalar sites; polar preference EARNED from distance geometry; a
  magnetic-pattern term (u1·u2, no electric part) EARNED only with SUPPLIED neutral partners and a SUPPLIED
  shift coefficient.** On its own, the brief's `−2 r1 r2 (u1·u2)` term is the first-order part of the static electric
  dipole term, so it does not separate magnetic from electric. A handed (det) term is not needed for a magnetic-form
  force (premise corrected).
- **Target 3 (curvature / closure): effective-metric path bending EARNED above an exact core count, given the
  SUPPLIED identification "step cost = R_eff". Finite closure KILLED for the pure primitive at every finite Q_acc
  (checked to 10^61). Topological closure KILLED as derived (wrap SUPPLIED).**

## Labels used
DERIVED = follows by exact algebra or exact check from the listed inputs. SUPPLIED = input taken as given.
EJECTED = a route that dies under the test. ASSERTED: none.

## Supplied inputs
- S1 fractional transfer (q_A,q_B,E_A,E_B), 0<q<q_A, carried energy q·u_A (canon).
- S2 co-primitive lattice Z^d, scale counts S ∈ {1, 10, 10^3, 10^10, 10^20, 10^35, 10^61} (canon).
- S3 binder: simultaneity of parallel transfers (canon, used as given; this run does not test it on its own).
- S4 stripped EM: interaction K as a function of separation, shifting with the change in separation per step (canon).
- S5 counting convention: a transfer occupies one site (its receiver) or two sites (both endpoints).
- S6 periodic wrap of the box. S7 rationing rule for simultaneous outgoing moves. S8 site cap C_max.
- S9 directed edge flux J(x,û). S10 neutral partner: an opposite-sign charge that stays at each transfer origin.
- S11 an independent shift coefficient K1 (and K2) in K(d², s) = K0 + K1·s + K2·s², s = exact change in d².
- S12 identification of the lattice step cost with R_eff: w(x) = 1 + Q(x)/q. S13 core profiles Q(x).
- S14 handedness (placement) of a chiral background. S15 Euclidean squared distance on the lattice embedding.

## A0 — All-scales architecture
- D1 (DERIVED, exact brute force for d=1 S≤9, d=2 S≤4, d=3 S≤2; snake path for general S≥2): the open box S^d has
  d·S^(d−1)·(S−1) edges. Its maximum set of disjoint two-site transfers is floor(V/2), V = S^d.
  **Forced sharing count:** N = V+1 (one-site convention, pigeonhole) or N = floor(V/2)+1 (two-site convention).
  At or below that count, transfers can be placed on disjoint sites and repeat with zero interference; above it, overlap
  is unavoidable. The brief's edge count d·S^d+1 holds only on the wrapped box (S6), which adds d·S^(d−1) edges.
- D2 (DERIVED): S = 1 has zero edges, so no two-site transfer exists without the SUPPLIED wrap. The Planck-end
  box therefore needs S ≥ 2 to host the primitive at all.
- D3 (DERIVED, 403 checks over all 7 scales and d = 1,2,3): every transfer law (Δu_B, R_eff, gap ratio, Q_acc/q, ρ)
  is homogeneous of degree 0 under a common rescale of quantities. The scale S appears in no transfer law, only in the
  forced-sharing counts. Example forced-sharing counts for d = 3: S = 10 → 1001; S = 10^61 → 10^183 + 1 (one-site).
- Where non-linearity enters (DERIVED from D4 and D20): repetition stops being repetition at the second probe into the
  same hand. The gap after k probes is Q/(Q+kq), so equal probes give unequal shifts. Interference between distinct
  transfers starts at the forced-sharing count (D1). Breakdown of independent simultaneous moves happens at
  m = ceil(1/f) (D8).

## Target 1 — Resistance
- D4 (DERIVED, symbolic identity): u_B' = (Q_acc·u_B + q_p·u_p)/(Q_acc+q_p), so Δu_B = q_p(u_p − u_B)/(Q_acc+q_p).
- D5 (DERIVED, symbolic plus exact checks at Q_acc up to 10^61): R_eff = (u_p − u_B)/Δu_B = 1 + Q_acc/q_p;
  for k equal prior transfers of size q_p, R_eff = 1 + k (checked to k = 10^61).
- D6 (DERIVED): q_B' = q_B + q_p is legal for every finite Q_acc, and the carried energy q_p·u_p contains no Q_acc.
  → **E1 EJECTED:** quantity blocking from the pure primitive. **E2 EJECTED:** energy-flow resistance from Q_acc.
  What survives is energy-density inertia: weight 1/(Q_acc+q_p).
- D7 (DERIVED): if u_p = u_B, then Δu_B = 0 and R_eff is 0/0 (undefined). With no gap there is nothing to resist.
- D8 (DERIVED, 8 fractions × 219 m values): m simultaneous independent outgoing moves of fraction f from one hand
  leave q_A(1 − m·f), which is positive iff m < ceil(1/f). **Independent stacking breaks at m = ceil(1/f)**
  (f = 1/2 → 2, f = 3/10 → 4, f = 1/100 → 100).
- D9 (DERIVED): the same m moves made sequentially (non-resetting canon) leave (1−f)^m > 0. They never break, so the
  breakdown belongs to simultaneity (S3) and not to repetition.
- D10 (DERIVED given S7): the rationing rule f/(1+(m−1)f) equals 1/(m − 1 + 1/f), keeps the hand occupied
  (q_A' = q_A(1/f − 1)/(m − 1 + 1/f) > 0), and lies strictly between f/m and 1/(m−1). Delivered share per
  transfer falls as 1/m: flux resistance from crowding. The rule itself is not unique and stays SUPPLIED.
- D11 (DERIVED given S8): N_cap = ceil((C_max − q0)/q) exactly (checked, including C_max = 10^61).

## Target 2 — Directional preference
- D12 (DERIVED, all 48 signed-permutation lattice symmetries × 4-step stacks): the scalar site update never reads û,
  so (q,E) are identical under every rotation, for every N. **E3 EJECTED:** directional preference from density on scalar sites.
- D13 (DERIVED, symbolic, given S15): |R + r2 û2 − r1 û1|² = R² + r1² + r2² + 2R·(r2û2 − r1û1) − 2 r1 r2 (û1·û2).
  The last term flips under û2 → −û2 and is linear in bundle count M by pairwise superposition.
- D14 (DERIVED, symbolic): for any K(d²), the 4-term second difference of two displaced charges has leading order
  −2(a·b)K' − (2R·a)(2R·b)K''. For K = 1/d this is [a·b − 3(a·R̂)(b·R̂)]/R³, which is the static electric
  dipole pattern. **E4 EJECTED:** the `−2 r1 r2 (û1·û2)` term as a magnetic signature on its own; it is the first-order
  piece of the electric term and appears in the end-state static interaction.
- D15 (DERIVED, exact integer squared distances): one source transfer plus the probe base always lie in one plane;
  reflection through it swaps the two transverse probe options, so distance-only responses are equal (81 coplanar
  sources checked). **E5 EJECTED:** left/right preference with a coplanar background. With M = 2 non-coplanar source
  transfers (det = 1 ≠ 0), the squared-distance multisets differ ([1,3,5,6] vs [5,5,6,11]): left/right preference is
  **earned at M = 2 sources + 1 probe**. The mirror background swaps the two multisets exactly, so the sign of the
  preference is set by the background's handedness (S14).
- D16 (DERIVED, symbolic): û2 × (û1 × R) = û1(û2·R) − R(û1·û2). A current-on-current magnetic-form force contains
  only polar dot products, so no det or handedness convention is required. **E9 EJECTED:** the premise that magnetic
  feel needs a chiral (det) term.
- 2C (SUPPLIED S9): stored edge flux gives J(x,+û) ≠ J(x,−û) by storage, not by derivation (1 check).
- D17 (DERIVED given S10, S11; symbolic plus 96 exact spot checks): take neutral elements (the carrier moves, its
  partner stays) with a common pre-move separation and exact s for each of the 4 charge pairs. Then K0 cancels exactly,
  and the first-order shift sum is **exactly −2 r1 r2 (û1·û2)·K1**, to all orders in step size, with no (R·a)(R·b)
  part and no electric remainder. It flips sign when one transfer reverses. This is the Neumann mutual-interaction
  pattern. **Earned at count 2: one source element + one probe element, under the binder.**
- D18 (DERIVED): the second-order shift sum has leading term −8(R·a)(R·b)·K2, which is the Weber pattern.
- D19 (DERIVED, symbolic chain rule): ∂²|x1−x2|/∂s1∂s2 = −[t1·t2 − (r̂·t1)(r̂·t2)]/r. So the Neumann and Weber
  patterns differ by a mixed derivative, and their sums over closed loops agree.
- Honest hinge (DERIVED from D14 vs D17): if the "shift" is only K0 re-evaluated at the moved separation (K1 = K0'),
  the result is the electric dipole pattern (1, −3), and nothing magnetic is separated. A magnetic pattern requires K1
  to be an independent SUPPLIED coefficient. The canon phrase "shifting with relative motion" is exactly that supply;
  it is not derived here.

## Target 3 — Curvature / closure
- D20 (DERIVED, exact iteration, 4 cases): origin density is invariant under outgoing moves, so repeated probes of
  size q into a hand holding Q leave gap_k/gap_0 = Q/(Q + kq) (telescoped). The exact step count to cut the gap by a
  factor (1−ε) is **k_min = ceil(ε·Q/((1−ε)·q))**: linear in Q (ε = 1/2 → k = Q/q, checked at 10^10, 10^35, 10^61).
- D21 (DERIVED): q/(Q+q) > 0 for every finite Q (checked at 10^61). Stiffening is asymptotic, as 1/Q, and never
  exact zero in a finite count. **E6 EJECTED:** finite closure from the pure primitive.
- D22 (DERIVED given S12, S13; exact Dijkstra on [−10,10]², endpoints (−8,0)→(8,0)): with a point core Q(0) = K·q,
  the straight path costs 16 + K and the detour costs 18. **Bending iff Q > 2q; tie at Q = 2q** (7 values incl. 10^61).
- D23 (DERIVED given S12, S13): with a diffuse core Q(x)/q = K/(1+|x|₁)², an exact parametric walk search plus
  Dijkstra verification gives **Q_crit/q = 16200/9763** (detour length 18). There is a tie at Q_crit, the path stays
  straight at Q_crit − 10^−6, and it bends at Q_crit + 10^−6.
- D24 (DERIVED): flat shells from a point have exactly 4R sites (R = 1..8). With K = 8, the weighted shells for
  R = 1..8 are [0,0,4,0,8,0,12,16] against [4,8,12,16,20,24,28,32] flat (40 vs 144 within R ≤ 8). That is a
  shell-count deficit around the dense core, the curvature-like signature without angle measure.
- D25 (DERIVED): the weighted distance satisfies the triangle inequality (125 triples). It is a genuine metric:
  effective geometry, not a new object.
- D26 (DERIVED): density changes weights only, never adjacency. The open 5×5 box keeps Euler characteristic 1;
  characteristic 0 (torus) needs the SUPPLIED wrap edges. **E7 EJECTED:** topological closure from density.
- D27 (DERIVED given S8): a capped site is impassable to incoming moves, and enclosing one site takes exactly 2d capped
  neighbours (4 in Z², 6 in Z³). That trapping count exists only under the SUPPLIED cap.
- D28 (DERIVED given S7): rationed crowding leaves every share at 1/(m−1+1/f) > 0, so it never closes.
  **E8 EJECTED:** closure from rationed crowding.

## Earn / Kill count table (all scales S = 1 … 10^61, S appears only in A0)
| Branch | Result | Count |
|---|---|---|
| A0 interference onset | earned | N = S^d + 1 (one-site) / floor(S^d/2) + 1 (two-site); S = 1 hosts 0 transfers without wrap |
| A0 scale invariance | earned | 0 occurrences of S in any transfer law |
| 1A density inertia | earned | k = 1 prior transfer: R_eff = 2; R_eff = 1 + k |
| 1A quantity blocking | killed | no finite Q_acc refuses q_p |
| 1B crowding breakdown | earned | m = ceil(1/f) simultaneous outgoing moves |
| 1B rationed flux resistance | earned (rule SUPPLIED) | share 1/(m−1+1/f) |
| 1C cap | earned (cap SUPPLIED) | N_cap = ceil((C_max − q0)/q) |
| 2A scalar direction | killed | every N ≥ 1, all 48 symmetries |
| 2B polar preference | earned | 1 source + 1 probe (electric-dipole pattern) |
| 2B as magnetic signature | killed | identical to first-order electric term |
| 2B left/right | killed at M = 1; earned at M = 2 non-coplanar (sign SUPPLIED by background) |
| 2C edge flux | supplied | — |
| 2D magnetic pattern u1·u2 | earned given S10, S11 | 2 neutral elements |
| 3A path bending | earned given S12 | Q > 2q (point core); Q > (16200/9763)q (diffuse) |
| 3A shell deficit | earned given S12 | 40 vs 144 shell sites, R ≤ 8, K = 8 |
| 3B finite closure, pure | killed | every finite Q (to 10^61) |
| 3B trapping with cap | earned (cap SUPPLIED) | 2d capped neighbours |
| 3B topological closure | killed as derived | density leaves Euler characteristic unchanged |

## Tally
28 DERIVED, 15 SUPPLIED, 0 ASSERTED, 9 EJECTED, 0 open items. 10,297 exact checks, 0 failures, 0 floats.

---

# Addendum t116u — Targets 4, 5, 6 (same run; T1–T3 text above unchanged)

Pre-seal: `PRE_SEAL_T116U.md` (2026-12-11 13:58 EST, sha256 fa617722…d73c), written before T4–T6 code.
Script: `t116u_test.py` — exact sympy + Fraction, 480 checks, 0 failures, under 1 s. Combined run total: 10,777 checks.

## Target 4 — Cylinder to sphere (counts only)
- D29 (DERIVED): independent enumeration along two perpendicular axes gives the product set [−Z,Z] × [0,R]. Its
  boundary carries several squared radii (Z = R = 3: {9, 10, 13, 18}), so it is a cylinder/box, not a sphere.
  **Null N4: the sphere is not an enumeration artifact of independent axes; it needs a coupling rule.**
- Successors to N4:
  - N4a (DERIVED given the lattice): a shared count budget |x|+|y|+|z| = n gives a closed octahedron with exactly
    4n²+2 sites (n = 1..30). It is closed but not round (vertex vs face-centre squared radius, n = 3: 9 vs 3). **EARNED: closure. KILLED: roundness.**
  - N4b (DERIVED, symbolic over all 48 lattice symmetries): the only quadratic invariant is k(x²+y²+z²), so the
    Euclidean form is forced by lattice symmetry once a degree-2 budget is chosen. The degree-2 choice is SUPPLIED.
    There are two independent quartic invariants, so roundness is not forced beyond second order. The exact quadratic
    shell x²+y²+z² = n is empty at **n = 7** (first empty shell). The empty shells are exactly n = 4^a(8b+7)
    (Legendre form, checked n < 120). **EARNED: quadratic form. KILLED: exact spherical surface at n = 7.**
  - N4c (DERIVED given equal step weights, SUPPLIED): over n-step walk counts in Z², the second moments are exactly
    isotropic for every n (⟨x²⟩ = ⟨y²⟩ = n/2, ⟨xY⟩ = 0). The fourth moments are ⟨x⁴⟩ = n/2 + 3n(n−1)/4 and
    ⟨x²Y²⟩ = n(n−1)/4, so the anisotropy is (⟨x⁴⟩−3⟨x²Y²⟩)/⟨x⁴⟩ = **2/(3n−1)**. This is exact for n = 1..14 and falls to 0
    in the limit, but never reaches 0 at finite n. **EARNED: roundness as a large-count limit of counting. Never exact at a finite count.**
    This also serves as a successor to the n = 7 empty-shell null.
  - N4d (DERIVED): lattice spin (the 4-fold turn) has an orbit of 4 points for every ρ. Lattice points on x²+y² = ρ²
    are irregular (4, 4, 4, 4, 12, … , 20 at ρ = 25). **KILLED: a spin-generated circle.**
- T4 verdict: a sphere requires a SUPPLIED coupling (a degree-2 budget). Counting alone gives the octahedron
  (exactly) and roundness only as the 2/(3n−1) limit of walk counts.

## Target 5 — Mass proxy vs gravity proxy (S = 1 … 10^61)
SUPPLIED: d = 3, fill of one count per site → M(S) = S³, q_p = q = 1, crowding fraction f = 1/2. All numbers are DERIVED from these inputs.
| Proxy | Ratio to M | Difference | Behaviour over S |
|---|---|---|---|
| R_eff − 1 = Q_acc/q_p | 1 | 0 | identical at every scale; **definitional** (same count), so not an independent equivalence test |
| R_eff = 1 + M | 1 + 1/M | 1 | converges; S = 1 ratio 2, S = 10 ratio 1001/1000, S = 10^61 ratio 1 + 10^−183 |
| crowding 1 + (M−1)f | f + (1−f)/M | — | equal only at S = 1 (M = 1); diverges to ratio 1/2 |
| inverse rationed share M − 1 + 1/f | 1 + (1/f − 1)/M | 1/f − 1 = 1 | converges |
| point-core path excess max(0, M−2) | 0 at S = 1; 1 − 2/M from S = 10 | −2 (S ≥ 10) | null at S = 1, converges after |
Nulls and successors:
- N5-crowding (ratio → f ≠ 1). Successors: T5c, excess crowding/(M−1) = f exactly (KILLED at every scale);
  T5d, inverse share (EARNED, ratio → 1); and the R_eff ratio 1 + 1/M (EARNED, converges).
- N5-path (S = 1, M = 1 does not bend). Successors: T5a, path/M = 1 − 2/M (EARNED from M = 3); T5b, the diffuse core
  threshold 16200/9763 > 1, so S = 1 still does not bend (KILLED at S = 1); and point-core threshold 2, which is
  independent of the endpoints (D22).

## Target 6 — Dead-end successors (≥ 3 per null; every one run to an exact earn or kill)
| Null | Successor 1 | Successor 2 | Successor 3 |
|---|---|---|---|
| E1 quantity blocking | sender limit q < q_A: EARNED (sender-side, not receiver) | downhill-only rule: KILLED at every finite k (gap g0·Q/(Q+kq) > 0) | two-way alternation: KILLED (net flow per cycle ((1−f)²−1)(a−a*) ≠ 0) |
| E2 energy-flow resistance | energy per unit moved = u_A, invariant: KILLED | excess energy q·gap falls as Q/(Q+kq): **EARNED**, resistance (Q+kq)/Q from k = 1 | split among m receivers, same total: KILLED |
| E3 scalar direction | neighbour-read gradient 2q·û (read rule SUPPLIED): EARNED polar at 1 transfer | sub-site resolution 2 (SUPPLIED): EARNED | system dipole q r û (DERIVED, electric-type, not site-local): EARNED |
| E4 dot term not magnetic | K1 = K0′: KILLED (keeps the (R·a)(R·b) part) | independent K1: EARNED (D17) | two closed 4-edge square loops, K1 = 1/d²: sum **64/5**, exact flip on reversal: EARNED |
| E5 coplanar chirality | M = 2 non-coplanar: EARNED (sign SUPPLIED) | all 6561 coplanar M = 2 sources: KILLED | collinear M = 1..5 (z-transverse probe): KILLED |
| E6 finite closure (pure) | cap: EARNED given SUPPLIED C_max | resolution floor 1/N_res (SUPPLIED): EARNED, k_close = least k with g0·Q/(Q+kq) < 1/N_res | path cost through any finite core is finite: KILLED (no horizon, to 10^61) |
| E7 topological closure | wrap: EARNED given SUPPLIED wrap (V−E+F = 0) | capped L1 shell: 4R capped sites trap 2R²−2R+1 sites (R = 1..6): EARNED given cap | finite weights leave reachability unchanged: KILLED |
| E8 crowding closure | no rationing → forbidden move at m = ceil(1/f): EARNED | floor (SUPPLIED): m_close = floor(N_res + 1 − 1/f) + 1: EARNED | sequential moves: KILLED ((1−f)^m > 0) |
| N4 cylinder → sphere | octahedron (N4a) | quadratic form forced, surface empty at n = 7 (N4b) | walk-count roundness 2/(3n−1) (N4c); plus N4d spin |
| N5 nulls | see Target 5 | | |
E9 (the "magnetic needs det" premise) is a premise ejection, not a target null. Confirming checks (DERIVED): the force
û2×(û1×R) transforms as a polar vector under a mirror, while the intermediate û1×R is axial.
Honest note on check strength: E3b, E6c and E7c are one-line structural checks; their content is the stated proof,
not a numerical search.

## Addendum tally
New: 12 DERIVED (D29, N4a–N4d, T5 table, E2b, E3c, E4c, E7b, E8b closed forms, E9 checks), 6 new SUPPLIED
(degree-2 budget, equal step weights, fill M = S³, f = 1/2, neighbour-read rule, resolution floor N_res; sub-site resolution
counted with the read rule), 0 ASSERTED, 18 new EJECTED routes (10 successor kills E1b,E1c,E2a,E2c,E4a,E5b,E5c,E6c,E7c,E8c; N4 plus N4a-roundness, N4b-surface, N4d; T5b, T5c; N5-crowding, N5-path).
Combined record: 40 DERIVED, 21 SUPPLIED, 0 ASSERTED, 27 EJECTED, 0 open items; 10,777 exact checks, 0 failures, 0 floats.
