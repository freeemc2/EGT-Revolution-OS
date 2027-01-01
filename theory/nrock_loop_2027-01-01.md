# N-rock loop completion on sphere and teardrops (2027-01-01, t201u)

Status: real 3D geometry. INCOMPLETE, never null. Active components: N-rock loop transfer (N >= 2) with full C(r) magnitude used only for selection; loop phase from both readings separately (pi r/4 and pi r/2); merge E applied around the loop; acceptance rule from 603f1e4 (emptied hands may accept again after a completed transfer, but an emptied hand holds 0 and is not a loop member, assumption A2); core reduction only as count conservation. P1, P3, P5 read off, not enforced. P2 and P6 tested.

Seal: PRESEAL.md sha256 cb9d6ca7dec7d192f9f8cf37f9d7432074e6a96c0b618e7347a114f6d09114cc, read-only, verified before any file was read.
Conservative reading: each cell is a hand holding count 1; a transfer is a closed simple cycle through N >= 2 occupied cells; it executes only if its loop phase is exactly a whole number of turns; on execution all loop counts merge into one receiver, the largest count with ties to the smallest index, so N-1 hands empty; a non-closing candidate is never executed and needs no decay; nothing beyond the supplied rules and labeled assumptions is added.

Labels: t200u "transfer can happen with any number of rocks" SUPPLIED. N=3 note audit as relayed SUPPLIED. Loop phase with every link at 5/2 (smallest closing N 16 and 8, each 5 turns) reference only. Selection rules L1, L2, L3 ASSERTED-candidate. Receiver rule, occupied-only loops, integer-edge restriction ASSUMPTION.

## Exact closure (DERIVED)
phi = pi q r, q = 1/4 (P4) or 1/2 (spherical). Loop phase / 2 pi = (q/2) * S, S = sum of edge lengths. Squared lattice distances are integers, so each length is a square root of an integer. Square roots of distinct square-free integers are linearly independent over the rationals, and every coefficient in S is a positive count, so S is rational only if every edge has integer length. Therefore:
- Only integer-length edges can appear in a closing loop: axis steps and Pythagorean steps (3-4-5 gives length 5, 5-12-13 gives 13). sqrt(2), sqrt(3), sqrt(5), sqrt(6) edges can never close.
- Edge class "all edges" and edge class "integer-length edges" therefore give identical closing loops. Both were specified; they coincide exactly, not by tolerance.
- sqrt(6), the lattice distance nearest 5/2, never closes: a loop of k such edges has S = k sqrt(6), irrational. L3 therefore executes nothing.
- P4 closes iff S is a multiple of 8; turns = S/8. Spherical closes iff S is a multiple of 4; turns = S/4.
- N = 2 loop (back and forth) has S = 2r. P4 closes for r multiple of 4; spherical for r even.

## Search bounds
N from 2 to 16. L1 and L3: complete search to N = 16 at every step (L1 stops at the first N with a closing loop). L2 needs every closing loop up to N = 16; full enumeration explodes (T2 s1: 746 cycles at N = 3, 8667 at N = 4, 88524 at N = 5; N = 6 not finished in 20 s), so L2 was bounded at N <= 5 with a 20 s budget per step, and is INCOMPLETE wherever the budget or bound was reached. N from 6 to 16 were not searched for L2, except where noted.

## Results
| Body | Phase | Rule | Edge class | Closes? | Smallest closing N (initial) | Turns seen (raw) | N used | Loops | Final occupied hands | Largest final count | Final state | Wall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sphere 257 | P4 | L1 | all = integer | yes | 2 | 1, 2 | 2, 3, 4 | 170 | 28 | 66 | stalled, terminates | 28 hands remain, spread over x = -4..3 |
| sphere 257 | spherical | L1 | all = integer | yes | 2 | 1, 2, 3 | 2, 4 | 206 | 23 | 77 | stalled, terminates | 23 hands remain, x = -3..2 |
| sphere 257 | P4 | L2 | all = integer | yes | 2 | 1, 2 | 2, 4 | 121 | 134 | 6 | search incomplete (N <= 4 searched) | not determined |
| sphere 257 | spherical | L2 | all = integer | yes | 2 | 1, 2, 3, 4 | 2, 4 | 190 | 65 | 13 | search incomplete (N <= 4 searched) | not determined |
| sphere 257 | both | L3 | sqrt(6) | no | none | none | none | 0 | 257 | 1 | stalled at start | every hand count 1 |
| T1 s1 137 | P4 | L1 | all = integer | yes | 2 | 1, 2, 3 | 2, 3, 4, 5, 7 | 86 | 15 | 56 | stalled, terminates | 15 hands remain, x = 0..7 |
| T1 s1 137 | spherical | L1 | all = integer | yes | 2 | 1, 2, 3, 4 | 2, 4 | 105 | 16 | 68 | stalled, terminates | 16 hands remain, x = 3..7 |
| T1 s1 137 | P4 | L2 | all = integer | yes | 2 | 1, 2 | 2, 4 | 59 | 76 | 5 | search incomplete | not determined |
| T1 s1 137 | spherical | L2 | all = integer | yes | 2 | 1, 2, 3 | 2, 4 | 95 | 40 | 9 | search incomplete | not determined |
| T1 s1 137 | both | L3 | sqrt(6) | no | none | none | none | 0 | 137 | 1 | stalled at start | every hand count 1 |
| T2 s1 89 | P4 | L1 | all = integer | yes | 2 | 1, 2 | 2, 3, 4, 7 | 51 | 13 | 31 | stalled, terminates | 13 hands remain, x = 3..7 |
| T2 s1 89 | spherical | L1 | all = integer | yes | 2 | 1, 2, 3 | 2, 4, 6 | 66 | 11 | 33 | stalled, terminates | 11 hands remain, x = 0..7 |
| T2 s1 89 | P4 | L2 | all = integer | yes | 2 | 1, 2 | 2, 4, 5 | 20 | 16 | 13 | stalled within N <= 5; N 6..16 not searched | 16 hands remain |
| T2 s1 89 | spherical | L2 | all = integer | yes | 2 | 1, 2, 3 | 2, 4, 5 | 43 | 23 | 20 | search incomplete | not determined |
| T2 s1 89 | both | L3 | sqrt(6) | no | none | none | none | 0 | 89 | 1 | stalled at start | every hand count 1 |
| T1 s2 261 | P4 | L1 | all = integer | yes | 2 | 1, 2, 3, 4 | 2, 3, 4, 6 | 190 | 29 | 68 | stalled, terminates | 29 hands remain, x = 0..13 |
| T1 s2 261 | spherical | L1 | all = integer | yes | 2 | 1, 2, 3, 4, 6, 8 | 2, 4 | 222 | 25 | 48 | stalled, terminates | 25 hands remain, x = 0..13 |
| T1 s2 261 | P4 | L2 | all = integer | yes | 2 | 1, 2, 3, 4 | 2, 4 | 157 | 102 | 8 | search incomplete | not determined |
| T1 s2 261 | spherical | L2 | all = integer | yes | 2 | 1, 2, 3, 4, 8 | 2, 4 | 212 | 47 | 11 | search incomplete | not determined |
| T1 s2 261 | both | L3 | sqrt(6) | no | none | none | none | 0 | 261 | 1 | stalled at start | every hand count 1 |
| T2 s2 169 | P4 | L1 | all = integer | yes | 2 | 1, 2, 4 | 2, 3, 4 | 120 | 19 | 40 | stalled, terminates | 19 hands remain, x = 0..14 |
| T2 s2 169 | spherical | L1 | all = integer | yes | 2 | 1, 2, 3, 4, 5 | 2, 4 | 138 | 21 | 27 | stalled, terminates | 21 hands remain, x = 0..14 |
| T2 s2 169 | P4 | L2 | all = integer | yes | 2 | 1, 2, 4 | 2, 4 | 97 | 70 | 6 | search incomplete | not determined |
| T2 s2 169 | spherical | L2 | all = integer | yes | 2 | 1, 2, 3, 4, 5 | 2, 4 | 131 | 36 | 8 | search incomplete | not determined |
| T2 s2 169 | both | L3 | sqrt(6) | no | none | none | none | 0 | 169 | 1 | stalled at start | every hand count 1 |

x is the axial coordinate: sphere -4..4; teardrop tip at 0, nose end at 8 (s = 1) or 16 (s = 2).

## Findings
- Count-2 wall: gone under L1. Counts grow well past 2: largest final count 66 (sphere P4), 77 (sphere spherical), 56 and 68 (T1 s1), 31 and 33 (T2 s1), 68 and 48 (T1 s2), 40 and 27 (T2 s2). Each loop reduces occupied hands by N - 1, and the process terminates.
- Consolidation: not reached. Under L1 every body stalls with several occupied hands: sphere 28 (P4) and 23 (spherical); T1 s1 15 and 16; T2 s1 13 and 11; T1 s2 29 and 25; T2 s2 19 and 21. At the stall no closing loop of N <= 16 remains among the occupied hands (complete search). Loops with N > 16 were not excluded.
- The stall is not at a single position, count, or parity class: remaining hands are spread along the axis and across parity classes.
- No cycles: every executed loop strictly reduces the number of occupied hands, so the process terminates.
- Smallest closing N is 2 under both phase readings, on every body, because N = 2 loops with r = 4 (P4, S = 8) and r = 2 (spherical, S = 4) close. Reference only: the 5/2-link values 16 and 8 do not apply to integer lattice lengths.
- L3 (sqrt(6) edges) never closes, so nothing executes and every hand stays at count 1.
- L2 is INCOMPLETE: bounded search only.

## Sphere versus teardrop
No difference in kind. Under L1 the sphere stalls with 28 (P4) and 23 (spherical) occupied hands, and every teardrop also stalls with 11 to 29 occupied hands. The sphere does not accept everything. Under L3 nothing moves on any body. The record spherical_promotion_2026-12-08.md:57-58 ("No break at iron" [supplied]; flat iron wall a projection artifact [asserted]) is not reproduced as "everything accepted" by this construction. OPEN HINGE; neither rejected.

## P2 and P6
- P2: a completed loop is closed by definition, so the rotation is built in, not exhibited. The process as a whole terminates in a stall rather than cycling.
- P6: the merge history is not binary. Loops with N = 3, 4, 5, 6, 7 occur, so merge nodes have N children: an N-ary forest. Several roots remain at the stall (the final occupied hands), so it is a forest, not one tree.

## Seal scores
- PA PARTIAL: the count-2 wall disappears under L1, but consolidation is not reached; a stall with multiple hands remains.
- PB HIT: sqrt(6) loops never close exactly.
- PC HIT: integer loops close at small N.
- PD MISS: predicted smallest closing N = 4 for axis loops; actual smallest is 2, via N = 2 loops.
- PE HIT: stall, partial consolidation.
- PF: no difference in kind between sphere and teardrop (conditional prediction; outcome: same).
- PG HIT: P2 built in; P6 becomes N-ary.

## Remaining free choices
Receiver rule, whether emptied hands can be loop members, selection rule, N bound, edge class (coincides), phase reading, body.
