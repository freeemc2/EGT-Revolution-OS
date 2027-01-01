# N-rock loops with empty-cell relays (2027-01-01, t203u)

Status: real 3D geometry. INCOMPLETE, never null. Active components: N-rock loop transfer (N >= 2 cells, relays included) over integer-length edges; exact loop closure under both phase readings separately (pi r/4 and pi r/2); merge E of the occupied loop members into one receiver; relay rule (emptied cells may take part again); full C(r) magnitude used only for tie-breaking; core reduction only as count conservation. P1, P3, P5 read off, not enforced. P2 and P6 tested.

Seal: PRESEAL.md sha256 dd8ed54fbb7dac4cc19763762f36e42aaae2344508fb9e69641a2f5527e331c4, read-only, verified before any file was read.
Conservative reading: each cell is a hand holding count 1; a loop is a closed simple cycle of at most 16 cells through any cells of the body, occupied or empty, using only integer-length edges, and it executes only if it holds at least 2 occupied cells and its total edge length is a multiple of 8 (P4) or 4 (spherical); on execution all occupied counts on the loop merge into one receiver, the largest count with ties to the smallest index, and empty relay cells carry nothing and stay at 0; nothing beyond the supplied rules and labeled assumptions is added.

Labels: relay eligibility SUPPLIED (603f1e4 acceptance rule, t198u decay-gate reading). Relay mechanics ASSUMPTION. Exact closure DERIVED (d124261): only integer-length edges close. L1 and L1' ASSERTED-candidate. L1' from Brian's Node-Swap Invariance paper (attachment 013b8a2e).

## Rules used
- Loop: closed simple cycle through any cells, occupied or empty, at most 16 cells. Must contain at least 2 occupied cells, otherwise nothing transfers.
- Completion: total edge length S multiple of 8 (P4) or 4 (spherical). Turns = S/8 or S/4.
- Execution: occupied members merge into the largest count, ties to smallest index. Relays stay at 0 and are not receivers. The second case "relay may receive" was not run.
- L1: shortest loop by cell count; ties by maximum sum |C| over edges; remaining ties by lexicographically smallest vertex set.
- L1': same, but among tied loops execute only if all tied choices give the same sorted count multiset; otherwise the tie is unresolved and the run stops.
- Search bound: loops up to 16 cells. Full enumeration of all cycles was replaced, for the late stages, by enumeration of cycles through the remaining occupied cells (each cycle counted once at its smallest occupied cell). Anything not finished within the 55 s per-run budget is reported as search incomplete, never as a stall.

## Results (L1)
| Body | Phase | Final occupied hands | Largest count | Consolidated? | Loops total | Relay loops | Obstruction |
|---|---|---|---|---|---|---|---|
| sphere 257 | P4 | 1 | 257 | yes | 244 | 111 before last step | none; last step is a 6-cell relay loop, S = 32, 4 turns |
| sphere 257 | spherical | 1 | 257 | yes | 256 | 63 before last step | none; last step is a 6-cell relay loop, S = 28, 7 turns |
| T1 s1 137 | P4 | 1 | 137 | yes | 126 | 55 | none |
| T1 s1 137 | spherical | 1 | 137 | yes | 136 | 38 before last step | none; last step N = 6, 858 closing loops |
| T2 s1 89 | P4 | 1 | 89 | yes | 80 | 39 | none |
| T2 s1 89 | spherical | 1 | 89 | yes | 88 | 26 before last step | none; last step N = 7 |
| T1 s2 261 | P4 | 1 | 261 | yes | 253 | 85 before last steps | none; two extra steps, N = 5 each |
| T1 s2 261 | spherical | 1 | 261 | yes | 260 | 43 before last steps | none; extra steps N = 5 then N = 6 |
| T2 s2 169 | P4 | 1 | 169 | yes | 159 | 50 before last step | none; last step N = 6 |
| T2 s2 169 | spherical | 1 | 169 | yes | 168 | 35 | none |

Every L1 run terminates with exactly one occupied hand holding the full body count. No run cycles. The stall of d124261 (11 to 29 occupied hands) clears completely once emptied cells may act as relays.

The first pass, which enumerated all cycles, stopped at the 55 s budget with 2 or 3 hands left on 7 of the 10 runs. Those stops were search limits, not stalls. Continuing from the saved state with the occupied-cell enumeration finished them: the remaining hands were joined by closing relay loops of 5, 6 or 7 cells. For the sphere, the 6-cell loops were found but not fully enumerated, which does not matter for the outcome: with only 2 occupied hands left, every loop with at least 2 occupied members contains both, so all choices give the same final state.

## L1' (node-swap tie reading)
L1' stops at the first unresolved tie in every run. At that point the tied loops lead to different sorted count multisets.
| Body | Phase | First unresolved tie at step | Occupied hands then |
|---|---|---|---|
| sphere 257 | P4 | 2 | 255 |
| sphere 257 | spherical | 2 | 255 |
| T1 s1 137 | P4 | 12 | 125 |
| T1 s1 137 | spherical | 3 | 134 |
| T2 s1 89 | P4 | 33 | 56 |
| T2 s1 89 | spherical | 3 | 86 |
| T1 s2 261 | P4 | 17 | 244 |
| T1 s2 261 | spherical | 3 | 258 |
| T2 s2 169 | P4 | 25 | 144 |
| T2 s2 169 | spherical | 4 | 165 |

Under L1' the process does not consolidate, because it refuses to choose among tied loops with different outcomes. This is a tie-rule stop, not a geometric obstruction.

## Component structure (DERIVED)
Integer-edge graph connected components:
| Body | Cells | Components | Smallest degree |
|---|---|---|---|
| sphere 257 | 257 | 1 | 20 |
| T1 s1 | 137 | 1 | 8 |
| T2 s1 | 89 | 1 | 8 |
| T1 s2 | 261 | 1 | 16 |
| T2 s2 | 169 | 1 | 15 |

Every body is connected, and no cell is isolated, including the teardrop tips. Disconnection is not the obstruction.

## Sphere versus teardrop
No difference. Under L1 the sphere and all four teardrops consolidate to one occupied hand, under both phase readings. Under L1' all of them stop at an unresolved tie.

## P2 and P6
- P2: built in. Completion is defined as loop closure, so each executed loop is a closed rotation by definition. The process terminates rather than cycling.
- P6: the merge history is an N-ary tree with one root, since all counts end in one hand. Loop sizes used: 2, 3, 4, 5, 6, 7 cells. Relay cells are pass-through nodes that hold no count and are not merge children; they route the loop but do not add branches.

## Emergent integers (raw)
Loops total under L1: sphere 244 (P4), 256 (spherical); T1 s1 126, 136; T2 s1 80, 88; T1 s2 253, 260; T2 s2 159, 168. Each equals n - 1 minus the extra merges inside loops with more than 2 occupied members, so the loop count is below n - 1.
Reference observation: before its last step, the sphere under the spherical reading had accumulated 402 turns in total. 402 is an old reference number; this is recorded only as a coincidence, not a target. After the last step (7 turns) the total is 409.

## Seal scores
- PA HIT: relays clear the stall completely.
- PB HIT: the integer-edge graph is connected on the sphere.
- PC HIT: teardrop tip cells are not isolated; all teardrop graphs are connected.
- PD HIT: the sphere consolidates fully under L1.
- PE not triggered: no stall remains under L1.
- PF HIT: sphere and teardrop behave alike.
- PG HIT: P2 built in; P6 is an N-ary tree with one root, relays as pass-through nodes.

## Remaining free choices
Tie rule (L1 index tie-break versus L1' node-swap), whether a relay may receive, loop length bound 16, receiver rule, phase reading, body.
