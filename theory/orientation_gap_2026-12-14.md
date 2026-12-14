# Magnetic Orientation Gap (t121u, Branch 2)

Collective EGT / Two Rocks framework record. Local only, nothing pushed.
Pre-seal: orientation_gap_2026-12-14/PRE_SEAL.md, sealed 2026-12-14 06:06:37 EST, sha256 77740d9ed73fefb430b13ba5d2868b95b604789a33374c8e1243464cb6ddcec8.
Verifier: orientation_gap_check.py (sympy + Fraction + integers, exact rationals only), log run.log: **442,565 exact checks, 0 failures**.
Baselines: two-beat cycle (7ab2309), cylinder + axial oscillation (00f50b0), fractional transfer (90c1818), all-scales (5a6cfb5, 34b0352), ring propagation (1befcf2), lattice emergence (5c8c3fd).

## Formal object
t = transfer displacement step, a = receiving hand's own displacement step, s = separation vector (separation count n = |s|^2 on the SUPPLIED lattice), sigma = polarity bit.
Orientation = the angular relation of t to a (and to s). Reversal = t -> -t with everything else fixed.
"Motion" is a displacement count per beat; no rate enters anywhere.
The part of the pair-pair interaction that needs BOTH hands to move is fixed by inclusion-exclusion (D7):
M(t,a,s) = g(s+a-t) - g(s-t) - g(s+a) + g(s), with g the SUPPLIED falloff (S3).

## Verdict
| item | result | label |
|---|---|---|
| (a) orientation coupling | An orientation-dependent coupling EMERGES from transfer + two-beat + falloff: O = (1/4) sum over eps,eta of eps*eta*g(s + eta*a - eps*t). It is exactly -1/4 of the static electric dipole-dipole energy of the two transfer dipoles (D11). A magnetic coupling distinct from the electric one does NOT emerge; it needs the independent shift coefficient K1 (S4). Closed loops of the derived coupling sum to exactly 0 (D30). | emergent form DERIVED (given S1-S3); separated magnetic term SUPPLIED |
| (b) reversal-odd | YES with polarity read as charge sign (S2): beat- and phase-averaged coupling flips exactly under t -> -t, flips under sigma flip, is unchanged under both (24,144 configurations x 2 falloffs, all orders, no phase lock needed). Polarity-blind weighting: the phase average is (1/4) D2_t D2_a g, reversal-EVEN; the odd part survives only with a SUPPLIED relative-beat lock (S5). Reversal-oddness is not unique to magnetism here: the electric dipole term carries it too. | DERIVED given S2; otherwise SUPPLIED (S5) |
| (iii) chirality | NOT forced. The derived bilinear is exactly symmetric in t <-> a (no t x a part), mirror invariant, and the double-cross force a x (t x s) is handedness-free. A force perpendicular to both t and a must be h(s) t x a with h a pseudoscalar: lowest degree 9 (Oh), 5 (D4h), 4 (C4v); degree 0 only in chiral groups. Lattice degree-9 sign sums to 0 on every shell. | handedness SUPPLIED (S8) wherever needed; unobservability in double-cross DERIVED |

**Key tension resolved (D3, D9):** two-beat evenness kills odd TOTAL degree; inversion -I (in G48 and G16) kills every (p,q) with p+q odd. A reversal-odd coupling therefore must be odd in t AND odd in a (bilinear type): odd under one reversal, even overall. It survives the two-beat cancellation exactly when the polarity bit multiplies the direction (J = sigma*t is invariant under the joint flip).

## O0 formalize (exact character averaging, Molien recursion)
- D1 DERIVED: single-vector invariant counts, degree 0..4: G48 [1,0,1,0,2], G16 [1,0,2,0,4], G8 [1,1,2,2,4] (cross-check vs t117u D29 and t118u: match). C4 [1,1,2,2,5].
- D2 DERIVED: bidegree (p,q) counts in (t,a), 1 <= p+q <= 4 (star = reversal-odd, p odd):
  - G48: (0,2)1 (1,1)1* (2,0)1 (0,4)2 (1,3)2* (2,2)3 (3,1)2* (4,0)2; all odd-total entries 0.
  - G16: (0,2)2 (1,1)2* (2,0)2 (0,4)4 (1,3)5* (2,2)7 (3,1)5* (4,0)4; all odd-total entries 0.
  - G8: (0,1)1 (1,0)1* (0,2)2 (1,1)2* (2,0)2 (0,3)2 (1,2)3* (2,1)3 (3,0)2* (0,4)4 (1,3)5* (2,2)7 (3,1)5* (4,0)4.
  - Reversal-odd / reversal-even totals: G48 5/9, G16 12/19, G8 18/25. Reversal-odd forms are symmetry-ALLOWED in every group; the lowest is t.a (G48); G8 alone adds t_z (degree (1,0)).
- D3 DERIVED: -I in G48, G16 forces p+q even (explicit zero entries), so a reversal-odd coupling is bilinear-type.
- D4 DERIVED: pseudoscalar (det-twisted) bilinear counts: G48 0, G16 0, G8 1 ((t x a)_z), O24 1, D4 2, C4 3.
- D5 DERIVED: lowest pseudoscalar degree in s alone: G48 9 (h9 = xyz(x^2-y^2)(y^2-z^2)(z^2-x^2)), G16 5 (xyz(x^2-y^2)), G8 4 (xy(x^2-y^2)); chiral groups 0. All three verified explicitly.
- D6 DERIVED: vector-valued force maps of degree (1,1,1) in (t,a,s), (polar, axial-twisted): G48 (4,0), G16 (11,0), G8 (11,10).

## O1 two-beat + polarity inversion
Beat k: t_k = (-1)^k t (alternation D6 of t117u), receiver a_k = (-1)^(k+phi) a, sigma_k = (-1)^k sigma_0; phi = relative beat phase.
- D7 DERIVED: inclusion-exclusion split of the interaction change into static, source-only, receiver-only, and both-move M (exact).
- D8 DERIVED (polarity-blind weighting): flipping t equals flipping the relative phase, exactly; the phase average is (1/4) D2_t D2_a g, exactly reversal-even. **Null N1: polarity-blind two-beat gives no lock-free reversal-odd coupling (E1).**
- D9 DERIVED (S2 weighting): sign table, exact on every configuration:

| operation | coupling |
|---|---|
| t -> -t | -C |
| sigma_A -> -sigma_A | -C |
| both | +C |

  and the S2 coupling is independent of the relative phase (split check exact).
- D10 DERIVED: odd part closed form O = (1/4)[g(s+a-t) - g(s-a-t) - g(s+a+t) + g(s-a+t)]; O(t,a) = O(a,t) exactly: antisymmetric part identically 0.
- D11 DERIVED: O = -(1/4) x (static energy of dipole +1 at -t, -1 at +t against +1 at s+a, -1 at s-a). Exact identity on all configurations.
- D12 DERIVED: one uncentered beat carries an antisymmetric artifact (8,652 of 24,144 configurations per falloff); the two-beat average removes it exactly.
- D13 DERIVED (falloff): on axis s = n e_x, |O| and |O|/g fall strictly for n = 3..60. Leading n^(2k+2) O: g = 1/R gives xx -6, yy 2, xy 0 (ratio 3:-1); g = 1/R^2 gives -20, 4, 0 (5:-1). Continuum: t.H.a = 2k R^(-k-1)[2(k+1)(t.s)(a.s)/R - t.a] for falloff R^(-k), Hessian symmetric (symbolic). The canon 1/d falloff (k = 1/2) gives 3:-1, the electric (1,-3) dipole pattern of t117u D14.
- D14 DERIVED: orientation shift: same separation, different (t,a) orientations give -6, 2, 0 (three distinct values).
- D15 DERIVED: O is invariant under the sampled improper elements (mirror images give equal values) -> no handedness selected.
- Successors of N1:
  - successor 1: fixed relative phase (lock) -> reversal-odd part survives; needs S5 (binder, untested canon). SUPPLIED.
  - successor 2: polarity as charge sign (S2) -> earned exactly, phase-free (D9). DERIVED given S2.
  - successor 3: separate the earned term from electric -> identical to the electric dipole energy (D11). E2 EJECTED as a magnetic term; matches the all-scales hinge (K1 = K0' gives the electric pattern).
  - successor 4: independent K1 (canon S4) -> magnetic separation (all-scales D17, two loops 64/5). SUPPLIED.

## O2 cylinder / oscillation axis
- D16 DERIVED: forced alternation maps any one-sided offset pattern 0..A to a z-mirror-symmetric set; z moments of degree 1,3,5,7 vanish exactly for A = 1..6; one-sided mean A(A+1)/2 survives only without alternation. G8 lifts to G16. **Null N2: one-sidedness is not derived (E3).** Successors:
  - D17 DERIVED / E4: Reading F forward-minus-return drift contracts by exactly (1-f)^2 per cycle (f = 1/7, 1/3, 1/2, 2/3; 3 starts; 40 cycles), total drift finite d_0(1-r^N)/(1-r), zero at the attractor Q/(2-f), sign set by initial occupancy. Transient, not a standing axis: EJECTED.
  - D18 DERIVED / E5: half-step lattice Z^2 x (Z+1/2): first and third z moments vanish on all 121 shells j <= 120. EJECTED as a z-odd source.
  - D19 DERIVED / E6: unequal fractions (S9): forward = return at the two-cycle attractor (symbolic). EJECTED.
  - D20 DERIVED with S6: a supplied one-sided pattern gives G8 and the reversal-odd invariant t_z (degree (1,0)); z-odd coupling earned only with S6. SUPPLIED.

## O3 cross product and chirality
- D21 DERIVED: a force linear in t and a, perpendicular to both identically, has a 1-parameter solution space: F = h t x a (exact solve of 27 unknowns). Polar F needs pseudoscalar h (D5). **Null N3: no derived antisymmetric bilinear and no forced handedness.** Successors:
  - D22 DERIVED / E8: h9 is nonzero at (1,2,3) but sums to 0 on all 55 shells n <= 64: chamber signs cancel, no net handedness. EJECTED.
  - D23 DERIVED / E7: the derived force -grad(t.H.a) is not perpendicular to t (exact counterexample). EJECTED.
  - D24 DERIVED / E9: the Grassmann pair form R^(-k-1)[t(a.s) - s(t.a)] has nonzero curl, so no scalar interaction yields it. EJECTED as derived.
  - D25 DERIVED: a x (t x s) = t(a.s) - s(t.a) and is unchanged when both crosses use the opposite hand; a single cross flips. The axial intermediate is a convention; the observable force is chirality-free.
  - D26 DERIVED / E10: sigma is spatially inert: sigma (t x a).s is not G48-invariant; (t x a).s is det-twisted. Polarity cannot supply handedness. EJECTED.
  - D27 DERIVED / E11: lattice shifts commute (beat ordering), so no ordering-born antisymmetry. EJECTED.
  - D28 DERIVED: (t x a)_z is invariant under C4 but not C4v: a circulation sense about the oscillation axis is a SUPPLIED chirality (S8).
  - E12 EJECTED: the single-beat uncentered antisymmetric artifact (D12) as a t x a coupling; it is removed by the beat average.

## O4 rest vs cycling
- D29 DERIVED: any increment-built coupling is exactly 0 when either increment is 0 (rest).
- D30 DERIVED: two closed side-2 loops of derived couplings (heights 1..5, offsets 0..2, both falloffs): total exactly 0; every vertex charge cancels. The derived coupling gives no loop-loop magnetism.
- D31 DERIVED: O is a static dipole energy (D11), so it persists after stopping; it is not a cycling-only field. **Null N4: no static magnet analog (E13), and the derived coupling is not the cycling-only cross field (E14).** Successors:
  - successor 1: cycling-only increment coupling with coefficient re-evaluated from g (K1 = K0') -> reduces to O again (electric). EJECTED (E14).
  - successor 2: persistent circulation with zero cycling -> increments 0 -> coupling 0 (D29). EJECTED (E13).
  - successor 3: sustained circulation needs self-triggering (not derived, t117u) -> SUPPLIED (S10); with S4 K1 the canon 64/5 loop result applies.

## Labels
SUPPLIED: S1 cubic lattice Oh (co-primitive canon); S2 polarity read as charge sign; S3 falloff family g = R^(-k) ("falls with distance" fixes only monotonicity); S4 independent shift coefficient K1; S5 relative beat lock (binder, untested); S6 one-sided offset pattern; S7 half-step offset; S8 handedness / circulation sense; S9 unequal fractions; S10 self-triggering.
EJECTED: E1 lock-free reversal-odd coupling from polarity-blind two-beat; E2 derived coupling as a separate magnetic term; E3 one-sidedness from alternation; E4 fractional drift as a standing axis; E5 half-step offset as z-odd source; E6 unequal-fraction net drift; E7 perpendicular force from the derived interaction; E8 lattice chamber sign as net chirality; E9 Grassmann form from a scalar interaction; E10 polarity as pseudoscalar; E11 beat-ordering antisymmetry; E12 single-beat artifact as t x a coupling; E13 static magnet without cycling; E14 derived loop-loop / cycling-only magnetic coupling.
**Tally: 31 DERIVED, 10 SUPPLIED, 0 ASSERTED, 14 EJECTED. Open items: 0.** Nulls N1-N4 each ran 3 or more successors to an exact earn or kill.

## SUPPLIED -> DERIVED shifts
- Reversal-odd orientation coupling: SUPPLIED (ring propagation K1-K4, all-scales K1) -> DERIVED given S2, exact, phase-free, but only as the electric dipole term (D9, D11).
- Survival of a direction-odd term through two-beat evenness: new DERIVED (D3, D9).
- Chirality-free observable force (double cross): new DERIVED (D25).
- Not moved: separated magnetic coefficient K1, one-sidedness, handedness, relative beat lock, self-triggering (all stay SUPPLIED).
