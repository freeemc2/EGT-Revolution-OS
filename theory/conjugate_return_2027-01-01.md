# Conjugate-ring return and decay gate on the pairwise teardrop (2027-01-01, t199u)

Status: real 3D geometry. INCOMPLETE, never null. Active components: pairwise merge E(a,b) = (a+b, 0) on the forward ring; full C(r) selection across eligible pairs (R1, R2, R3; R4 dropped as identical to R3); both phase readings separately; conjugate-ring decay return; acceptance gate; completion test. Core reduction enters only as count conservation. P1, P3, P5 roles are read off, not enforced. P2 and P6 are tested.

Seal: PRESEAL.md sha256 af9f60d42399bb1a9975fc679cdc62fad961a37ff2e831f0650fc73896b20beb, read-only, verified before any file was read.
Conservative reading: each cell is a hand holding count 1; a forward move merges two eligible hands on the forward ring, accruing +phi; a transfer completes when its hop phase (hop reading) or the forward chain carrying its count (chain reading) reaches 2 pi; a hand may receive only if its last transfer completed or it never transferred; an uncompleted transfer blocks both its hands and decays by returning the whole count along the conjugate ring, accruing -phi, back to its source; nothing beyond the supplied rules and labeled assumptions is added.

Sources (read after sealing): Brian, "Probability Weights from Ring Contraction" section 2, and "Indistinguishability from Node-Swap Invariance" section 2: forward ring e^(+i pi rho/4) and conjugate ring e^(-i pi rho/4). SUPPLIED (Brian papers). Their 402 / pi/2 lobe step is FITTED and not used; reference only. Decay gate: Brian t198u reading, SUPPLIED. Repo record theory/spherical_promotion_2026-12-08.md:57-58 ("No break at iron" [supplied]; flat iron wall a projection artifact [asserted]) and :20-22 (full turn at rho = 4 under the spherical rate pi rho/2).

## Assumptions
- A1 hop completion: phi(r) >= 2 pi, i.e. r >= 8 under pi r/4 and r >= 4 under pi r/2.
- A2 chain completion: sum of forward phases carried by the count >= 2 pi. Chain adds the receiver's and the donor's carried phase plus the hop; completion resets the carried phase.
- A3 acceptance: a hand may receive iff not blocked and (never transferred or last transfer completed). An emptied hand may receive again once its emptying transfer completed. This lifts the c5ebf5e assumption.
- A4 decay: the whole uncompleted transfer returns by E in reverse orientation to the pre-transfer counts; net phase of that hop returns to 0.
- A5 both hands of an uncompleted transfer are blocked.
- A6 if no eligible forward pair exists and blocked transfers remain, the latest blocked transfer decays (LIFO, A7); if nothing can move, the process stops.
- A8 if exactly one hand of a pair is empty, the empty hand receives (otherwise the larger-count-receives rule would never let an emptied hand receive).
- A9 cycle detection on the full state (counts, blocked flags, carried phase, completion flags).

## Results
120 runs: 5 bodies (sphere 257, T1 s1 137, T2 s1 89, T1 s2 261, T2 s2 169) x 2 phases x 3 rules x 2 directions x 2 completion readings. Every run ends in a cycle of length 2. None terminates. Hop and chain readings gave identical logs in 60 of 60 comparisons; forward and reverse directions gave identical results in 60 of 60.

| Body | Phase | Rule | Outcome | Cycle length | Forward moves before cycle | Completed transfers | Decays | Blocked hands at cycle entry (peak) | Untouched hands | Wall | (i) recurrence | (ii) closed phase loop | (iii) return to emptied cell |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sphere 257 | P4 | R1 | cycle | 2 | 128 | 0 | 1 per cycle | 256 | 1 | global pairing wall, count 2 | yes | yes, net 0 | yes, by decay |
| sphere 257 | P4 | R2 | cycle | 2 | 128 | 0 | 1 | 256 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| sphere 257 | P4 | R3 | cycle | 2 | 128 | 0 | 1 | 256 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| sphere 257 | spherical | R1 | cycle | 2 | 128 | 0 | 1 | 256 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| sphere 257 | spherical | R2 | cycle | 2 | 3 | 3 | 0 | 0 | 255 | no blocked wall; 2-cell shuttle | yes | yes, +2 turns | yes, by forward return |
| sphere 257 | spherical | R3 | cycle | 2 | 128 | 0 | 1 | 256 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T1 s1 137 | P4 | R1, R2, R3 | cycle | 2 | 68 | 0 | 1 | 136 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T1 s1 137 | spherical | R1, R3 | cycle | 2 | 68 | 0 | 1 | 136 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T1 s1 137 | spherical | R2 | cycle | 2 | 3 | 3 | 0 | 0 | 135 | no blocked wall; 2-cell shuttle | yes | yes, +2 turns | yes, by forward return |
| T2 s1 89 | P4 | R1, R2, R3 | cycle | 2 | 44 | 0 | 1 | 88 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T2 s1 89 | spherical | R1, R3 | cycle | 2 | 44 | 0 | 1 | 88 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T2 s1 89 | spherical | R2 | cycle | 2 | 3 | 3 | 0 | 0 | 87 | no blocked wall; 2-cell shuttle | yes | yes, +2 turns | yes, by forward return |
| T1 s2 261 | P4 | R1, R2, R3 | cycle | 2 | 130 | 0 | 1 | 260 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T1 s2 261 | spherical | R1, R3 | cycle | 2 | 130 | 0 | 1 | 260 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T1 s2 261 | spherical | R2 | cycle | 2 | 3 | 3 | 0 | 0 | 259 | no blocked wall; 2-cell shuttle | yes | yes, +2 turns | yes, by forward return |
| T2 s2 169 | P4 | R1, R2, R3 | cycle | 2 | 84 | 0 | 1 | 168 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T2 s2 169 | spherical | R1, R3 | cycle | 2 | 84 | 0 | 1 | 168 | 1 | global pairing wall, count 2 | yes | yes | yes, by decay |
| T2 s2 169 | spherical | R2 | cycle | 2 | 3 | 3 | 0 | 0 | 167 | no blocked wall; 2-cell shuttle | yes | yes, +2 turns | yes, by forward return |

Each row holds for both directions and both completion readings. "Blocked hands at cycle entry" is the count just before the decay step; after the decay it is 2 lower (recorded as blocked_end in results.csv).

## Mechanism
- Pairing wall: every forward merge joins two count-1 hands into a count-2 hand and an empty hand. Unless the hop completes, both hands are blocked, so the count-2 hand never merges again. The largest count reached is 2. After floor(n/2) merges only one hand is left unblocked (n odd in all five bodies), no eligible pair remains, the latest transfer decays and restores its pair, that pair merges again, and the cycle repeats with length 2. The wall is a count threshold at 2, not a nose or tip location. The single untouched hand sits at x = 7 (T1 s1, R1/R3), x = 8 nose end (T1 s1 and T2 s1, R2 P4), x = 0 tip (T2 s1, R1/R3), x = 15 or 12 (T1 s2), x = 14 or 16 (T2 s2); its position follows the tie-break and rule, and it is not a wall.
- Chain reading equals hop reading because a blocked count-2 hand cannot take another forward hop, and a completed transfer resets the carried phase, so no chain grows past one hop.
- Shuttle: under R2 with the spherical phase, Re C = |C| cos(pi r/2) is maximal at r = 4, where the phase is exactly one full turn (2 pi). The selected pair is at distance 4.0000: sphere cells (-4,0,0) and (0,0,0); teardrop cells (0,0,0) tip and (4,0,0). The transfer completes, the emptied hand becomes eligible, and the count of 2 moves back, because the empty hand receives (A8). The two cells exchange the count forever. Cycle length 2. The other cells never take part. Under P4 the same distance gives phase pi, and no completion occurs.
- Reference observation: the completion distance r = 4 under the spherical rate is the full-turn landmark recorded at spherical_promotion_2026-12-08.md:22. It is recorded, not used as a target.

## Sphere versus teardrop
No difference in kind. The sphere does not accept everything: under R1 and R3 (both phases) and R2 (P4) it reaches the same pairing wall, with 256 of 257 hands blocked at cycle entry, exactly as each teardrop does (blocked at cycle entry = n - 1). Under R2 spherical both the sphere and every teardrop form the same completed 2-cell shuttle with no blocked hands, but 255 of 257 sphere cells and n - 2 teardrop cells never transfer. The record's "sphere everything accepted" is not reproduced by this construction. OPEN HINGE between the record and this run; neither is rejected.

## Verdicts
- P2: appears, as a cycle of length 2, in every run. (i) state recurrence: yes, all runs. (ii) closed phase loop: yes; forward plus conjugate decay gives net 0 in the pairing-wall runs, and two forward full turns give +2 turns in the shuttle runs. (iii) return to an emptied cell: yes; by decay in the pairing-wall runs, by a forward return in the shuttle runs. The rotation is a 2-cycle, not a consolidation of the body.
- P6: the binary tree of c5ebf5e does not survive. Merges stop at disjoint pairs (count 2), and the decay adds return edges, so the history is a matching with return edges, not a binary tree. In the shuttle it is a 2-cycle between two cells.

## Seal scores
- P1 HIT: under the hop reading most transfers do not complete; the exception is R2 spherical, where r = 4 completes.
- P2 MISS: the chain reading did not allow completion beyond one hop.
- P3 HIT: recurrence and return to an emptied cell appear; P2 appears as a cycle.
- P4 HIT: closed loops appear.
- P5 HIT: the sphere does not accept everything automatically; predicted neither completes under the hop reading unless distances suffice, and only r = 4 under R2 spherical completes.
- P6 prediction HIT: return edges appear; stronger, the tree itself is lost.
- P7 HIT: R1 selection is the same under both phase readings.
- P8: wall reported as count 2.

## Remaining free choices
Completion reading, blocking of one or both hands, decay order, empty-hand direction rule, selection rule, tie-break, phase reading, body.
