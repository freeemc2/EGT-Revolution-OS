# Sweep Track 4 — Universal Scale (EGT framework), 2026-12-17

Conservative reading (one line): two discrete hands with non-negative integer counts (q_A, q_B); one integer floor F(q) >= 1 for an occupied hand (q_min = 1; 0 = empty); emptying merge E_A(q_A,q_B) = (q_A+q_B, 0), E_B(q_A,q_B) = (0, q_A+q_B); every extra rule is SUPPLIED.

Note on canon: the emptying merge was retired from canon on 2026-12-10 (fractional transfer 0 < q < q_A is canon since t115u). This track runs the emptying merge because the sweep order names it; fractional transfer enters only as a labeled SUPPLIED successor (S8).

Preseal: `/workspace/egt_audit/exhaustive_sweep_2026-12-17/universal/PRESEAL.md`, sha256 52760b635f760adca259b5237e393463e0478158788824134bec50fb28c2ff10, written before any file read or code run.

Verifier: `verify_universal.py` (same folder), Python integers + fractions.Fraction + sympy, zero floats, 70,708 exact checks, 0 failures.

## Headline
- No universal scale derives from the primitive. The emptying merge is homogeneous of degree 1 and fixes no total count N_U (EJECTED: scale-fixing).
- Finite-count closure is forced: N occupied hands reach one absorbing hand in exactly N-1 merges, any order (DERIVED).
- One schedule-free count law earns: mean occupied-hand count after m merges is N/(N-m), with step ratio z_m = 1/(N-m-1) rising (DERIVED). Reading it as cosmic expansion or acceleration is SUPPLIED; in occupancy it is a collapse.
- Floor share of quantity dilutes as 1/N (DERIVED); a 1/N^2 (10^-122 at N = 10^61) figure needs SUPPLIED pairwise counting.
- No micro-to-macro law beyond n*a = N. The self-dual point n = a exists only for perfect squares: none at 10^61, 10^40 at 10^80 (DERIVED arithmetic; any physical reading SUPPLIED).

## DERIVED
- D1. E_A, E_B conserve Q = q_A + q_B and are homogeneous of degree 1: E(k a, k b) = k E(a, b). Checked Q = 1..60, k = 1..10.
- D2. At each Q >= 1 the state set has Q+1 states; the image of every state under {E_A, E_B} is exactly {(Q,0), (0,Q)}, each fixed by its own merge. The graph shape is identical for every Q, so no Q is preferred. Checked Q = 1..60.
- D3. Merging two occupied hands lowers the occupied count by exactly 1, so N occupied hands need exactly N-1 merges to reach one, independent of order. Brute force over every order, N = 2..6.
- D4. Merge-tree depth runs from ceil(log2 N) (= bit length of N-1) to N-1. Checked by exact recursion N = 2..128. At N = 10^61 the minimum depth is 203 (2^202 < 10^61 < 2^203); at 10^80 it is 266.
- D5. Merge histories: N!(N-1)! directed, N!(N-1)!/2^(N-1) undirected (brute force N = 2..6); strictly increasing in N (N = 2..200), so no extremum.
- D6. The ratio (N-1)/ceil(log2 N) is a sawtooth: it fails to rise exactly at N = 2^K + 1 (strict drop for K >= 2, tie at K = 1); checked N = 2..200. Local peaks sit at every power of 2: an infinite family, not a single N_U, and 10^61 is not in it.
- D7. A lone occupied hand is absorbing: E on (Q,0) returns (Q,0) or (0,Q); no rule re-occupies an empty hand. Finite-count closure into one merged hand is forced.
- D8. Mean occupied-hand count after m merges is Q/(N-m) for every schedule (unit starts: N/(N-m)). Every merge path, N = 2..7.
- D9. Step ratio z_m = a(m+1)/a(m) - 1 = 1/(N-m-1), strictly rising in m; a(m+1)a(m-1)/a(m)^2 = (N-m)^2/((N-m-1)(N-m+1)) > 1. Checked at N = 1000, 10^61, 10^80, 2^203. The mean grows faster with each merge and ends at a = N when m = N-1.
- D10. Floor sum = occupied count = N-m. Floor share of quantity = (N-m)/Q; at closure 1/Q. With Q = N = 10^61 it is exactly 10^-61. Dilution is linear in 1/N.
- D11. Pairwise arithmetic: 1/C(N,2) = 2/(N(N-1)), which lies strictly between 2*10^-122 and 3*10^-122 at N = 10^61. The arithmetic is DERIVED; using pairs as the vacuum count is S5.
- D12. For a uniform partition, hand count n times per-hand count a equals N; a self-dual point n = a exists iff N is a perfect square (checked N = 2..2999). 10^61: none (odd exponent). 10^80: n = a = 10^40.
- D13. 10^61 = 2^61 * 5^61. Balanced pairing from unit hands gives exactly 61 clean halving generations, leaving 5^61 hands (odd) of 2^61 each; the next generation leaves one hand unpaired.
- D14. With alternation S7, E_B then E_A on (Q,0) returns (Q,0) through (0,Q): a period-2 swap that persists after closure (checked Q = 1..39).
- D15. With fractional transfer S8, both hands stay occupied and Q is conserved at every move (checked every a, q with Q < 40): occupancy never falls, so closure is avoided.
- D16. Largest-hand growth depends on schedule: balanced (S1) gives 2^k with constant z = 1 (K = 1..20); sequential (S1) gives m+1 with z = 1/(m+1) falling (N = 2..199).

## SUPPLIED
- S1. Pairing schedule (balanced or sequential).
- S2. Using merge count m (or generation k) as the reference count that orders states.
- S3. Identifying mean hand count with a cosmological scale factor, and z_m with redshift.
- S4. The value of N_U (10^61, 10^80 or any other).
- S5. Pairwise counting rule for a vacuum term.
- S6. A lattice or volume for density per volume.
- S7. Alternation rule E_B, E_A, E_B, ...
- S8. Fractional transfer 0 < q < q_A (canon t115u; not part of the emptying-merge reading).
- S9. Identifying the self-dual count 10^40 with any force ratio.
- S10. Uniform unit starting counts.

## EJECTED
- E1. E fixes a preferred N_U (U1). Killed by D1, D2.
- E2. A merge-tree invariant ratio picks one N (U1). Killed by D5, D6: increasing or power-of-2 family only.
- E3. Sustained structure from E alone (U2). Killed by D7.
- E4. Schedule-free law for the largest hand (U3). Killed by D16.
- E5. D8/D9 as derived cosmic expansion or acceleration. Killed: occupancy N-m falls, so in hand count it is a collapse; the cosmic reading needs S2 + S3.
- E6. Constant vacuum density per volume (U4). Killed: no volume without S6.
- E7. A 1/N^2 or 10^120-type gap from the floor alone (U4). Killed by D10: the floor gives 1/N; squaring needs S5.
- E8. A Dirac-style law tying q_min = 1 to N_U beyond n*a = N (U5). Killed: every invariant found (D4, D5, D10, D12) reduces to N, log2 N or N!.
- E9. An integer self-dual point at 10^61. Killed by D12.
- E10. 10^61 singled out by binary depth or halving. Killed by D4, D13: 203 and 61 are not extremal in any invariant.

## Nulls and successor branches (each run to earn or kill)
- U1 null (no scale fixed), broke at step D2 (shape identical for all Q).
  - Successor 1: history-count extremum. Killed (D5, strictly increasing).
  - Successor 2: merges-per-depth ratio. Earned a power-of-2 family (D6); killed for a single N (E2).
  - Successor 3: floor as the scale. Earned only the micro unit q_min = 1; no macro count (E1).
  - Successor 4: divisibility of 10^61. Earned 61 halvings (D13); killed as a selector (E10).
- U2 null (no sustained structure), broke at step D7 (absorbing lone hand).
  - Successor 1: alternation after closure. Earned a period-2 swap with S7 (D14).
  - Successor 2: fractional transfer. Earned constant occupancy with S8 (D15), which is the retired-merge versus canon contrast.
  - Successor 3: floor-driven re-occupation. Killed: F evaluates only occupied hands, and no rule acts on an empty hand (D7).
- U3 null (no schedule-free largest-hand law), broke at step D16.
  - Successor 1: mean count. Earned N/(N-m) (D8).
  - Successor 2: count-ratio redshift. Earned z_m = 1/(N-m-1) (D9).
  - Successor 3: acceleration test. Earned a rising ratio (D9); the cosmic reading was killed (E5).
  - Successor 4: generation clock. Needs S1 + S2; the balanced schedule gives constant z = 1 (D16), with no deceleration or acceleration.
- U4 null (no per-volume constant), broke at step E6.
  - Successor 1: per occupied hand. Earned exactly 1 at the floor (D10).
  - Successor 2: per unit quantity. Earned 1/N (D10).
  - Successor 3: per pair. Earned 10^-122 arithmetic only with S5 (D11).
  - Successor 4: per volume. Killed without S6.
- U5 null (no micro-macro law), broke at step E8.
  - Successor 1: self-dual point. Earned D12 (perfect squares only).
  - Successor 2: depth log. Earned 203 (D4); not distinguished (E10).
  - Successor 3: floor ratio. Earned 1/N; nothing new (D10).
  - Successor 4: history entropy. Increasing, no coincidence (D5).

Open items: 0.

## Preseal check
- U1 hit (scale-free). Not predicted: the D6 sawtooth with power-of-2 peaks. The first verifier pass assumed that ratio was monotone and returned 6 failures; the check was corrected to the exact drop rule and now passes.
- U2 hit. U3 hit. U4 hit. U5 hit (including 61 halvings, no square root at 10^61, 10^40 at 10^80).

## Tally
16 DERIVED / 10 SUPPLIED / 0 ASSERTED / 10 EJECTED; 70,708 exact checks, 0 failures; hygiene scan 0 hits.
