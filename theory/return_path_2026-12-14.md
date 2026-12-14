# Return Path as Circuit Closure (t123u)

Collective EGT / Two Rocks framework record. Local only, nothing pushed. Base commit db3e0a1.
Pre-seal: return_path_2026-12-14/PRE_SEAL.md, sealed 2026-12-14 06:47:53 EST, sha256 03e312e87c9b6aeaa21ff56d8067d3d27d053cdbdc5a50a4542b296358ae7ce4. Written before reading any prior file or running any code.
Verifier: t123u_return_path.py (integers, Fraction, sympy; no floating values), log run.log: **129,300 exact checks, 0 failures**, about 12 s wall clock.
Baselines: single-move 34b0352 (all_scales_expansion_2026-12-11.md, Target 4), two-beat 7ab2309 (two_beat_cycle_2026-12-12.md, Stage 5), cylinder + oscillation 00f50b0 (cylinder_oscillation_2026-12-14.md). Context: binder 30e765c, orientation db3e0a1.
Ledger: 31 DERIVED, 11 SUPPLIED, 0 ASSERTED, 16 EJECTED. Open items: 0.

## Verdict
- **(a) Forces x²+y²+z²? PARTLY.** Degree 2 is now **DERIVED as the leading order of the conservation operator**: closure (no net change at any hand) kills the degree-0 term, reflection evenness kills degree 1, and the degree-2 coefficient is a positive weight sum, so degree 2 beats degree 4 at long range (D6, D7, D10). The isotropic coefficient x²+y²+z² still comes from the Oh-symmetric equal split on the SUPPLIED lattice (S1, S2), as in every baseline. An exact x²+y²+z² surface at finite separation is **not** derived: the point-source potential is anisotropic at relative order 5/12 · r^-2 (D12, D13, E3). Without closure (a loss term) the level sets are never round, even at infinite separation (D11, E4). So the claim holds in a precise, limited sense: **the asymptotic sphere needs the return path; no finite sphere follows from it.**
- **(b) Closes the empty shells? NO on site shells; YES on transfer-centre shells, with the gap set relocated.** Circuits visit only lattice sites, so the 48 site empties for n ≤ 300 (first n = 7) stay (D15). Equipotentials, circuit areas, and source–sink separations all keep the Legendre gaps (D16–D18). Distances from a hand to transfer centres fill every shell r² = j + 1/4 (D20). The half-step centre is now DERIVED: it is the unique fixed point of the hand swap (D19), and the set keeps full 48-element symmetry. But the union of all cell centres has gap set exactly 4^a(8b+7) in quarter units (D21), so the gaps move rather than vanish. This comes from the transfer's swap symmetry, not from closure specifically.
- **(iii) Roundness without supplied degree 2? Large-scale YES (DERIVED as leading order), finite NO.** Isotropic degree 2 at large scale is DERIVED from conservation + evenness + Oh. The circuit midpoint measure has positive, strictly decreasing 4th-order anisotropy for L = 2..12 (D22). Supplied stencil weights can make 4th and 6th order exact but not 8th (D23), bcc and fcc stay anisotropic at 4th order (D24), and no finite positive stencil is isotropic at every order (D25).
- **R4 large-body contact: NOT from the return path alone.** Two neutral circuits interact through the current-current (mutual) term with **no 1/R or 1/R² term** and an R^-3 coefficient exactly 3(m1·n̂)(m2·n̂) − m1·m2 (D26). That is reversal-odd and sums to exactly 0 over orientations (D27). It becomes sign-independent (−|M|) only under a SUPPLIED relaxation rule, and it still falls as R^-3 (D28). Zero-moment aggregates fall as R^-5 or R^-6 (D29). A non-cancelling 1/R contact appears only if positive quantity sources the conservation operator and the receiver couples to it (S7, D30). Every strength stays SUPPLIED (S8), and the A_EGT slot is untouched.

## R0: formalize
- Return path (S3, introduced by the order): a closed walk of transfers on the SUPPLIED lattice (S1), Σ displacements = 0, carried as an edge flow.
- D1 DERIVED: closed-walk counts at length 2L, L = 0..8: 1, 6, 90, 1860, 44730, 1172556, 32496156, 936369720, 27770358330. These equal C(2L,L)·Σ(L!/(i!j!k!))² exactly, and Σ_x W_L(x)² equals the count (midpoint split).
- D2 DERIVED: every closed walk to length 8 has net quantity change 0 at every hand (discrete divergence-free). That is checked on all 46,686 walks.
- D3 DERIVED (erasure vs circuit): erasure = the step word reduces to empty by cancelling adjacent back-steps. Erasure counts are 1, 6, 66, 876, 12786 (lengths 0..8), equal to the 6-regular tree return counts. Through length 8, erasure is exactly the zero-net-flow class: there are 0 non-erasure walks with zero flow. Erasure always has zero area.
- D4 DERIVED: circulating (non-erasure) circuits are 0, 24, 984, 31944 at lengths 2, 4, 6, 8. The shortest has length 4: the 24 oriented plaquettes through the start. At length 8, 192 circulating circuits have zero net area (figure-eights). Circulating counts by extent (max r² reached):
  - length 4: {2: 24}
  - length 6: {2: 552, 3: 240, 4: 48, 5: 144}
  - length 8: {2: 9864, 3: 8544, 4: 2208, 5: 7368, 6: 3168, 8: 360, 9: 144, 10: 288}
- D5 DERIVED: the area vector A = (Σ y dz, Σ z dx, Σ x dy) is an integer vector. Σ x dy = −Σ y dx holds exactly, because unit steps have dx·dy = 0. A adds under concatenation, and plaquettes give ±e_i, so every integer vector is a circuit area.
- D31 DERIVED: every length-2 closed walk is erasure (6 of 6). **The two-beat return leg (t117u D6) is pure erasure: zero area, zero net flow.** A return path that is not erasure needs length at least 4. E1 EJECTED: two-beat alternation as the return path.

## R1: does closure force x²+y²+z²?
- D9 DERIVED: steady fractional forwarding q = (1−f)q + (f/6)Σ q(x+e) + source gives exactly (f/6)·Lap q = −source, where f only scales. With a loss rate ell (S10, contrast branch only), (f/6)·Lap q − ell·q = −source, which adds a degree-0 term.
- D7 DERIVED: for a general nearest-neighbour stencil (w0; w+_i, w−_i):
  - degree 0 = w0 − Σw, which is zero exactly under conservation
  - degree 1 = −iΣ(w+_i − w−_i)k_i, which is zero exactly under reflection evenness
  - degree 2 = Σ(w+_i + w−_i)/2 · k_i², which is isotropic exactly when the axis weights are equal
- D8 DERIVED: the Oh average of any quadratic Σ a_ij k_i k_j is (trace/3)|k|² (48 operations), so the Oh-symmetric split (S2) forces the isotropic quadratic.
- D6 DERIVED: D(k) = Σ(2 − 2cos k_i) = |k|² − |k|⁴/20 − K4/12 + Σk_i⁶/360 − …, where K4 = Σk_i⁴ − (3/5)|k|⁴ is harmonic with zero sphere average. All odd orders are 0.
- D10 DERIVED: with positive weights the degree-2 coefficient is positive, so at long range degree 2 dominates degree 4. In t117u, degree 2 over degree 4 was not excluded (E7 there). **Shift: degree-2 dominance moves SUPPLIED → DERIVED, as the leading order of the conservation operator.**
- D12 DERIVED (point source, return to infinity): G ~ A_inf [1/r + (5Σx_i⁴/r⁴ − 3)/(8r³)], i.e. a1 = 5/8 and b1 = −3/8. A_inf is the lattice normalization constant; it is named, not evaluated.
  - The bare 1/r leaves a lattice residual at r^-5. The corrected form cancels it exactly on 6 directions (1,0,0), (1,2,2), (0,3,4), (2,3,6), (1,4,8), (2,6,9), as exact rational u = 1/t series.
  - Completeness: the r^-5 residual lies in the 2-dimensional Oh-invariant span {Σx⁴/r⁹, 1/r⁵}, and two directions with different Σx⁴/r⁴ separate it. The correction has no Oh-invariant degree −3 harmonic, so it is unique.
- D13 DERIVED: relative correction × r² is 1/4 on the axis, −1/16 on the face diagonal and −1/6 on the body diagonal. Level-set anisotropy (axis − body) is **5/12 · r^-2**. It is nonzero at every finite r and tends to 0 as r grows. E3 EJECTED: an exact sphere at finite separation.
- D14 DERIVED (return to a SUPPLIED cube boundary S4, M = 5 and 7, exact rationals):
  - G(0) − G(e1) = 1/6.
  - Boundary return flux = 1 exactly, so all source quantity comes back.
  - Equal-r² sites split. At r² = 9, (G(3,0,0) − G(2,2,1))/G(3,0,0) lies in (7/100, 8/100), the same sign as D13. At r² = 25 the sign reverses, because the cube boundary dominates. E16 EJECTED: finite-box roundness.
- D11 DERIVED (no closure → never round): the transform Σ_x G(x)e^{p·x} is a geometric walk series. It converges exactly inside K_m = {p : Σ(2cosh p_i − 2) ≤ m}, with m = 6·ell/f, so the decay rate in direction n̂ is the support function of K_m.
  - K_m is never a ball for m > 0. A ball would need 1 + cosh a = 2cosh(a/√2), but the coefficients agree only through a², and 2^(1−k)/(2k)! < 1/(2k)! for every k ≥ 2 (checked k ≤ 20 and proved).
  - Squared decay radii: axis m − m²/12 + m³/90, face diagonal m − m²/24 + m³/360, body diagonal m − m²/36 + m³/810. These are equal at leading order only, so the shape is round only as m → 0, which is the closure limit.
  - E4 EJECTED: a non-conserving route to roundness.
- **Null N1 (exact finite sphere not forced).** Successors: D11 lossy contrast (EARN: closure is necessary for asymptotic roundness), D13 decay law (EARN: limit only, 5/12 · r^-2), D14 Dirichlet box (KILL: finite box not round), D23 supplied stencil (KILL at 8th order; see R3).

## R2: empty shells
- D15 DERIVED: r3(n) = 0 exactly at n = 4^a(8b+7) for n ≤ 4000. That gives 48 empties for n ≤ 300, first n = 7. Circuits to length 8 visit r² ∈ {0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 16} and never a Legendre value. E5 EJECTED: circuits closing site shells.
- **Null N2.** Successors:
  - S2a, D16 DERIVED: in the M = 7 potential, site shells split into several levels (r² = 9, 17, 18, 25, 26, 27, 29, 33, …). Relabelling by potential adds no site, and r² = 7 and 15 carry none. **KILL (E6).**
  - S2b, D17 DERIVED: circulating circuits to length 8 realize 129 area vectors with |A|² ∈ {0, 1, 2, 3, 4, 5, 6, 8, 9, 16}. By D5 every integer vector is realized, so the |A|² gaps are exactly 4^a(8b+7). **KILL (E7).**
  - S2c, D18 DERIVED: a source–sink separation is a lattice vector, so it has the same 48 empties. **KILL (E8).**
  - S2d, D19 DERIVED: the hand swap x → X0 + X1 − x has exactly one fixed point, the bond midpoint (1/2, 0, 0). The transfer centre sits there, so this is not a supplied offset.
  - S2d, D20 DERIVED: hand-to-transfer-centre shells r² = j + 1/4 are filled for every j ≤ 4000. Proof for all j: 4j + 1 is never 4^a(8b+7), so it is a sum of three squares, and squares mod 4 force exactly one odd entry (checked for every representation, j < 200). The face family j + 1/2 is filled for j ≤ 4000. The cube family 2b + 3/4 is filled, and 2b + 7/4 is empty (b < 2000). The bond-centre set is invariant under all 48 cubic operations. **EARN.** Shift: the cylinder run's half-step S7 (16-element symmetry) moves SUPPLIED → DERIVED, with 48-element symmetry.
  - S2e, D21 DERIVED: the union of sites and bond, face and cube centres in quarter units has gap set exactly 4^a(8b+7) for m ≤ 16000 (2665 gaps). **KILL (E9) as a closure: the gaps move, they don't vanish.** The bond family is gap-free only because it avoids the classes 0 mod 4 and 7 mod 8.

## R3: roundness without supplied degree 2
- D22 DERIVED (circuit midpoint measure W_L(x)²): second moments are isotropic with zero off-diagonal for L = 1..12. The 4th-order anisotropy is positive and strictly decreasing, never 0 in range:
  - A1 = (⟨x⁴⟩ − 3⟨x²y²⟩)/⟨x⁴⟩ = 1/4, 11/59, 7/52, 215/2039, 721/8296, … for L = 2, 3, 4, 5, 6, …
  - A2 = ⟨x⁴⟩/(3⟨x²y²⟩) − 1 = 1/3, 11/48, 7/45, … , 24725399/556714587 at L = 12
  - No closed form is claimed. E10 EJECTED: finite-L roundness of the circuit measure.
- **Null N3.** Successors:
  - S3a, D23 DERIVED with S5 SUPPLIED weights: adding 110 neighbours at weight 1/2 gives exact 4th order, but 6th fails. Shells 100:110:111:200 at weights 1 : 1/2 : 1/8 : 1/16 (= 16:8:2:1, the same ratio as the cylinder run's walk multiplicities) give exact 4th and 6th order. Adding 8th order leaves no solution. **EARN 4th/6th (supplied), KILL 8th (E11).**
  - S3b, D24 DERIVED: bcc (8 − 8∏cos k_i) and fcc (12 − 4Σcos k_i cos k_j) both pass conservation and evenness and have an isotropic quadratic 4|k|². Their quartics are −(Σk⁴ + 6Σk_i²k_j²)/3 and −(Σk⁴ + 3Σk_i²k_j²)/3, and neither is isotropic (isotropy needs ratio 1 : 2). **KILL (E12).**
  - S3c: D13 gives an exact r^-2 decay of the potential anisotropy. **EARN: limit-only roundness.**
  - S3d, D25 DERIVED: no finite positive stencil is isotropic at every order. If D(k) = F(|k|²) near 0, analyticity extends it to all real k. Periodicity under the reciprocal period P then gives F(P²) = D(P e_x) = 0, so D vanishes on the whole circle |k| = P in a plane. But a positive stencil vanishes only at reciprocal-lattice points, a contradiction. **KILL: all-orders roundness is a limit only.**

## R4: large-body contact
- D26 DERIVED: a unit circuit (plaquette) has zero charge at every hand and area vector ±e_i. The mutual term M = Σ (d_a·d_b) Φ(R + c_b − c_a) uses the current-sourced kernel S11, with Φ the 1/r shape from D12. On 6 directions × 36 orientation pairs (216 checks): the R^-1 and R^-2 coefficients are 0, the R^-3 coefficient is exactly 3(m1·n̂)(m2·n̂) − m1·m2, and the R^-4 coefficient is 0. **The magnetic-type loop-loop form is DERIVED given S11; its coefficient K1 stays SUPPLIED (S8).** Unlike the orientation run's electric term, which summed to 0 on closed loops, this closed-loop term is not 0.
- **Null N4 (no sign-independent, non-cancelling contact from closure alone).** Successors:
  - S4a, D27 DERIVED: the sum over the 6 orientations of either circuit is exactly 0 at every order. **KILL (E13).**
  - S4b, D28 DERIVED with S6 SUPPLIED relaxation: min over reversal = −|M| ≤ 0, which is sign-independent, but it falls as R^-3. **EARN sign-independence; KILL as an inverse-separation contact (E14).**
  - S4c, D29 DERIVED: aggregates with zero net moment (+m and −m circuits two steps apart) have their first nonzero term at R^-5 or R^-6. 6 of 54 combinations vanish to order 9 by symmetry. **KILL: steeper still.**
  - S4d, D30 DERIVED with S7 SUPPLIED: if positive quantity (0 < q, canon) sources the conservation operator and the receiver couples to that field, two aggregates get a 1/R coefficient Q1·Q2 > 0. That held on 50 random aggregates, so it never cancels. **EARN the form; source rule, coupling and strength stay SUPPLIED.** E15 EJECTED: the return path alone supplying the large-body contact.

## Comparison table
| test | single-move (34b0352) | two-beat (7ab2309) | cylinder + oscillation (00f50b0) | return path (this run) |
|---|---|---|---|---|
| (a) x²+y²+z² forced? | only by Oh once degree 2 is supplied | evenness derived; isotropy from Oh | no: drops to 16-element symmetry unless amplitudes are matched | degree 2 DERIVED as the leading order of the conservation operator; isotropy from the Oh equal split (S2); no exact finite sphere (5/12 · r^-2) |
| (b) empty shells closed? | no (first 7) | no (48); only with a supplied 4th axis or width 3 | no by counting; yes with a SUPPLIED half-step (16 elements, weight 1 only) | site shells no (48); transfer-centre shells j + 1/4 all filled with the half-step DERIVED (swap fixed point, 48 elements); union gaps relocated, same Legendre set |
| (iii) roundness | 2/(3n−1), never 0 | 1/(n−1), never 0 | −2/(3n−2) or −2/(3n), never 0 | circuit measure positive and decreasing, never 0 for L ≤ 12; potential anisotropy 5/12 · r^-2; closure necessary for asymptotic roundness (lossy case never round) |
| large-body contact | mass = gravity by definition only | dipole form 1/R^3 needs polarity; K1 supplied | not tested | neutral circuits: R^-3 loop-loop form DERIVED (given S11), orientation sum 0; sign-independent only with relaxation (S6); 1/R non-cancelling only with the quantity-source rule (S7); strengths SUPPLIED |

## SUPPLIED → DERIVED shifts
1. Degree 2 dominating degree 4 at long range: two-beat E7 (not excluded) → DERIVED as the leading order of the conservation operator (D7, D10).
2. Half-step offset: cylinder S7 (supplied, 16 elements) → DERIVED as the transfer centre, the unique fixed point of the hand swap, with 48 elements (D19, D20).
3. Asymptotic roundness of the potential, with the exact law 5/12 · r^-2 and the necessity of closure (D11–D13).
4. Neutral-circuit loop-loop form 3(m1·n̂)(m2·n̂) − m1·m2 at R^-3, with no 1/R or 1/R² terms: DERIVED given S11 (form only).
5. The two-beat return leg is classified as pure erasure (D31).

Not shifted: isotropic coefficient (S1, S2 lattice), exact finite sphere, site-shell empties, K1, every strength, the A_EGT slot.

## Prediction record (sealed before any code)
- P0: closed counts, shortest circuit 4 and its count of 24 all held. **Missed:** erasure counts at lengths 6 and 8 were sealed as 726 and 8646; the exact values are 876 and 12786 (pre-seal arithmetic error, recorded as a miss).
- P1, P2, P3 held as sealed.
- P4 held: R^-3 dipole form, orientation sum 0, −|M| relaxed, 1/R needs a supplied source rule.

## Ledger
- DERIVED (31): D1–D31 above. Proofs: D11 (non-ball), D12 (uniqueness and completeness), D20 (all j), D21 (Legendre), D25 (all orders). The rest are exact enumerations over the stated ranges.
- SUPPLIED (11):
  - S1 cubic lattice Z³ and nearest-neighbour adjacency (co-primitive)
  - S2 Oh-symmetric equal split of forwarded quantity
  - S3 the return path primitive (introduced by the order)
  - S4 Dirichlet cube boundary
  - S5 extra stencil shells/weights and the bcc/fcc alternatives
  - S6 relaxation (energy-minimizing orientation) rule
  - S7 quantity-sources-field rule and receiver coupling
  - S8 all coupling strengths (K1, physical scale of A_inf, the A_EGT slot)
  - S9 exact degree-2 shell label at finite n
  - S10 loss rate ell (contrast branch only)
  - S11 current components source the conservation operator (mutual kernel)
- ASSERTED: 0.
- EJECTED (16):
  - E1 two-beat return leg as the return path
  - E2 erasure as a circuit (zero flow, D3)
  - E3 exact finite sphere
  - E4 lossy route to roundness
  - E5 circuits closing site shells
  - E6 equipotential shells
  - E7 area shells
  - E8 source–sink shells
  - E9 union of cell centres as a closure
  - E10 finite-L circuit-measure roundness
  - E11 8th-order stencil isotropy with four shells
  - E12 bcc/fcc quartic isotropy
  - E13 orientation-averaged contact
  - E14 relaxed loop contact as an inverse-separation contact
  - E15 return path alone giving the large-body contact
  - E16 finite-box roundness
- Nulls N1–N4 each have at least 3 successors run to an exact earn or kill. Open items: 0.
- Hygiene: the automated scan (hygiene_scan.py, banned list encoded in the script) covers this file, the verifier, the log, the pre-seal and the seal.
