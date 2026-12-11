# Fractional-Transfer Model — EGT / Two Rocks (t114u)
Date: 2026-12-11. Local only, nothing pushed. Base commit 1befcf2.
Pre-seal: PRE_SEAL.md (sha256 d9505e40f31f1cbe8a6d6b5313a2e8986a5057ad66fade2a6c96f34e1a091146), written before any computation.
Verification: fractional_test.py → fractional_test.log. 222,221 exact checks (sympy + fractions.Fraction + Python ints), 0 failures, 0 floats, runs in about 5 s.

## Verdict
The fractional primitive DERIVES occupied hands at every step, exact Q and E_tot conservation, an origin-invariant density,
strict one-way gap contraction (a monotone ordering count), an irreversible energy shift on a closed quantity loop, and a
forward/return ring amplitude asymmetry. With a SUPPLIED firing schedule, two cycling return-leg pairs sustain a directional,
reversal-odd collision field for as long as they fire, with no memory-in-place rule.
The lattice is still NOT derived as a standing medium. When firing stops, the field clears (1D: exactly zero, theorem;
2D: decays inside the computed window), no static finite-support residue can exist (theorem), and a probe ring superposes
without scattering. The remaining SUPPLIED items are: F1 firing/recurrence rule, F2 persistence after shut-off, F3 scattering/read rule.

## Primitive (SUPPLIED, t114u)
State (q_A, q_B, E_A, E_B), q_A>0, q_B>0, u_A=E_A/q_A, u_B=E_B/q_B, gap g=u_B−u_A. A transfer moves q=f·q_A with 0<f<1.
The t114u text says "0<q≤total, leaving a nonzero remainder in A". The nonzero-remainder clause excludes q=q_A, so f<1 strictly.
Carried energy ΔE=q·u_A. Q and E_tot are conserved. No empty hand, reset, or memory-in-place.

## Stage 1 — single fractional transfer (all DERIVED, symbolic + 3,000 random rational states)
- D1: ΔQ=0, ΔE_tot=0, q_A'=(1−f)q_A>0, q_B'=q_B+q>0.
- D2: u_A'=u_A (the origin density is invariant).
- D3: u_B'=(q_B u_B+q u_A)/(q_B+q), a strict convex combination.
- D4: g'=[q_B/(q_B+q)]·g with 0<q_B/(q_B+q)<1. The only change is in the receiving hand, which is an intrinsic origin/receiver mark whenever g≠0. Null case g=0: densities stay equal and only (q_A,q_B) shift.
- D5 Round trip A→B by q, then B→A by the same q: (q_A,q_B) return exactly, but energy does not when g≠0.
  ΔE_loop (net into A) = q·g·q_B/(q_B+q). g(2)/g(0) = (1−f)·q_B/(q_B+f q_A).
- D6: ΔE_fwd−ΔE_ret = q u_A − q u_B' = −q·g·q_B/(q_B+q) = −ΔE_loop.
  Record correction: the brief's "+q·g·q_B/(q_B+q)" has the wrong sign. The magnitude matches, and the result is positive exactly when u_A>u_B.
- D7 Contrast with whole moves: at f=1, A empties (q_A'=0, so u_A' is undefined) and the round trip gives g(2)=0 (full equalization in one loop). Fractional moves keep a factor (1−f)>0.

## Stage 2 — non-resetting stacking (DERIVED; 1,500 random 25-step mixed sequences + 400 one-way + 300 alternating)
- D8: q_A(k)>0 and q_B(k)>0 for all k, so an empty-hand forced reversal never occurs.
  g(k)=g(0)·∏_j q_recv(j−1)/(q_recv(j−1)+q_j). Every factor lies in (0,1), the sign of g never flips, and g≠0 at every finite k when g(0)≠0.
  Within a same-direction run the product telescopes because q_recv+q_j = q_recv(j): g(k)=g(0)·q_recv(0)/q_recv(k).
- D9 One-way, fixed f: q_A(k)=(1−f)^k q_A(0), which never reaches 0 at finite k. u_A(k)=u_A(0) stays pinned.
  g(k)=g(0)·q_B(0)/q_B(k) → (q_B(0)/Q)·g(0) ≠ 0, so one-way stacking never equalizes.
- D10 Alternating, fixed f:
  - The quantity attractor is Q/(2−f) ↔ (1−f)Q/(2−f), and the deviation contracts by (1−f)^2 per 2 steps (cross-check: t111u).
  - At the attractor the gap factor is exactly (1−f) per step and (1−f)^2 per 2 steps.
  - Exact identity: u_A=(E_tot−q_B g)/Q and u_B=(E_tot+q_A g)/Q, so both densities → E_tot/Q.
- D11 Null: d[g(2)/g(0)]/df has no zero in (0,1), and (1−f)^2 has its only stationary point at the excluded f=1. The state is four scalars with no vector, so ∂/∂û=0. Stage 2 alone selects no f, no step count, and no spatial direction.

## Stage 3 — parallel transfers + binder
- D12: ΔX_cm,i=(q_i/Q_i) r_i û_i and Δp_i=q_i r_i û_i, with both endpoints strictly occupied.
- D13 (generic K, SUPPLIED kernel): the bilinear coupling change is q_1 q_2·[K_BB−K_BA−K_AB+K_AA], a second difference. It is odd under a single reversal and even under a joint reversal.
- D14 (K=1/d SUPPLIED): the leading far-field term is q_1 q_2 r_1 r_2[û_1·û_2−3(û_1·R̂)(û_2·R̂)]/R^3. This was checked by an exact eps=1/R series in 16 rational configurations. The orders eps^0, eps^1 and eps^2 vanish.
- D15 (energy-weighted binder, SUPPLIED variant): replacing q_i by ΔE_i=q_i u_iA multiplies the coupling by u_1A u_2A. Unequal densities rescale the coupling but do not change its sign law.
- D16 Comparison with whole moves:
  - What changes: the dipole amplitude is continuous in 0<q_i<q_iA. On a closed quantity loop Δp_loop=0 but ΔE_loop≠0 when g≠0 (D5), so energy carries the reversal asymmetry.
  - What does not change: the static endpoint coupling has the same reversal parity as before (odd single, even joint). It is static, electric-type coupling, not magnetic.

## Stage 4 — rings with return legs
SUPPLIED for Stage 4:
- Linear leapfrog stencil u_{n+1}=(1/d)Σ_nbrs u_n − u_{n−1} + S_n (the t113u propagation rule).
- Source map: a transfer fires S = ΔE·(e_recv − e_orig), an impulse. A displacement-type map is the alternative, also tested.
- Central-difference gradient v as the read.
- Step offset Δn=3.
- Test states: (3,1,6,1) and (2,2,2,6), with f=1/3.

The arithmetic is integer-scaled (w_n=d^n L u_n), so it is exact.

### 4A — single forward + return
- D17: forward amplitude ΔE_fwd=2 and return amplitude ΔE_ret=3/2, a difference of 1/2. This matches D6.
- D18 1D impulse closed form (proved by induction, checked to n=60): a unit impulse gives u=1 on |y|≤k−1, y≡k−1 (mod 2), and 0 elsewhere.
- D19: the field is exactly odd about the pair midpoint in 1D, 2D and 3D.
  It does not cancel when Δn≥1 or g≠0. Null case: Δn=0 with equal amplitudes cancels identically.
  With Δn=0 and g≠0, the field is (ΔE_fwd−ΔE_ret) × the single-leg field.
- D20 Zero-mass theorem: M_{n+1}−2M_n+M_{n−1}=ΣS_n=0 for every leg, so Σ_x u_n=0 for all n and all d.
- D21 Post-passage:
  - 1D, even separation: the probe is exactly 0 after passage (follows from D18 for all n).
  - 1D, odd separation: a staggered mode ±(ΔE_fwd+ΔE_ret) is left behind. It has local energy density exactly 0 and central gradient exactly 0. The displacement map gives the same at ±2(ΔE_fwd+ΔE_ret).
  - The 2D staggered mode (−1)^(x+y+n) has the same properties.
  - EJECTED as a lattice: it is a null mode of the SUPPLIED stencil, with zero energy and zero directional read.
- D22: W is conserved exactly after the last source fires (1D, 2D, 3D).
  - 2D probe: peak |u|=35/128, value at n=24 is 330485/4194304.
  - 3D probe: computed to n=12.
  - These are computed-window results only; no long-run 2D/3D claim is made beyond D20, D23 and D27.
- D23: no static finite-support residue exists. A static source-free field needs (A−2)u=0. At the extreme support site x, the outer neighbour y has (Au)(y)=u(x)/d=0, so u(x)=0. Also checked by an exact solve on a 5×5 patch.

### 4B(i) — 4 rings (two pairs, one round trip each)
- D24: u_total−Σu_i=0 exactly, which is linearity.
  - v_1×v_2 and v_1·v_2 flip under a single reversal and stay unchanged under a joint reversal.
  - max|v_1×v_2| = 75/2048 during overlap, and 35181902735/281474976710656 over the last 4 steps (n≤28).
  - The cross term passes through and decays. It leaves no standing residue.

### 4B(ii) — continuous cycling (firing schedule SUPPLIED; continuous firing is permitted but not forced)
D8 guarantees a return leg is always available, but nothing in the primitive says when to fire.
- D25, Check 2: start at the attractor. q*=fQ/(2−f) is constant.
  Asymmetry_k = −q*(1−f) g_0 (1−f)^(2k), which gives 8/15, 32/135, 128/1215, 512/10935 → 0 (ratio (1−f)^2 exactly).
  The amplitude → q*·E_tot/Q = 32/25. In the symmetric limit a pair's source alternates sign every Δn, so reversing a pair is the same as shifting its firing phase by Δn (identity −(−1)^j=(−1)^(j+1)).
- D26, Check 1: while both pairs cycle, v_1×v_2 is nonzero on 17/17 window steps at all 4 collision probes.
  The windowed sums are nonzero and flip exactly under a single reversal.
  The last-5-step max is 179781040858329799/5478052115408486400, more than 10^2 × the single round trip. This is a dynamically sustained, directional, reversal-odd field with no memory-in-place.
- D27, Check 3:
  - 1D: two cycling pairs, firing stops at n=15. v_1·v_2 at the collision site is nonzero on steps 16..35 and identically 0 for n≥39, checked to n=70 and true for all n by D18.
  - 2D: stopping at n=9 drops the last-5 max to 18366850073/31310311587840, below both the peak and the cycling level. W is conserved.
  - The field does not survive shut-off (D23).
- D28, Check 4: u_all−u_coll=u_probe exactly, so the probe propagates unscattered.
  The interaction term in |v|^2 is exactly 2 v_coll·v_probe and flips under probe reversal. It is a superposition term, not a deflection.

## Label ledger
- DERIVED: D1–D28 (28).
- SUPPLIED (10):
  - S1: the t114u primitive (with f<1 strict).
  - S2: test values of f and the initial states.
  - S3: binder kernel K and K=1/d.
  - S4: energy-weighted binder variant.
  - S5: linear stencil.
  - S6: source map (impulse / displacement).
  - S7: central-gradient read and the cross/dot probes.
  - S8: firing schedule (alternating, phase-locked, every Δn).
  - S9: Δn value.
  - S10: grid windows.
- Minimal SUPPLIED for a lattice:
  - F1: a firing/recurrence rule.
  - F2: persistence after firing stops.
  - F3: a scattering/read rule that deflects a third ring.
- ASSERTED: 0.
- EJECTED (5):
  - E1: Stage 2 selects f or a direction.
  - E2: a single round trip leaves a standing residue.
  - E3: the stencil null mode as a lattice.
  - E4: the cycling field persists after shut-off.
  - E5: linear superposition as scattering.
- Record correction: the sign of ΔE_fwd−ΔE_ret (D6).
- Open items: 0.

## FINAL EXPRESSIONS
BEGIN-FINAL
u_A' = u_A
u_B' = (q_B u_B + q u_A)/(q_B + q)
g' = q_B g/(q_B + q)
dE_loop = q g q_B/(q_B + q)
dE_fwd - dE_ret = -q g q_B/(q_B + q)
g(2)/g(0) = (1-f) q_B/(q_B + f q_A)
g(k) = g(0) prod_j q_recv(j-1)/(q_recv(j-1) + q_j)
one-way: q_A(k) = (1-f)^k q_A(0); g(k) -> (q_B(0)/Q) g(0)
alternating: q_A* = Q/(2-f); gap factor (1-f)^2 per 2 steps; u_A,u_B -> E_tot/Q
dX_cm = (q/Q_i) r u; dp = q r u
binder bilinear = q1 q2 [K_BB - K_BA - K_AB + K_AA]; K=1/d: q1 q2 r1 r2 [u1.u2 - 3(u1.Rh)(u2.Rh)]/R^3
cycling asymmetry_k = -q* (1-f) g0 (1-f)^(2k); amplitude -> q* E_tot/Q, q* = f Q/(2-f)
zero mass: sum_x u_n = 0
END-FINAL

HYGIENE: final expressions contain no time variable, no c, no velocity, no pi, no lambda, no delta constant, no alpha, no 137, no r=2.5, no circular quadratic. Steps n and k are counts.
