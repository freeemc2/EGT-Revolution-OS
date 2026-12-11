# Ring propagation and the lattice question (t113u) — 2026-12-11

Superseding order t113u. Question (only question): when two or more transfer rings collide, does the collision
region leave a persistent, directional, reversal-odd residue that later transfers must push through (a DERIVED
lattice), or do rings pass through / cancel / fall away so that any lasting residue needs extra SUPPLIED structure?

Pre-seal: `/workspace/egt_audit/ring_propagation_2026-12-11/PRE_SEAL.md` (sealed before any code ran).
Script/log: `ring_test.py`, `ring_test.log` (same folder). 56,481 exact checks, 0 failures, 0 floats
(Python integers, `fractions.Fraction`, `sympy` only).

## Verdict

**Colliding rings do NOT derive a lattice.** Ring propagation alone, with zero free parameters, gives:
a conserved, outward, direction-carrying ring (DERIVED) and exact linear pass-through at every collision
(DERIVED: collision residue = 0 at every site and every step). Every route to a lasting, directional,
reversal-odd collision residue needs at least one SUPPLIED item: a nonlinear collision rule, an independent
per-site memory, and a strength/coupling number (or a supplied fraction f), and the routes that do leave
something behind either break energy conservation, are not odd under a single reversal, or are inert to the
next transfer. **Exact break: the ring supplies a field between the hands, but nothing in outward propagation
writes a persistent, handed state into that field. Persistence + a handed write rule + a coupling number must be
SUPPLIED.**

## Labels used
SUPPLIED = given by the brief or chosen as scaffold/operator. DERIVED = follows by exact proof/computation
from SUPPLIED items. EJECTED = candidate mechanism that fails the test. ASSERTED = 0.

## Supplied items
- S1 SUPPLIED: transfer primitive — quantity Delta moved hand to hand, carried energy E_D, direction unit u (P1–P4).
- S2 SUPPLIED (t113u): a transfer's effect propagates outward from its origin; ring index n in N0 = count of hand
  separations (completion count only; see hygiene audit).
- S3 SUPPLIED: counting scaffold — sites on Z, Z^2, Z^3; one nearest-neighbour step = one hand separation;
  shell(n) = sites at graph distance n.
- S4 SUPPLIED: wave operator used to test the ring dynamically: u_{n+1} = (1/d) sum_nn u_n - u_{n-1}
  (second-order nearest-neighbour stencil at step ratio 1; coefficient 1/d is the stencil edge, no tunable number).
  Counting + conservation alone force only the shell-dilution ring of D1–D2; S4 is one realization, not forced.
- S5 SUPPLIED: two start types — displacement start and step-difference start (impulse).
- S6–S10 SUPPLIED (Branch 3 only): S6 locking rule R(x) += v1 x v2; S7 independent per-site memory for R;
  S8 strength g of R per v1 v2 and wave<-R back-coupling; S9 stamping fraction f and storage substrate;
  S10 nonlinear operators clamp[-1,1] and w - w^3.

## Branch 1 — the ring from counts
- D1 DERIVED (exact enumeration, n<=40 / 40 / 25): N_1(n)=2, N_2(n)=4n, N_3(n)=4n^2+2 for n>=1, N(0)=1;
  general N_d(n) = sum_k 2^k C(d,k) C(n-1,k-1) (sympy-verified for d=2,3). Integer counts only.
- D2 DERIVED: dilution e(n) = E_D / N(n); sum over shell(n) = E_D exactly for every n tested.
  Per-site share 1/2, 1/(4n), 1/(4n^2+2) of E_D.
- D3 DERIVED: scalar ring phi = E_D/N(n) has d phi/d u_i = 0 — a scalar ring cannot carry direction.
- D4 DERIVED (Z^3, n=1..12): sum_shell x x^T = S(n) I exactly (S(n) = sum x_1^2). Dipole ring E_D u/N(n) and
  longitudinal ring E_D x(x.u)/S(n) both sum to E_D u (direction conserved through the shell); all oriented rings
  are reversal-odd, v(-u) = -v(u).
- D5 DERIVED: transverse ring x cross u sums to 0 over every shell (pure circulation, no net vector).
- D6 DERIVED (S4): support of u_n lies inside |x|_1 <= n-1 with parity |x|_1 = n-1 mod 2 — ring index equals
  completion count; the outer shell is the ring front.
- D7 DERIVED (S4): exact discrete energy E = sum (u_{n+1}-u_n)^2 + (1/d) sum_edges grad u_{n+1} grad u_n = 1
  at every step, d = 1, 2, 3.
- D8 DERIVED: total amplitude S_n = n in every d (S_{n+1} = 2S_n - S_{n-1}, S_0=0, S_1=1); mean amplitude over the
  cone falls like n / (cone sites): order 1/2 (Z), 1/n (Z^2), 1/n^2 (Z^3).
- D9 DERIVED (Z, displacement start): u_n = (1/2)(1[x=n] + 1[x=-n]) exactly; origin exactly 0 for all n>=1 —
  sharp ring, no wake.
- D10 DERIVED (Z, step-difference start): u_n(x) = 1 iff |x| <= n-1 and x+n-1 even. Proof by induction: the three
  terms u_n(x+1), u_n(x-1), u_{n-1}(x) share the parity condition of (n+1, x); inside, 1+1-1 = 1; at |x| = n,
  1+0-0 = 1; outside, 0. All energy (=1) sits on the two front sites; the interior plateau carries exactly zero
  energy. It is a permanent, zero-energy scalar offset — inert under linear propagation.
- D11 DERIVED (Z^2): u_{4k+1}(0) = (C(2k,k)/4^k)^2, u_{4k+3}(0) = 0, exact for every n <= 79 and equal to the
  constant-term formula sum_j (-1)^j C(n-1-j,j) 2^m (C(m,m/2)/2^m)^2, m = n-1-2j (in rotated axes the stencil is
  2 T_s T_t, a product of two 1D averages). Bound by induction using (2k+1)(2k+3) = (2k+2)^2 - 1:
  0 < (C(2k,k)/4^k)^2 <= 1/(2k+1), strictly decreasing. Values: 1, 1/4, 9/64, 25/256, 1225/16384, ...
  **2D answer: the interior wake is permanent in the sense of never exactly zero, and its amplitude falls to 0.**
  Not Huygens; decaying wake.
- D12 DERIVED (Z^3, exact to n=23): origin values 1, -1/3, 1/9, -1/243, -31/729, 37/729, -2159/59049, ...,
  -15097681/1162261467 at n=23; n|u_n(0)| = 347246663/1162261467 at n=23 (vs 1 at n=1). The cubic lattice is not
  strictly Huygens (continuum odd-d sharpness does not carry over); the wake is sign-alternating and small.
  No asymptotic claim is used anywhere in the verdict.

## Branch 2 — linear collisions
- D13 DERIVED: collision residue Rz = u_total - sum_i u_i is exactly 0 at every site and step (d = 1, 2, 3;
  simultaneous; staggered by 3 steps; opposite sign; M = 3 rings). Proof for all n: Rz obeys the same linear
  recurrence Rz_{n+1} = L Rz_n - Rz_{n-1} with Rz_0 = Rz_1 = 0 (sources add), so Rz_n = 0 for every n
  (stencil linearity also sympy-verified). Colliding rings superpose during overlap and emerge unchanged:
  zero scattering, zero stiffening.
- D14 DERIVED: overlap observables with v_i = u_i(x) u_i-unit: v1 x v2 and v1.v2 flip sign when one transfer is
  reversed and are unchanged when both are reversed; v1.(v2 x v3) is odd under one and under all three.
- D15 DERIVED (after overlap, collision midpoint):
  Z sharp pulses (units y, z): cross term = x-unit at n = 6 only, exactly 0 for every later n (to n = 70).
  Z step-difference start: cross term = 1 on every other step forever — the product of two single-ring zero-energy
  plateaus (D10), present with Rz = 0; not created by the collision, carries no energy, and by D13 no later ring
  feels it.
  Z^2: u1(0)u2(0) falls from its peak by the exact factor 7532530269926422289134321/34528130334013423858783092736
  by n = 55. Z^3: falls by 46178961474188972881/1279623474633716172801 by n = 27.
- D16 DERIVED: opposite-sign rings from mirror origins cancel identically on the bisector plane at every step
  (d = 1, 2, 3); opposite-direction vector rings give v1 + v2 = unit (u1 - u2) = 0 there (u1 = u2 by mirror symmetry).

## Branch 3 — routes to a lasting residue
- 3a locking (S6):
  - D17 DERIVED: after passage the neighbourhood wave state at the collision site is identical (all zero) for
    histories (+y, z), (-y, z), (z only), yet R_x = +1, -1, 0. R is not a function of the propagating state: an
    independent per-site memory is required (S7 SUPPLIED). The rule itself is not produced by propagation:
    D13 shows the propagated state has zero collision residue.
  - D18 DERIVED: linear rings keep E_w exactly (D7). Storing E_R = k |g v1 x v2|^2 > 0 forces k g^2 A^2 B^2 = 0
    unless the rings lose E_R through an added coupling — g and the back-coupling are SUPPLIED numbers (S8).
    The zero-parameter choice g = 0 is no lattice.
  - D19 DERIVED: R lies along u1 x u2; odd under one reversal, even under both.
- 3b stamping (S9):
  - D20 DERIVED: deposit after N shells = E_D (1 - (1-f)^N) < E_D; remainder E_D (1-f)^N; per-site deposit
    f (1-f)^n E_D / N(n) strictly falls; total over all shells = E_D (ring fully absorbed). f = 0: no lattice;
    f = 1: ring never leaves shell 0; any 0 < f < 1 is a supplied number, and the deposit is a single-ring effect
    that needs no collision.
- 3c nonlinear maps (S10), 1D, pulses of amplitude 1 colliding at x = 0, n = 10:
  - D21 DERIVED clamp[-1,1]: same-sign pulses leave a residue of -1 on alternating sites of an expanding cone
    (|x| up to 50 at n = 60) — persistent inside the |x|<=3 window to the end (pre-seal criterion met).
    Opposite-sign pulses: residue 0. Vector, componentwise: (y,z) 0, (-y,z) 0, (-y,y) 0, (y,y) -y,
    (-y,-y) +y. So the residue points along the shared unit (not u1 x u2), is odd under reversing both and
    vanishes under reversing one (not reversal-odd in the single-flip sense). Energy 2 before collision, 1 after:
    the clamp is non-conservative.
  - D22 DERIVED cubic w - w^3: same-sign collision blows up without bound (189-digit residue by n = 16) —
    an instability, not a standing medium; opposite-sign: residue 0.
  - D23 DERIVED: a third pulse sent through the clamp residue zone shows zero difference (with - without - alone)
    at every site, n = 30..50: the residue is inert; nothing must be pushed through.
  - Choice of any nonlinear operator is SUPPLIED (S10); two operators give two different outcomes.

## Ejected
- E1 EJECTED: linear collision residue as lattice (D13: identically 0).
- E2 EJECTED: 1D plateau product as lattice (single-ring, zero energy, inert; D10, D13, D15).
- E3 EJECTED: collision locking as zero-parameter (needs S6, S7, S8; D17, D18).
- E4 EJECTED: stamping as zero-parameter (needs S9; D20).
- E5 EJECTED: clamp residue as lattice (supplied, non-conservative, not single-flip odd, inert; D21, D23).
- E6 EJECTED: cubic map (unstable; D22).

## The break and the minimal supplied crossing
What the ring adds over the t112u test: a field between the hands (the propagating u) — prior ledger item L1 is
now supplied by S2/S4. What it does not add: the propagating field forgets every collision (D13), so prior items
remain missing and must be SUPPLIED to get a lattice:
- K1 per-site persistent state R(x) that does not propagate away (S7);
- K2 a handed collision write rule, e.g. R += g v1 x v2 (S6) — the only tested form that is odd under one reversal;
- K3 a strength / back-coupling number g with an energy ledger (S8) so conservation holds;
- K4 a read rule by which later rings feel R (not present in any tested route; D23 shows the clamp residue is not read).

## Ledger
DERIVED 23 (D1–D23); SUPPLIED 10 (S1–S10) + crossing items K1–K4; ASSERTED 0; EJECTED 6 (E1–E6).
Open items: 0. Exact checks: 56,481; failures 0; floats 0.

## Hygiene audit (HYGIENE-BLOCK)
No time, no c, no velocity, no pi, no lambda, no delta, no alpha, no 137, no r = 2.5, no circular quadratic in any
final expression. Step index n is a completion count; "step ratio 1" is one site per completion. Collective
EGT / Two Rocks framing.
