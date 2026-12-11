# Lattice emergence test (t112u) — 2026-12-11

Question (t112u, sole question): does stacking oriented, bound transfers produce a persistent displacement
field that later transfers must move through (DERIVED), or must that field be inserted as a third thing
underneath them (SUPPLIED / bolt-on)?

Pre-seal: `/workspace/egt_audit/lattice_emergence_2026-12-11/PRE_SEAL.md` (written before any code; criteria C1–C3
and predictions fixed there). Script `lattice_test.py`, log `lattice_test.log` in the same folder.
Exact arithmetic only (sympy + fractions.Fraction, zero floats): **372,170 checks, 0 failures, 0 open items.**
Unit vectors are exact rational points on the unit sphere (41, by inverse stereographic map); rotations are exact
rational SO(3) matrices (12, from integer quaternions; orthogonality and det = +1 checked).

## Answer

**Split verdict.**
- **DERIVED:** a *static, polar, reversal-even* directional feel (the shifted pair's first moment Δ·r·û and the
  field it sources through the binder's charge-separation kernel), and *simultaneous* directional coupling between
  running transfers written directly from (û1, û2, R) — no medium needed.
- **SUPPLIED (bolt-on):** the lattice as a third thing — an independent displacement variable u(x) at points
  between the hands that persists after a transfer finishes, and any *magnetic-type* (axial, reversal-odd,
  surviving a closed quantity loop) persistent record. P1–P4 contain no state slot that can hold it.

The magnetic feel is therefore **not derived** from stacking oriented transfers. The handed quantity it would need
(the loop moment M) **is** computable from the history, but it is not a function of the state P1–P4 leave behind.

## Labels for the inputs
- **SUPPLIED** P1 transfer, P2 non-resetting stacking, P3 binder (simultaneity; charge-separation interaction),
  P4 orientation freedom (landing at r·û, |û| = 1) — all from t112u.
- **SUPPLIED** S5 reading of P4 used where needed: RL (re-landing: the receiving hand lands at x_origin + r·û)
  and FX (fixed hands: û is the current pair axis). Both are tested; no result depends on picking one unless stated.
- **SUPPLIED** S6 a distance kernel K(d) for P3, kept generic; K = 1/d used only as a named test kernel (borrowed
  charge law, labeled). A rational kernel 1/(1+d²) is used only where the claim holds for every kernel (slaving).
- **SUPPLIED** S7 parcel-path loop moment M = ½ Σ Δ_j (a_j × b_j) (a_j origin point, b_j landing point) as the
  test statistic for "handed/magnetic-type". Its use as a test is a definition, not a physics claim.

## Branch 1 — single pair, P1 + P2 + P4, no binder
- **D1 DERIVED.** After any k oriented transfers, (q_L, q_R, E_L, E_R) has zero dependence on û_1…û_k:
  symbolic ∂/∂(û components) = 0 for all 8 direction patterns at k = 3 (288 checks); and identical under
  û_j → R·û_j for 28,648 legal stacks (k = 1…3, 4 starts incl. (3/2, 8), (0, 1)) × 6 rotations.
- **D2 DERIVED.** P(k) = Σ s_jΔ_j r_j û_j is rotation-covariant (P → R·P, same cases): a well-defined history summary.
- **D3 DERIVED.** Transfer k+1's legal set (0 < Δ ≤ q_origin) × (all û) and its scalar outcome are identical over all
  41 values of û_k (378 cases). Transfer k+1 does not feel û_k.
- **D4 DERIVED.** P(k) is not a state function: 1,640 history pairs end in the identical state
  (q_L, q_R, E_L, E_R, x_L, x_R) with different P (e.g. P = (−2,0,0) vs (−17/9, 4/9, 1/9)). Under RL the state keeps
  only the current pair vector x_R − x_L = r_k û_k; earlier û are overwritten.
- **Branch 1 result:** P1+P2+P4 give P(k) no dynamical effect on transfer k+1. Feeling an earlier direction needs a
  supplied coupling rule.

## Branch 2 — simultaneous transfers with the binder, P1–P4
- **D5 DERIVED.** A binder that depends only on |R| between transfer centres is blind to direction:
  ∂f(|R|)/∂û1 = ∂f(|R|)/∂û2 = 0. û1 = ẑ, −ẑ, x̂ (û2 = ẑ, R = (1,2,2), |R| = 3) give the same f but invariants
  (1,2,2,0), (−1,−2,2,0), (0,1,2,−2).
- **D6 DERIVED (math), complete set SUPPLIED as theorem.** {û1·û2, û1·R, û2·R, det(û1,û2,R)} are invariant under all
  12 rotations (19,600 exact checks); det flips sign under reflection. Identities checked symbolically:
  û2×(û1×R) = û1(û2·R) − R(û1·û2); û2·(û1×R) = −det(û1,û2,R); |û1×R|² = |R|² − (û1·R)² for |û1| = 1. That these
  four generate *all* rotation invariants of three vectors is the First Fundamental Theorem of invariant theory for
  SO(3) — SUPPLIED (standard result, not re-proved here).
- **D7 DERIVED (from P3 read endpoint-to-endpoint).** Treat each transfer as −Δ at the origin point and +Δ at the
  landing point, and let P3 act charge-to-charge through any distance kernel K. The pair interaction
  W = Σ s_a s_b Δ1Δ2 K(|x_a − y_b|) depends on û through endpoint positions. Example (transfer 2 at (3,0,0) along ẑ):
  W(+ẑ) = 2K(3) − 2K(√10); W(−ẑ) = K(3) − 2K(√10) + K(√13); W(ŷ) = K(3) − 2K(√10) + K(√11). With K = 1/d these are
  2/3 − √10/5, 1/3 − √10/5 + √13/13, 1/3 − √10/5 + √11/11 — pairwise distinct (exact minimal polynomials).
  **A distance-only kernel between charges gives a directional kernel between transfers.**
- **D8 DERIVED (K = 1/d SUPPLIED).** At large separation |R| the leading term of W is
  Δ1Δ2 r1 r2 [û1·û2 − 3(û1·R̂)(û2·R̂)] / |R|³ (terms in |R|⁰, |R|⁻¹, |R|⁻² vanish), exact on 3 rational configurations.
  It is built only from the D6 invariants. No time, no c, no velocity.
- **D9 DERIVED.** Kernels built from the move vectors d_i = Δ_i r_i û_i (d1·d2, d2×(d1×R)) flip sign when either move
  is reversed (before/after swap) and are even when both are reversed (800 checks). This is the magnetic-type
  (reversal-odd) form. **SUPPLIED if wanted:** P3 as stated ("charge-separation") couples charges, not moves, so this
  kernel is not contained in P3. It couples transfer to transfer directly and needs no lattice.
- **Branch 2 result:** directional feel between *simultaneous* transfers can be written from (û1, û2, R) if and only if
  the binder's kernel is not centre-distance-only. Electric-type (reversal-even) follows from P3 read endpoint-to-
  endpoint (D7). Magnetic-type (reversal-odd) needs a supplied move–move kernel (D9). Neither needs a lattice.

## Branch 3 — persistence across sequential transfers (decisive test)
**(3a) Pure simultaneous binder.**
- **D10 DERIVED.** Once transfer 1 is complete, only transfer 2 is running, so the simultaneous move–move sum is empty
  and equals 0 (100 cases; while both run it is nonzero in 98, and zero only for perpendicular pairs). Any move–move
  (magnetic-type) coupling to a finished transfer is 0 unless something persists.

**(3b) Persistence inside the non-resetting hands.**
- **D11 DERIVED.** The shift in the first moment Σ q·x (after − before) equals Δ·r·û exactly (451 cases): a standing
  shifted pair carries a polar direction.
- **D12 DERIVED (K = 1/d SUPPLIED).** Standing pair 1/2 at 0, 7/2 at 2ẑ: φ(+5ẑ) = 19/15, φ(−5ẑ) = 3/5,
  φ(5x̂) = 1/10 + 7√29/58, all distinct, so later transfers feel the direction through P3. The field rotates with the
  pair (exact at rotated probes, all 12 rotations). This is static electric-type (gradient) feel.
- **D13 DERIVED.** With fixed hands, every closed quantity loop (k = 2…4, 513 loops) returns (q_L, q_R), positions and
  first moment exactly. Symbolically M = ½(x_L × x_R)·X, where X is net transport, so M = 0 on every closed loop.
  No static hand state survives a closed loop, and no handed moment is ever made.
- **D14 DERIVED.** Under re-landing, three closed quantity loops (Δ = 1, r = 1, û sequences: square,
  back-and-forth, mirrored square) end in the **identical** state (2,2,2,2; x_L = 0, x_R = ŷ) with M = +ẑ, 0, −ẑ
  (units Δ·r²). Across 144 rotated ± pairs: same final state, opposite M, M → R·M, M unchanged under x → −x (axial).
  **M is axial and reversal-odd, but it is not a function of state.**
- **D15 DERIVED.** Any field computed from hand state alone takes equal values on those +ẑ/0/−ẑ histories at all 125
  probes. A hand-slaved field cannot carry the magnetic-type record.
- **Answer to the critical distinction:** the standing dipole gives only static, polar, reversal-even feel. It is not
  transverse/handed, and nothing in the hand state survives a closed loop as a handed record.

**(3c) Persistent displacement field in intervening space.**
- **D16 DERIVED.** P1–P4 state = 2 hands × (q, E, x ∈ ℝ³) = 10 numbers per bound pair (10N for N pairs). The update
  map takes (state, transfer) only. No variable is indexed by points x outside the hands.
- **D17 DERIVED.** Fields built from hand state are slaved: histories that differ in earlier û but share a hand state
  give the identical field everywhere (1,260 probe checks). They hold zero independent degrees of freedom.
- **D18 DERIVED (conditional on supplied rules).** Adding u(x) with a write rule (u += Δ r û) and a read rule
  (deflection ∝ d₂ × u) makes 90/90 same-hand-state history pairs deflect transfer 2 differently. u adds degrees of
  freedom that P1–P4 do not have; the extension is not a restatement.
- **D19 DERIVED (presence and placement of the stack SUPPLIED).** A dense stack of M = 60 standing pairs makes a
  background that changes under û → −û at 25/25 probes. It is directional and static, slaved to 600 hand numbers, and
  restored exactly when each pair runs a closed loop. A running simultaneous stack couples move to move only while it
  runs (D10).
- **What the dense stack can give:** a standing multi-dipole background (electric-type), and loop coupling only while
  simultaneous. **What it cannot give:** a persistent handed displacement in the empty region between two isolated
  hands after a single transfer finishes. P1–P4 have no variable there (D16), and D14–D15 rule out a hand-slaved
  substitute.

## Branch 4 — verdict and minimal missing-axiom ledger
**Verdict:** the lattice is **SUPPLIED (bolt-on)**. It does not emerge from stacking oriented, bound transfers.
- **Emerges (DERIVED):** the polar direction of a standing shifted pair (D11); its static directional field through
  P3 (D7, D12; kernel shape supplied); simultaneous directional invariants {û1·û2, û1·R̂, û2·R̂, det} (D6, D8); and the
  handed loop moment M as a history functional (D14).
- **Does not emerge (needs SUPPLIED):** an intervening-space field u(x), and any persistent magnetic-type (axial,
  reversal-odd, surviving a closed quantity loop) record.
- **EJECTED candidate mechanisms:** (i) "P(k) remembered by the hands": ejected by D4 and D3. (ii) "Standing dipole =
  magnetic feel": ejected by D13 and D14, because it is reversal-even and polar, while magnetic-type is reversal-odd
  and axial. (iii) "Simultaneous binder carries a finished transfer's direction forward": ejected by D10.
  (iv) "Dense stack = lattice": ejected as a derivation of the *intervening* lattice by D16, D17 and D19, since it
  reduces to more hands, all slaved.

**Minimal missing postulates for a genuine persistent lattice (all SUPPLIED if adopted):**
- **L1 Carrier:** a state variable u at points between hands, which adds degrees of freedom beyond the 10N hand numbers.
- **L2 Write rule:** each transfer changes u by an oriented amount. To be magnetic-type, the change must be axial
  and reversal-odd, e.g. built from M (u ∝ Σ Δ a × b).
- **L3 Read rule:** later transfers couple to u, e.g. through d_{k+1} × u.
- **L4 Persistence:** u is not reset when a transfer completes (P2 extended from hands to u).

A cheaper alternative that adds no space field is L1′: extend the hand state with an oriented memory (per-hand M or
P), plus L3 and L4. This is still SUPPLIED. It is memory in the hands, not a derived lattice.

## Hygiene
- No time factor, no c and no velocity dimension appears in any final expression. "Reversal" means a before/after
  swap of moves.
- None of λ, δ, α, 1/137, r = 2.5, the circular quadratic or secrets appears.
- "Sphere" appears only as P4's supplied wording.
- Prior files and commits are unchanged.

## Label tally
- **DERIVED:** 19 (D1–D19).
- **SUPPLIED:** 7 (P1–P4, S5 reading, S6 kernel, S7 loop statistic), plus the FFT theorem cited in D6, the dense-stack
  placement in D19, and L1–L4 / L1′ as the ledger of bolt-ons.
- **ASSERTED:** 0.
- **EJECTED:** 4 candidate mechanisms.
- **Open items:** 0.
