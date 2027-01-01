# Single teardrop, pairwise C(r)-selected merges (2027-01-01)

Status: real 3D geometry. INCOMPLETE. Active: pairwise merge E(a,b) = (a+b, 0), full C(r) across all pairs of occupied cells with both phase readings separately, core reduction identity and conservation, P6 as a structural check. P1, P2, P3 and P5 roles are read off, not enforced. INCOMPLETE, never null.

Sealed before computing: PRESEAL.md, sha256 68c9d68902bc41c5d9f51d7cde8b49dca5e5861bbf566c0e13f54af6e28d8a07. Conservative reading: each cell is a hand holding count 1; one move merges two nonzero hands; the next pair is chosen by the stated candidate rule on full C(r), ties broken by the lexicographically smallest index pair; a role counts as exhibited only if the counts force it. Bodies SUPPLIED/assumption: T1 stretch 1 (137 cells), T2 stretch 1 (89), T1 stretch 2 (261), T2 stretch 2 (169). Rules ASSERTED-candidate. R4 read as max |C| times count sum (assumption).

## Results
- Every run makes n - 1 merges and ends with count n in one cell. Every merge node has exactly two children, so the history is a binary tree in all 64 runs.
- R1 and R2 give shallow unbalanced trees (T1 stretch 1: R1 depth 3 to 16 forward, 3 to 23 reverse; R2 depth 3 to 22 forward).
- R3 and R4 give identical sequences in all 16 cases and produce chains: maximum depth n - 1, minimum depth 1.
- Ties are common (131 of 136 merges for T1 stretch 1, R1), so the index tie-break decides most merges.
- lambda = 0.001 scales every score equally and drops out of pair selection.
- R1 ignores phase, so its tree is the same under both phase readings; R2 depends on phase.
- Location, T1 stretch 1 forward: R1 and R3 start near the tip (first ten merges mean axial position 1.7 and 1.05, tip at 0, nose end at 8). R1 mean pair distance 2.449 is a reference observation only. Body cell count 137 is a reference observation only.

## P2 tests
- State recurrence: none. Occupied hands fall by exactly one per merge and E empties a hand.
- Return to an emptied cell: none; emptied hands are ineligible.
- Phase closure: prefix sums of selected-pair phases reach whole turns only under R2 (T1 stretch 1 spherical: 60 forward, 69 reverse); none under R1 or R3/R4. This is accumulation, not a return, and the totals are not integers.

## Verdicts
(a) P6: yes, but built in by pairwise merging, not emergent; the shape depends on the rule.
(b) P2: does not appear on its own. Irreversible emptying rules out recurrence and return; R2 phase accumulation reaches whole turns but is not a return.

## Seal scores
PA HIT. PB HIT. PC HIT. PD PARTIAL. PE HIT. PF MISS (direction changes depth: T1 stretch 1 R1 depth 16 forward vs 23 reverse).

Remaining free choices: selection rule, tie-break, direction convention, R4 reading, eligibility of emptied hands, body profile and stretch, phase reading.
