# Flipped burden-of-proof re-run: gravity-EM seam and contact slot (t135u, 2026-12-17)

Seal: predictions sealed in PRESEAL.md (2026-12-17 06:41:51 EST, sha256 70c16730e0d2c34006b081aa92ae1bd56f004f5afd3a67ea0b3d785aa50a4371) before any repo file was read or any code was run. Check script: flipped_burden_check.py (Fraction + sympy, no floats), run.log: 31,301 exact checks, 0 failures, 3 s.

Rule (t135u): an external theory's postulates are not ground truth. Each is stripped to its irreducible core, then rebuilt parameter-free from the floor (two hands, emptying merge, base postulates B1 to B6 of theory/layered_rebuild_2026-12-17.md). A core that cannot be rebuilt without a free parameter is a gap in the external theory.

Labels: DERIVED; SUPPLIED (BASE POSTULATE) for B1 to B6; SUPPLIED (INTERNAL EXTRA) for a rule the EGT mechanism itself needs; EXTERNAL POSTULATE UN-REBUILT; EJECTED only for statements false on the floor itself. No ASSERTED.

Conservative reading (one line): the strict merge plus B1 to B6 is the floor; a core counts as rebuilt only with zero free parameters; an EGT target number that does not derive stays SUPPLIED (INTERNAL EXTRA) and is never moved to the external column.

Honesty line (both ways): the flip moves labels, not results. No number below changed. The floor still does not produce 1/R, G, the attraction sign, the like-repel rule or the proton hierarchy; the external theory carries each of these as an input fitted to measurement, and under t135u that input is recorded as the external theory's free parameter.

File name: the brief names this file both flipped_burden_seam and flipped_burden; the protocol section's name (flipped_burden_2026-12-17.md) is used.

## 1. Stripped external cores and verdicts

### Standard gravity
- G-ext1 (3D Euclidean continuum, potential 1/R). Core free inputs: dimension 3 (integer choice), continuum, Euclidean metric, linear local Poisson law. Floor gives: tree potential 2^−k by depth (layered D9, re-checked by Kirchhoff, depth 1 to 10) and chain potential L − k (address seam D13, re-checked L = 2 to 29). Rebuild attempts: (1) reading tree level size 2^k as R^1, R^(d−1) (shell) or R^d (volume), d = 1 to 6, against the Newton exponent d − 2: exactly one pair is consistent, (linear, d = 3) (F4); shell and volume readings fail for every d (sympy solve returns nothing). (2) chain potential: linear, killed. (3) forest histories never contain a 4-cycle, so no Z^3 cell (re-checked, 3,038 strict histories, N = 2 to 5). Verdict: EXTERNAL POSTULATE UN-REBUILT (needs the dimension and the linear reading, two choices).
- G-ext2 (Newton constant). Core: one dimensionful constant, count units E·L·Q^−2. Floor quantities are pure numbers (C(0) = 1, peak of |C|^2 at r = 5/2 with value 36e^(−5/3), node counts, 2^−k, phase order 8): dimension vector (0, 0, 0) against (1, 1, −2). Three attempts killed (unit coupling, peak value, node counts). Verdict: EXTERNAL POSTULATE UN-REBUILT.
- G-ext3 (universal attraction sign). Core: one discrete sign choice. Floor: both sign maps +Y⊗Y and −Y⊗Y (Y the y-type Pauli operator) are Hermitian, conserve total charge and keep B3 (2 of 2 legal, F6); Re C alternates sign in bands of 4 (r = 0 to 39); |C|^2 and identical-body products are non-negative (address seam D18), which fixes non-cancellation, not attraction. Verdict: EXTERNAL POSTULATE UN-REBUILT.
- G-ext4 (inertial mass equals gravitational mass). Core: universality of the ratio (body independence) plus a normalization. Floor: conserved per-hand readings f with f(a) + f(b) = f(a + b) + f(0) on 0 to 40 have nullity exactly 2, so f = k·q + g0 (F3, 861 constraint rows, exact rank); with the empty hand read as 0, any two such readings have one body-independent ratio (25 slope pairs, q = 1 to 40). Verdict: core DERIVED. The value 1 is a normalization that folds into G-ext2; it is not a separate parameter.
- G-ext5 (two-proton hierarchy near 10^−36). Core: a dimensionless ratio of four measured external constants (G, proton mass, Coulomb constant, unit charge). Floor: unit weights give EM count over mass count q^2/N^2 at most 1 (n = 1 to 12; address seam D17 re-checked on 15,240 sign-vector checks), so raw counts order the two the other way; tree weights give a size-blind 1/4 (re-checked on 4,225 shape pairs); 2^−L reaches the window [10^−37, 10^−35] only at L = 117 to 122, and no selected integer (2, 3, 4, 6, 8, 12) is in that range; B4 magnitudes at selected r stay above 10^−35 (bound e^8 < 3^8). Verdict: EXTERNAL POSTULATE UN-REBUILT.

### Standard EM
- E-ext1 (two-sign conserved charge, like-repel). Core parts: (a) charge comes in equal and opposite units and is conserved; (b) the like-repel sign rule; (e0) the size of the unit charge.
  - (a) DERIVED (F1, NEW): the conserved charge operator Y has spectrum exactly {+1, −1} with trace 0 (forced by B1 dimension 2); every B2 rotation commutes with Y; the two sharp states are carried to themselves up to a phase by every B2 rotation (symbolic in the angle), so a sharp unit keeps its sign; n composed units have total spectrum {−n, −n + 2, ..., n} with binomial multiplicities (n = 1 to 4). Equal magnitude of the two signs carries no free parameter. Composition uses tensor composition (layered X10, SUPPLIED (INTERNAL EXTRA)); the single-unit result needs only B1, B2.
  - (b) EXTERNAL POSTULATE UN-REBUILT: same two-legal-sign-maps result as G-ext3.
  - (e0) folds into E-ext2.
- E-ext2 (Coulomb constant, magnetic K1). Core: dimensionful constants. Same dimension argument as G-ext2 (three attempts killed). Verdict: EXTERNAL POSTULATE UN-REBUILT.
- E-ext3 (R^−3 dipole tensor, spatial handedness). Core: dimension 3, rotation group of that dimension, one orientation choice. Floor and exact check (F5): for the d-dimensional potential R^−(d−2), the dipole Hessian is (d − 2)R^−d (d·n_i·n_j − I_ij), I the identity, for d = 3, 4, 5 (every component, sympy); the angular coefficient equals d, so the familiar form is the d = 3 member and d is an input. The B2 family is closed under reflection (X R(θ) X = R(−θ)) with det 1, so no spatial handedness is selected. Verdict: EXTERNAL POSTULATE UN-REBUILT (angular form DERIVED once d is given, as in oriented binder 30cfd5b).
- E-ext4 (Faraday response magnitude, Lenz sign). Core: one dimensionful response coefficient plus one sign.
  - Lenz sign DERIVED (F2, NEW form): the tree kernel 2^−d (the same weight as address seam D15) is positive definite on the leaves of every full binary tree shape with up to 7 leaves (197 shapes, exact elimination). For every pair of disjoint oriented leaf sets on trees with up to 4 leaves, L1·L2 > M^2; whenever M is nonzero the flux-holding response −M/L2 opposes the source change and sits lower in the quadratic count energy than the aiding response (6,760 checks). The oriented binder needed a Z^3 box for this; on the floor tree it needs none.
  - Response magnitude: EXTERNAL POSTULATE UN-REBUILT (dimensionful).
- E-ext5 (linear superposition and dispersion). Core: linearity, exact linear dispersion in a continuum, one dimensionful propagation constant.
  - Superposition and two-way waves DERIVED (carried, layered D15): chain characteristic polynomial equals U_n(x/2) for n = 1 to 20; the Cayley step is exactly unitary and linear (n = 4).
  - Exact linear continuum dispersion and the dimensionful propagation constant: EXTERNAL POSTULATE UN-REBUILT. The lattice dispersion 2cos(k) has nonzero curvature at k = 0 (F8), so exact linearity is the continuum's assumption.

Verdict count over the 10 external postulates (13 entries after splitting): 4 cores DERIVED (G-ext4 universality, E-ext1a, E-ext4 Lenz sign, E-ext5 superposition); 9 EXTERNAL POSTULATE UN-REBUILT (G-ext1, G-ext2, G-ext3, G-ext5, E-ext1b, E-ext2, E-ext3, E-ext4 magnitude, E-ext5 continuum dispersion).

## 2. The four-twelve slot (three readings)
Selected integers from closure plus B1 to B6 (address seam D19): {2, 3, 4, 6, 8, 12}, maximum 12.
- Reading 1, literal slot_412: not selected, above the maximum. Families: 2N − 2 at N = 207, 4N at N = 103; not 2N − 1, N(N−1)/2, p(N) for N below 60, a power of 2, 2^e − 1, a Catalan number, 12N, or a cross-polytope edge count. No family hits at a selected index. Source search: 412 appears in no theory file as a constant (repo hits are data values and line numbers only). Verdict: not derived; it is not any external theory's postulate, so it is not an external gap; as a candidate target it is SUPPLIED (INTERNAL EXTRA), unsourced.
  - EJECTED (new, internal): "slot_412 derives from closure plus B1 to B6". Broke at the selection step (maximum selected value 12). Successors: selected-set membership (killed); family at a selected index (killed); tree counts at B4-selected levels, 4 leaves, 7 nodes, 256 leaves, 511 nodes (killed); 2N − 2 and 4N families (membership only, index unselected).
- Reading 2, A_slot (the existing large-body contact slot): not selected; only family 2N − 2 at N = 202 (unchanged from address seam D21). A_slot is an EGT target number, not an external theory's postulate. Verdict: stays SUPPLIED (INTERNAL EXTRA) (address seam X11), and address seam E10 stays EJECTED. It is NOT moved to the external column.
- Reading 3, the pair {4, 12}: both members DERIVED (4 = commutation period of B4 couplings, layered D18; 12 = transactions of the minimal flag 2-sphere, address seam D6). Arithmetic record: 4/12 = 1/3 equals the B4 decay rate; no mechanism links them, so nothing is claimed from it. Reading 12 as the 3D contact (kissing) number needs dimension 3: EXTERNAL POSTULATE UN-REBUILT.

## 3. Before versus after: every claim of theory/address_seam_2026-12-17.md (482a27c)
Before: 21 DERIVED / 17 SUPPLIED (6 base B1 to B6, 11 extra X1 to X11) / 0 ASSERTED / 10 EJECTED.
- D1 to D21: DERIVED, stay DERIVED (21). Anchors re-checked here: D3 forest (3,038 histories), D10 reading order (156 sets), D12 fractional reverse, D13 chain, D15 1/4 (4,225 pairs), D16/D17/D18 (15,240 checks).
- B1 to B6: SUPPLIED (BASE POSTULATE), unchanged (6).
- X1 strict reading, X2 closure rule, X3 face rule, X5 pairwise counting, X10 r as merge count, X11 N_slot (A_slot): SUPPLIED (EXTRA) to SUPPLIED (INTERNAL EXTRA) (6). These are EGT-internal rules or targets.
- X6 per-unit sign (two species): SUPPLIED (EXTRA) to DERIVED (F1: spectrum {+1, −1} of the conserved charge, sharp signs stable under B2).
- X4 3D adjacency: to EXTERNAL POSTULATE UN-REBUILT (G-ext1, E-ext3).
- X7 sign-to-interaction map: to EXTERNAL POSTULATE UN-REBUILT (G-ext3, E-ext1b).
- X8 per-pair weight ratio (G versus Coulomb slot): to EXTERNAL POSTULATE UN-REBUILT (G-ext2, E-ext2).
- X9 measured two-proton ratio: to EXTERNAL POSTULATE UN-REBUILT (G-ext5).
- E6 1/R and 3D from reassignment: EJECTED to EXTERNAL POSTULATE UN-REBUILT (G-ext1). Internal content kept as D3, D13 (DERIVED).
- E7 repel and attract from one structure: EJECTED to EXTERNAL POSTULATE UN-REBUILT (sign rule). Internal content kept as D18.
- E8 Q1·Q2/R from counting effort: EJECTED to EXTERNAL POSTULATE UN-REBUILT (separation is the external continuum's variable). Internal content kept as D14.
- E9 derived gravity-to-EM ratio: EJECTED to EXTERNAL POSTULATE UN-REBUILT (G-ext5). Internal content kept as D17.
- Stay EJECTED (internal falsehoods on the floor, successors closed in 482a27c and anchors re-checked here):
  - E1 one completed merge traces a closed path (step 1: nonzero boundary; 4 successors).
  - E2 reassignment alone forces a return path (forest theorem; 3 successors).
  - E3 one transaction as a closed surface (binary transactions give 1-cells only; 3 successors).
  - E4 history-independent nontrivial metric from reassignment (discrete metric before moves, history graph after; 3 successors).
  - E5 free reading order under strict merges (one legal order per snapshot set; 3 successors).
  - E10 A_slot derived from closure plus B1 to B6 (maximum selected 12; 4 successors).

After (same 48 claims): 22 DERIVED / 6 SUPPLIED (BASE POSTULATE) / 6 SUPPLIED (INTERNAL EXTRA) / 8 EXTERNAL POSTULATE UN-REBUILT / 0 ASSERTED / 6 EJECTED.
Movement: DERIVED +1 (X6); SUPPLIED extra 11 to 6 (−5: four to external, one to derived); EJECTED 10 to 6 (−4, all to external); EXTERNAL 0 to 8.

## 4. This file's own new ledger
- DERIVED (10): F1 charge spectrum {+1, −1} and its stability (NEW); F2 tree-kernel positive definiteness and Lenz sign without Z^3 (NEW); F3 conserved-reading nullity 2 and mass-ratio universality; F4 only (linear, d = 3) reproduces the Newton exponent; F5 dipole angular coefficient equals d; F6 both sign maps legal; F7 hierarchy window needs depth 117 to 122, unselected; F8 Chebyshev waves, unitary linear step, curved lattice dispersion; F9 {4, 12} both selected; F10 A_slot and slot_412 sit only in free-index families.
- SUPPLIED (INTERNAL EXTRA) (2): A_slot (carried X11), slot_412 (unsourced candidate).
- EXTERNAL POSTULATE UN-REBUILT (9): as listed at the end of section 1.
- EJECTED (1): slot_412 derived from the floor.
- ASSERTED: 0. Open items: 0. Every failed rebuild ran at least 3 attempts (listed per item); every internal ejection has at least 3 closed successors.

## 5. What changed and what still breaks
NEW derivations not previously sealed: F1 (equal and opposite unit charges from B1, B2, so the two-species sign X6 is no longer supplied) and F2 (Lenz sign on the floor's own tree kernel, no Z^3).
Still breaks inside the EGT mechanism (stays EJECTED or SUPPLIED (INTERNAL EXTRA)): closed path per transaction, forced return, transaction as surface, history-free metric, free reading order under strict merges, A_slot and slot_412 selection, and the internal rules X1, X2, X3, X5, X10.
Recorded as external gaps under t135u: dimension 3 and the 1/R reading, G, Coulomb constant and K1, attraction and like-repel signs, the proton hierarchy, the Faraday magnitude, exact linear continuum dispersion.

## 6. Preseal score and hygiene
Held 12 (PR2, PR3, PR4, PR6, PR7, PR8, PR9, PR10, PR11, PR12, PR13, PR14). Partial 3: PR1 (verdict held; predicted the internal 1/R claim would stay EJECTED, it moved to external), PR5 (same for the ratio claim), PR15 (three listed ejections stay; the fourth, size-scaling cross count, was never an ejection, it is theorem D15). Missed 1: PR16 (predicted no new rebuild; F1 and F2 are new). Not predicted: F2 tree form of Lenz, F4 single consistent reading.
Hygiene scan (oriented_binder hygiene_scan.py): this file 0 hits; PRESEAL.md 0 hits.
