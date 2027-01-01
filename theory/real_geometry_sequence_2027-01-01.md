# Real 3D lattice geometry sequence (2027-01-01)

Status: real 3D geometry. INCOMPLETE. Active: lattice bodies, stepwise approach one lattice step per count, merge on newly overlapping cells, cumulative carried state, phase of C(r) at every newly merged cell with both rates separately, core reduction identity and conservation. P1 and P3 roles are exhibited by the counts; P2 and P6 are not. INCOMPLETE, never null.

Sealed before computing: PRESEAL.md, sha256 b0b32334...a920c. Conservative reading: no canon search for readings; no static snapshots; real 3D lattice geometry stepped one lattice step per count with carried state; postulate roles read off the cells. Assumptions: cell membership by cell centre inside or on the surface; ratio one half; teardrop nose radius equal to sphere radius; stretch 1, 2, 4; one count per shared lattice cell.

## Break recorded
The first implementation identified cells by laboratory lattice site. Since the second body moves, the cumulative count exceeded body sizes and hand counts went negative in 76 of 580 rows. Fixed by identifying each body's cells in its own frame.

## Summary
| Rate | Contact | Case | Cells A | Cells B | Max cumulative, A receives | Max cumulative, B receives |
|---|---|---|---|---|---|---|
| spherical | sphere-sphere | equal | 257 | 257 | 257 | 257 |
| spherical | sphere-sphere | ratio one half | 257 | 33 | 93 | 33 |
| spherical | nose-to-tip | T1 stretch 1, 2, 4 | 257 | 136+1, 261, 517 | 189 | 136+1, 261, 517 |
| spherical | nose-to-tip | T2 stretch 1, 2, 4 | 257 | 89, 169, 337 | 149 | 89, 169, 337 |
| flat | sphere-sphere | equal | 2109 | 2109 | 2109 | 2109 |
| flat | sphere-sphere | ratio one half | 2109 | 257 | 729 | 257 |
| flat | nose-to-tip | T1 stretch 1, 2, 4 | 2109 | 1061, 2141, 4297 | 1601 | 1061, 2141, 4297 |
| flat | nose-to-tip | T2 stretch 1, 2, 4 | 2109 | 645, 1293, 2581 | 1249 | 645, 1293, 2581 |

The receiver matters: with the fixed sphere receiving, the cumulative counts its cells ever overlapped and can exceed the moving body's cell count; with the moving body receiving, it ends at that body's cell count. The cumulative count exceeds the snapshot overlap once the overlap shrinks, and the reverse approach differs from the forward approach at almost every position while final totals agree. T1 and T2 differ. Contact powers: observation only; no clean power and no fit.

## Postulate roles
| Postulate | Exhibited | Label |
|---|---|---|
| P1 two states | claimed versus unclaimed cells partition every body | partition DERIVED-from-sequence; identification with the two states ASSERTED-candidate |
| P2 transfer as rotation | no count closes a cycle; missing a rule returning transferred cells | not exhibited |
| P3 invariant | body cells equal claimed plus unclaimed at every step | DERIVED-from-sequence |
| P6 binary tree | each step merges a set of cells at once; missing a pairwise merge order | ASSERTED-candidate |

## Seal scores
Q1 HIT. Q2 PARTIAL. Q3 HIT. Q4 MISS. Q5 HIT. Q6 not established. Q7 PARTIAL.

Remaining free choices: receiver, cell identity frame, boundary membership, ratio and stretch, phase rate, approach direction. Old constants were reference points only.
