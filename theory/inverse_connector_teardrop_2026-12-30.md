# t169u — Target-free inverse-connector rerun, teardrop frame

Date: 2026-12-30 (ET). Pre-seal: `PRESEAL.md`, sealed 2026-12-30 07:08:07 EST, sha256 `fd86940931c91b33cf03bb35ea43a5be3f44e7b8ea35a388b9105bed9d079b44` (unchanged, read-only).
Hard rule applied: teardrop/stretched-sphere is the only frame. Old flat-frame numbers and external ratios are reference points only. Nothing here is fitted, tuned, solved for, or null-tested against them. The t167u items that solved the nose radius against an old reference value, and that set A to the square root of a reference value, are dropped.
Conservative reading (stated before the work): a = R_n = 5/2 is kept as the P4-derived nose scale (DERIVED from d|C|/dr = 0, not an old-number target); A stays symbolic; where a magnitude needs A, the result is a function of A and the sim ratio appears only as a labeled reference-point evaluation in a separate column.

Labels: MEASURED (read from a file or computed output), DERIVED, FITTED, EMPIRICAL INPUT, SUPPLIED, ASSUMED.

Scripts (all under 60 s): `targetfree_fixedpoints.py` (exact sympy; baseline, (ii), (i-b); 163/10 s), `targetfree_ia_ic.py` + `ic_only.py` ((i-a), (i-n) roots; Gauss-Legendre slices checked against exact values to 1e-9; selected roots re-checked with exact sympy overlap, residual < 1e-14), `targetfree_gravity.py` (compact support, exact series), `targetfree_gravity2.py` ((ii) force ratios and slopes), `targetfree_gravity3.py` (exact scaled cases, timed out after the spheroid; superseded by `targetfree_gravity4.py`, numeric slices, 9/10 s).

## Results first

1. **Self-consistent A\* (DERIVED).** Every implementation that has a fixed point gives one positive A\* per base-fixed (s, k, h), except where none exists (listed below). A\* depends on (s, k, h) and on the implementation. Ranges on the base-fixed grid:
   - (i-a) tail scaled about its tip, h fixed: 78939/50000000000 … 2370623/1000000; maximum 237062275872871/100000000000000 at ell = 1/A^(1/3), spheroid s = 2, h = 5. Seven cases have no positive root in [10⁻⁶, 10³]: ell = 1/A, T2 s = 1 and s = 6/5 at h = 1 and 5/2, and T2 s = 2 at h = 1, 5/2, 5.
   - (i-b) similarity (tail, nose and h scaled by ell): closed forms A\* = (V0/a³)^(1/4) for ell = 1/A, (V0/a³)^(2/5) for ell = 1/sqrt(A), sqrt(V0/a³) for ell = 1/A^(1/3). Range 33853/1000000 … 2046653/1000000; maximum ((4/3)·Hc)^(1/2) = 102332670794649/50000000000000 at the sphere, h = 5, ell = 1/A^(1/3).
   - (i-n) nose scaled, tail unscaled, h fixed: 231/200000 … 2046653/1000000; maximum 102332670794649/50000000000000. Where the scaled nose is engulfed by the tail (h = 5), A\* is fixed by the nose volume alone and is the same for several profiles: ((4/3)·Hc)^(1/4) = 71530647555663/50000000000000 for ell = 1/A, ((4/3)·Hc)^(2/5) = 44337933981517/25000000000000 for ell = 1/sqrt(A), ((4/3)·Hc)^(1/2) = 102332670794649/50000000000000 for ell = 1/A^(1/3).
   - (ii) weighted split W = A·V_nose + V_tail/A: closed form A\* = sqrt(v_t/(1 − v_n)), v = V/a³. Range 33707/1000000 … 2046653/1000000; maximum sqrt((4/3)·Hc) = 102332670794649/50000000000000 at the sphere, h = 5, under the exact tie rule (see correction). No positive solution for spheroid s = 6/5 and s = 2 at h = 5 (v_n = 1809583/1000000 and 1085983/1000000 ≥ 1).
   - (iii) ratio A², product A·(1/A) = 1 for every A: geometry selects no A\* (DERIVED).
2. **Correction to t167u (DERIVED).** t167u reported the (ii) sphere h = 5 fixed point as 8494249/1000000. At h = 5 the sphere tail and the nose sphere coincide, so every slice is a tie between nose-bounded and tail-bounded. The exact routine assigns ties to the tail (strict <): v_n = 0, v_t = (4/3)·Hc, A\* = sqrt((4/3)·Hc) = 102332670794649/50000000000000. A symmetric half/half tie gives v_n = (2/3)·Hc = 418879/200000 ≥ 1, so no positive solution. The floating-point routine split the tie unevenly (v_n = 59699/62500, v_t = 3233607/1000000) and produced 8494249/1000000, which is a tie-breaking artifact, not a derived value. The exact sympy routine also returns V < 0 for very large tails when given binary floats; with rational input it agrees with the numeric routine (tiny root below, residual −99/5000000000000).
3. **Gravity with the connector (DERIVED).** Every implementation keeps compact support: V = 0 at gap D = 1/2 for baseline, (i-a), (i-b), (i-n); (ii) and (iii) only reweight slices of the same overlap. Near-contact leading powers of F in h stay 1 (k = 0), 2 (k = 1/2), 3 (k = 1) in every implementation. The derived falloff is: F = 0 outside contact, F → 0 at first contact as a positive power of h, F rising with penetration until engulfment or pass-through, where the scaled cases drop to 0 or turn negative. No implementation gives a D⁻² falloff.
4. **Magnitude factors as functions of A (DERIVED, near contact, ell = 1/A):**
   - (ii) sphere: (A + 1/A)/2 for all h (slice symmetry). Spheroid s = 2: (A + 2/A)/3 for all h. T1 s = 2: → 1/A as h → 0, rising with h. T2 s = 2: → 1/A as h → 0, rising with h.
   - (i-a) k = 0: ell(1 + s)/(ell + s); sphere s = 1: 2/(A + 1). (i-n) k = 0: ell(1 + s)/(1 + ell·s). (i-b) k = 0: ell = 1/A.
   - T1 (k = 1/2): → 1 for (i-a), (i-b), (i-n) (tip coefficient a²/q² is scale-invariant).
   - T2 (k = 1): → A for (i-a) and (i-b), → 1 for (i-n) (tip coefficient a²/(2q³) scales as 1/ell).
   - similarity (i-b′, h scaled too): F = ell²·F0(h/ell), factor 1/A².
   - (iii) product: factor 1. (iii′) ratio weight on the overlap: 1/A².

## 1. Fixed points

(i-n) is the implementation called i-nose in the run scripts: nose scaled, tail unscaled. q is the tail axial half-length. ell is the scale factor. Hc is the geometric circle constant.

Setup: tail body (profile k, stretch s, a = 5/2), tip at z = s·a; nose sphere R_n = 5/2; penetration h = −D, D = tip-to-nose-apex gap. Self-consistency A = (connector overlap)/a³, a³ = 125/8 (SUPPLIED normalisation). Base-fixed s ∈ {1, 6/5, 2}, h ∈ {1, 5/2, 5}, k ∈ {0, 1/2, 1} (ASSUMED). Connector (SUPPLIED): nose factor A, tail factor 1/A.

### Baseline (no connector), exact V/a³ (DERIVED)
| profile | h=1 | h=5/2 | h=5 |
|---|---|---|---|
| sphere s=1 | 58643062867/250000000000 | 1308996939/1000000000 | 418879020479/100000000000 = (4/3)·Hc |
| spheroid s=6/5 | 214632225369/1000000000000 | 121163353031/100000000000 | 398108159959/100000000000 |
| spheroid s=2 | 3202097401/20000000000 | 93084226773/100000000000 | 162897396853/50000000000 |
| T1 s=1 | 93440961503/2000000000000 | 246098383703/500000000000 | 209439510239/100000000000 |
| T1 s=6/5 | 70138473081/2000000000000 | 49200983383/125000000000 | 192205879353/100000000000 |
| T1 s=2 | 14554690061/1000000000000 | 188200234649/1000000000000 | 56132073991/50000000000 |
| T2 s=1 | 796917073193/100000000000000 | 195189132707/1000000000000 | 3926990817/3125000000 |
| T2 s=6/5 | 3800074893/781250000000 | 132295034667/1000000000000 | 53388593521/50000000000 |
| T2 s=2 | 57302586301/50000000000000 | 188165924989/5000000000000 | 85208363961/200000000000 |

### (i-a) and (i-n): A\* (DERIVED; roots of A − V(ell(A))/a³, 15 digits; search range [10⁻⁶, 10³])

### (i-a)
| profile | lam=1/A, h=1 | lam=1/A, h=5/2 | lam=1/A, h=5 | lam=1/sqrt(A), h=1 | lam=1/sqrt(A), h=5/2 | lam=1/sqrt(A), h=5 | lam=1/A^(1/3), h=1 | lam=1/A^(1/3), h=5/2 | lam=1/A^(1/3), h=5 |
|---|---|---|---|---|---|---|---|---|---|
| sphere s=1 | 171960283697443/500000000000000 | 58653446198459/50000000000000 | 71530647555663/50000000000000 | 151293217552841/500000000000000 | 122508756207739/100000000000000 | 44337933981517/25000000000000 | 283987067416963/1000000000000000 | 124865429424911/100000000000000 | 102332670794649/50000000000000 |
| spheroid s=6/5 | 332433375836109/1000000000000000 | 28000653314979/25000000000000 | 149732978550457/100000000000000 | 287355787680773/1000000000000000 | 57719320298707/50000000000000 | 47692265261847/25000000000000 | 8352167496351/31250000000000 | 117013024006093/100000000000000 | 224199648655917/100000000000000 |
| spheroid s=2 | 11875339409801/40000000000000 | 959615176612623/1000000000000000 | 165588399647721/100000000000000 | 30282385853071/125000000000000 | 949082670312961/1000000000000000 | 6556357594431/3125000000000 | 54687856160589/250000000000000 | 944202616185261/1000000000000000 | 237062275872871/100000000000000 |
| T1 s=1 | 519678339728601/10000000000000000 | 11060332352393/20000000000000 | 120299730220667/100000000000000 | 510399217876731/10000000000000000 | 265358096942099/500000000000000 | 134407482121259/100000000000000 | 502651368386343/10000000000000000 | 260241478791909/500000000000000 | 72360125455827/50000000000000 |
| T1 s=6/5 | 386611843309441/10000000000000000 | 223867999564033/500000000000000 | 125909924908341/100000000000000 | 380910224948897/10000000000000000 | 214289732194527/500000000000000 | 7228795655179/5000000000000 | 375771497375693/10000000000000000 | 419465907933829/1000000000000000 | 15735109556343/10000000000000 |
| T1 s=2 | 77942693591629/5000000000000000 | 214312966618163/1000000000000000 | 108327155639921/100000000000000 | 19343892280913/1250000000000000 | 103267770438677/500000000000000 | 109978555506963/100000000000000 | 153454940989869/10000000000000000 | 50542791916607/250000000000000 | 1729030761261/1562500000000 |
| T2 s=1 | none | none | 1654331320317/1562500000000 | 100579652725941/1000000000000000000 | 23585787970323/250000000000000 | 27392013326183/25000000000000 | 3891292858037/4000000000000000 | 68554177460529/500000000000000 | 112099824327959/100000000000000 |
| T2 s=6/5 | none | none | 52303899342003/50000000000000 | 168878955288609/5000000000000000000 | 203160806628843/5000000000000000 | 52792394984861/50000000000000 | 434787948549009/1000000000000000000 | 188448235583733/2500000000000000 | 52981946203421/50000000000000 |
| T2 s=2 | none | none | none | 31575591662763/20000000000000000000 | 117452609368521/50000000000000000 | 155771945606149/500000000000000 | 221670641446073/5000000000000000000 | 7806202447463/781250000000000 | 362867448375471/1000000000000000 |

### (i-n)
| profile | lam=1/A, h=1 | lam=1/A, h=5/2 | lam=1/A, h=5 | lam=1/sqrt(A), h=1 | lam=1/sqrt(A), h=5/2 | lam=1/sqrt(A), h=5 | lam=1/A^(1/3), h=1 | lam=1/A^(1/3), h=5/2 | lam=1/A^(1/3), h=5 |
|---|---|---|---|---|---|---|---|---|---|
| sphere s=1 | 171960283697443/500000000000000 | 58653446198459/50000000000000 | 71530647555663/50000000000000 | 151293217552841/500000000000000 | 122508756207739/100000000000000 | 44337933981517/25000000000000 | 283987067416963/1000000000000000 | 124865429424911/100000000000000 | 102332670794649/50000000000000 |
| spheroid s=6/5 | 77097442928949/250000000000000 | 22565889982533/20000000000000 | 71530647555663/50000000000000 | 273626107585771/1000000000000000 | 29031087010969/25000000000000 | 44337933981517/25000000000000 | 257652007788643/1000000000000000 | 117565397788343/100000000000000 | 102332670794649/50000000000000 |
| spheroid s=2 | 53608584165801/250000000000000 | 948739455937841/1000000000000000 | 71530647555663/50000000000000 | 196038047050217/1000000000000000 | 235312932324121/250000000000000 | 44337933981517/25000000000000 | 93373354062361/500000000000000 | 469094082971771/500000000000000 | 102332670794649/50000000000000 |
| T1 s=1 | 281274108911059/5000000000000000 | 557369908387337/1000000000000000 | 71530647555663/50000000000000 | 5415223146359/100000000000000 | 265605972891887/500000000000000 | 35466476597581/20000000000000 | 5258903555359/100000000000000 | 65013811781061/125000000000000 | 195628479563651/100000000000000 |
| T1 s=6/5 | 50567771674923/1250000000000000 | 447794097556573/1000000000000000 | 71530647555663/50000000000000 | 394392711032709/10000000000000000 | 426671624224239/1000000000000000 | 10530120031501/6250000000000 | 38594052598843/1000000000000000 | 417414511266143/1000000000000000 | 178514310428451/100000000000000 |
| T1 s=2 | 77413924443089/5000000000000000 | 207163782675831/1000000000000000 | 110144930475769/100000000000000 | 153736198859879/10000000000000000 | 201072826921427/1000000000000000 | 11119147393617/10000000000000 | 152512084597983/10000000000000000 | 197822902922553/1000000000000000 | 111545282883669/100000000000000 |
| T2 s=1 | 105503248964237/12500000000000000 | 225136856356149/1000000000000000 | 123893409550809/100000000000000 | 839780756997847/100000000000000000 | 215067900112307/1000000000000000 | 31359800574323/25000000000000 | 834201752777963/100000000000000000 | 10496094454791/50000000000000 | 62800897570897/50000000000000 |
| T2 s=6/5 | 504111963744113/100000000000000000 | 18534572730819/125000000000000 | 105730607472761/100000000000000 | 251442434810289/50000000000000000 | 143571309997291/1000000000000000 | 26555727356097/25000000000000 | 501034666325443/100000000000000000 | 140846401010193/1000000000000000 | 1330004730459/1250000000000 |
| T2 s=2 | 23121886581819/20000000000000000 | 392024199133391/10000000000000000 | 450157513701169/1000000000000000 | 11557602071833/10000000000000000 | 97333584863153/2500000000000000 | 440659995422949/1000000000000000 | 115503957022053/100000000000000000 | 193488701555237/5000000000000000 | 436511450235603/1000000000000000 |

Notes (DERIVED):
- Every case with a root has exactly one root in the search range (count 1). So each implementation gives a unique A\* per (s, k, h, ell), not a family, except where no root exists.
- Roots below 10⁻³ that the t167u search (start 10⁻³) listed as "none": (i-a) ell = 1/sqrt(A), T2 h = 1: 5029/50000000 (s = 1), 168879/5000000000 (s = 6/5), 78939/50000000000 (s = 2). The last was checked with the exact sympy overlap at rational input: V/a³ = 78939970866243/50000000000000000000, residual −99/5000000000000.
- Selected roots checked against exact sympy overlap: (i-a) ell = 1/A^(1/3), spheroid s = 2, h = 5: 237062275872871/100000000000000, residual 31/5000000000000000; ell = 1/sqrt(A) same case: 6556357594431/3125000000000, residual 63/10000000000000000.
- Bound (DERIVED): in (i-a) the nose radius stays a, so overlap ≤ nose volume and A\* = V/a³ ≤ (4/3)·Hc = 418879020479/100000000000. In (i-n) the overlap ≤ scaled nose volume = ell³·((4/3)·Hc)a³, so A\* ≤ ((4/3)·Hc)^(1/4) = 71530647555663/50000000000000 (ell = 1/A), ((4/3)·Hc)^(2/5) = 44337933981517/25000000000000 (ell = 1/sqrt(A)), ((4/3)·Hc)^(1/2) = 102332670794649/50000000000000 (ell = 1/A^(1/3)), with equality when the scaled nose lies inside the tail.

### (i-b) similarity, closed forms (DERIVED)
A = ell³·V0/a³. ell = 1/A ⇒ A⁴ = V0/a³; ell = 1/sqrt(A) ⇒ A^(5/2) = V0/a³; ell = 1/A^(1/3) ⇒ A² = V0/a³.

| profile | ell=1/A: h=1, 5/2, 5 | ell=1/sqrt(A): h=1, 5/2, 5 | ell=1/A^(1/3): h=1, 5/2, 5 |
|---|---|---|---|
| sphere s=1 | 173983942483/250000000000, 53481633321/50000000000, 143061295111/100000000000 | 3499376507/6250000000, 111371854769/100000000000, 88675867963/50000000000 | 484326595871/1000000000000, 28602851027/25000000000, 204665341589/100000000000 |
| spheroid s=6/5 | 13612996341/20000000000, 52458132433/50000000000, 70626921113/50000000000 | 540353503173/1000000000000, 107981290463/100000000000, 173780255631/100000000000 | 9265683469/20000000000, 55037113167/50000000000, 39905295887/20000000000 |
| spheroid s=2 | 632559140389/1000000000000, 982243184117/1000000000000, 67174746981/50000000000 | 120143927703/250000000000, 485870400661/500000000000, 32078027223/20000000000 | 400131066089/1000000000000, 120600209093/125000000000, 564055829/312500000 |
| T1 s=1 | 58114812207/125000000000, 20939904561/25000000000, 120299730221/100000000000 | 146815843813/500000000000, 188276237799/250000000000, 134407482121/100000000000 | 216149209463/1000000000000, 350783682419/500000000000, 4522507841/3125000000 |
| T1 s=6/5 | 108186130221/250000000000, 792074337069/1000000000000, 58872390603/50000000000 | 52360106377/200000000000, 86086593143/125000000000, 129869350107/100000000000 | 37453564071/200000000000, 156845438861/250000000000, 138638335013/100000000000 |
| T1 s=2 | 173668376641/500000000000, 164662630421/250000000000, 102934336903/100000000000 | 184162492709/1000000000000, 512681993361/1000000000000, 52368054291/50000000000 | 6032141009/50000000000, 86764101943/200000000000, 105954777137/100000000000 |
| T2 s=1 | 74695302687/250000000000, 664681985641/1000000000000, 211754409/200000000 | 28946445923/200000000000, 520214261117/1000000000000, 21913610661/20000000000 | 892702118959/10000000000000, 110450535509/250000000000, 14012478041/12500000000 |
| T2 s=6/5 | 264089133359/1000000000000, 603095219649/1000000000000, 2033057279/2000000000 | 118795735361/1000000000000, 3478623673/7812500000, 102657666991/100000000000 | 139486140717/2000000000000, 363723843963/1000000000000, 103333047493/100000000000 |
| T2 s=2 | 91996447947/500000000000, 440446074683/1000000000000, 807910137797/1000000000000 | 133263643669/2000000000000, 13464753107/50000000000, 710854787101/1000000000000 | 169266928697/5000000000000, 757784159/3906250000, 130543758151/200000000000 |

Reading (ASSUMED): (i-b) is the similarity case of t167u, with h scaled by ell as well. With h held fixed and tail + nose scaled, the gravity curves differ (section 2).

### (ii) weighted split (DERIVED, exact)
| profile | h=1 | h=5/2 | h=5 |
|---|---|---|---|
| sphere s=1 | 364513270530167/1000000000000000 = sqrt(14Hc/(375 − 14Hc)) | 17204392536751/12500000000000 = sqrt(5Hc/(24 − 5Hc)) | 102332670794649/50000000000000 = sqrt((4/3)·Hc) (tie → tail) |
| spheroid s=6/5 | 72035669811523/200000000000000 | 60643920152373/50000000000000 | none (v_n = 1809583/1000000 ≥ 1) |
| spheroid s=2 | 167894365637169/500000000000000 | 474270651535061/500000000000000 = 4sqrtHc/sqrt(81 − 8Hc) | none (v_n = 1085983/1000000 ≥ 1) |
| T1 s=1 | 197121261760421/1000000000000000 | 645362203640531/1000000000000000 | 72360125455827/50000000000000 = sqrt((2/3)·Hc) |
| T1 s=6/5 | 6980579119551/40000000000000 | 579837429200231/1000000000000000 | 156221181034521/100000000000000 |
| T1 s=2 | 117008742102107/1000000000000000 | 206255720695107/500000000000000 | 107173818905897/100000000000000 |
| T2 s=1 | 86792250153157/1000000000000000 | 409362871691887/1000000000000000 | 112099824327959/100000000000000 = sqrt((2/5)·Hc) |
| T2 s=6/5 | 342618190511343/5000000000000000 | 85784460248621/250000000000000 | 103979136550651/100000000000000 |
| T2 s=2 | 67413091647581/2000000000000000 | 190096108128563/1000000000000000 | 158347599645739/250000000000000 |

Closed forms: sphere h = 1: V = 7Hc/6, split 7Hc/12 + 7Hc/12; sphere h = 5/2: V = 625Hc/96, split 625Hc/192 + 625Hc/192; sphere h = 5: V = 125Hc/6, tie. Teardrop splits are algebraic (crossing roots of cubics for T1, quartics for T2); exact expressions are in `targetfree_fixedpoints.out`.
Structure (DERIVED): A\* exists only when v_n < 1, because A = A·v_n + v_t/A ⇒ A²(1 − v_n) = v_t. On this grid the largest (ii) value is sqrt((4/3)·Hc), the same as the largest (i-b) and (i-n) values. The formula is unbounded as v_n → 1 from below, but no grid point lies in that range.

### (iii) (DERIVED)
Nose/tail ratio A/(1/A) = A²; product A·(1/A) = 1 for every A. The product carries no value of A, and the geometry selects none.

## 2. Gravity with the connector

F(D) = −dV/dD, identified with force (SUPPLIED). h = −D.

### Compact support (DERIVED)
V at gap D = 1/2: 0 for baseline, (i-a), (i-b), (i-n), all four profiles. (ii) and (iii) weight slices of the same overlap, so they are 0 wherever V = 0. The connector does not extend the support.

### Near-contact exponents (DERIVED, exact series and exact small-h values)
| case | V leading power | F leading power |
|---|---|---|
| k = 0 sphere, spheroid | 2 (V = Hch²(15 − h)/12 sphere; Hch²(45 − 2h)/54 spheroid s = 2) | 1 |
| k = 1/2 T1 | 3 (exponent estimate 7499/2500 at h = 1/256…1/512) | 2 |
| k = 1 T2 | 4 (estimate 19999/5000) | 3 |

Small-h slope of F0 between h = 1/4096 and 1/2048: sphere 24999/25000, spheroid s = 2 49999/50000, T1 s = 2 199993/100000, T2 s = 2 74999/25000 (MEASURED from computation, consistent with the exact exponents).

Weighted split (ii): nose-bounded fraction of V at h = 1/64 … 1/512 is 1/2 (sphere) and 1/3 (spheroid s = 2), constant; for T1 s = 2 it halves with each halving of h (∝ h), for T2 s = 2 it quarters (∝ h²). So near contact W → V/2·(A + 1/A) (sphere), W → (A/3 + 2/(3A))V (spheroid s = 2), and W → V/A (T1, T2). The leading powers of F are unchanged: 1, 1, 2, 3.

Scaled cases: on the shrunken scale the leading powers are the same (slopes at h/scale = 1/64 → 1/32: sphere (i-a) 977/1000, T1 (i-a) 1977/1000, T2 (i-a) 2977/1000, rising toward 1, 2, 3 as h shrinks).

### Force ratios and slopes
Gradient-only and (ii), h grid 1/8 … 4:

| profile | F0 slopes (FITTED) | F(ii)/F0 as function of A (DERIVED) | F(ii)/F0 at sim ratio (reference-point column) | (ii) slopes at sim ratio (FITTED) |
|---|---|---|---|---|
| sphere s=1 | 1227/1250 → 2321/5000 | (A + 1/A)/2 = (A² + 1)/(2A), all h | 2010827/10000, all h | same as F0 |
| spheroid s=2 | 4939/5000 → 279/400 | (A + 2/A)/3 = (A² + 2)/(3A), all h | 16757/125, all h | same as F0 |
| T1 s=2 | 393/200 → 289/200 | A·(dV_n/dh)/F0 + (dV_t/dh)/(A·F0); → 1/A as h → 0 | 606/125 (h = 1/8) → 338/5 (h = 4) | 29137/10000 → 439/250 |
| T2 s=2 | 14903/5000 → 5899/2500 | same form; → 1/A as h → 0 | 4757/50000 (h = 1/8) → 4171/100 (h = 4) | 2463/500 → 17517/5000 |

Nose-part share (dV_n/dh)/F0 (DERIVED): T1 s = 2: 2441/100000000 at h = 1/4096, 241/20000 at 1/8, 1681/10000 at 4. T2 s = 2: 1821/1000000000000 at 1/4096, 23/100000 at 1/8, 10371/100000 at 4. So for the teardrops the weighted force tends to F0/A at contact and the nose-weighted part grows with h; at finite h and large A that growth steepens the FITTED slope (T2 about 49/10 near h = 1/8 at the sim ratio), but the leading exponent at h → 0 stays 2 (T1) and 3 (T2).

Scaled implementations, ell = 1/A at the sim ratio (reference-point evaluation), h in fractions of the shrunken scale (MEASURED from computation):

| profile | impl | slopes d ln F / d ln h (FITTED) | F/F0 near contact (h = scale/4096) |
|---|---|---|---|
| sphere s=1 | (i-a) | 977/1000, 9529/10000, 9009/10000, 1557/2000, 521/1250, −883/1250, −115049/5000, then F = 0 | 4959569/1000000000 → 2/(A+1) = 4960773/1000000000 |
| sphere s=1 | (i-b) h fixed | 4943/5000 … 5503/10000, −5253/50, then F ≤ 0 | 2486251/1000000000 → 1/A = 1243277/500000000 |
| spheroid s=2 | (i-a) | 977/1000 … 4159/10000, −177/250, −230119/10000, then 0 | 1862147/500000000 → ell(1+s)/(ell+s) |
| spheroid s=2 | (i-n) | 9771/10000 … 2093/5000, −3517/5000, −115027/5000, then 0 | 3710477/500000000 → ell(1+s)/(1+ell·s) |
| T1 s=2 | (i-a) | 19769/10000, 9763/5000, 19003/10000, 8887/5000, 14151/10000, 1459/5000, −220129/10000, then 0 | 2499391/2500000 → 1 |
| T1 s=2 | (i-b) h fixed | 19779/10000 … 12911/10000, −101/250, then F ≤ 0 | 9997567/10000000 → 1 |
| T2 s=2 | (i-a) | 29769/10000, 29527/10000, 7251/2500, 1111/400, 6037/2500, 807/625, −13134/625, then 0 | 4020651/10000 → A |
| T2 s=2 | (i-b) h fixed | 14941/5000 … 597/500, then F ≤ 0 | 201057/500 → A |
| T2 s=2 | (i-n) | 3 … 3321/1250 | 1 → 1 |

Near-contact factors at A = 10 and A = 100 confirm the A-dependence (MEASURED from computation): sphere (i-a) 1817837/10000000 and 1979727/100000000 vs 2/(A+1) = 909091/5000000 and 990099/50000000; spheroid s = 2 (i-a) 714139/5000000 and 1492179/100000000 vs ell(1+s)/(ell+s) = 1428571/10000000 and 1492537/100000000; spheroid s = 2 (i-n) 624899/2500000 and 2940489/100000000 vs ell(1+s)/(1+ell·s) = 1/4 and 367647/12500000; T2 s = 2 (i-a) 9997803/1000000 and 9997583/100000 → A; T1 all ≈ 1.

Engulfment (DERIVED): for (i-a), once h ≥ shrunken tail length L = 2ell·s·a, the shrunken tail is wholly inside the nose, V = tail volume (sphere: 10062417/10000000000000 at h = L and at h = L + 1), so F = 0 beyond. For (i-b) with h fixed, the bodies pass through each other and F turns negative before V returns to 0.

Similarity check (DERIVED): V at penetration ellh with all three scaled by ell equals ell³V0(h) to 1/2500000000000000 for all four profiles. If h is not scaled, the shrunken bodies at h = 5/2 do not overlap (V = 0).

### Derived falloff (DERIVED)
With the inverse connector, F(D) is zero for every positive gap, starts from zero at first contact as h¹, h² or h³ by shape class, and stays nonzero only over the contact range (shrunken to about 2q/A or 2a/A when a body is scaled by 1/A). The FITTED slopes are positive while F rises and negative only where F falls to zero at engulfment or pass-through. The functional form is not D⁻². As in t166u, a D⁻² law needs an added postulate (conserved flux through closed surfaces, SUPPLIED); the connector changes magnitudes and contact ranges, not the support.

Magnitude factors, reference-point column at the sim ratio (EMPIRICAL INPUT, reference only): 1/A = 2486553959/1000000000000; 1/A² = 6182950593/1000000000000000; (A + 1/A)/2 = 201082743277/1000000000; 2/(A + 1) = 496077269/100000000000; (A + 2/A)/3 = 33513997759/250000000. No comparison with external ratios (10^36, 10^39 type) is made, and no exponent n is fitted.

## 3. Seal scores (PRESEAL 2026-12-30 07:08:07 EST)

| ID | Score | Evidence |
|---|---|---|
| T1 | HIT | All existing A\* are finite and positive, and change with (s, k, h): e.g. (ii) sphere 364513/1000000 → 1376351/1000000 → 2046653/1000000 for h = 1, 5/2, 5. Some (i-a) T2 cases have no positive root. |
| T2 | HIT | (i-a) max 2370623/1000000, (i-b) max 2046653/1000000, (i-n) max 2046653/1000000, all ≤ (4/3)·Hc = 418879/100000. |
| T3 | PARTIAL | "No positive solution where v_n ≥ 1" holds (spheroid s = 6/5, s = 2 at h = 5). "Can exceed (4/3)·Hc" does not occur on the grid: max 2046653/1000000. The 8494249/1000000 that motivated the prediction is a tie-breaking artifact. The formula is unbounded as v_n → 1⁻, but that is not reached on the grid. |
| T4 | HIT | Product = 1 for every A; ratio A²; no A\* selected. |
| T5 | HIT | Sphere F(ii)/F0 = (A² + 1)/(2A) at every sampled h from 1/4096 to 4. |
| T6 | HIT | V = 0 at gap 1/2 in every implementation. |
| T7 | PARTIAL | Leading powers 1, 2, 3 confirmed, and scaled cases keep them on the shrunken scale and return to F = 0 after engulfment. But the weighted split does not raise the leading powers: nose-bounded share ∝ h (T1) and ∝ h² (T2), so W → V/A. Only the FITTED finite-h slopes rise (T1 to about 291/100, T2 to about 493/100 at the sim ratio). |
| T8 | HIT | Compact support and positive near-contact powers in every implementation; no D⁻². |

Score: 6 HIT, 2 PARTIAL, 0 MISS.

## Reference points (labeled, no comparison, no pass/fail)
The old flat-frame constants and the external EM/gravity ratios are reference points only. They are left out of this file by the hygiene rule and listed, labeled, at the end of the run-folder findings. None was used as a target, fit, or test. No comparison is made.
