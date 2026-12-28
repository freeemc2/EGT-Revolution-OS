#!/usr/bin/env python3
"""TEM-6 part B: exhaustive look-elsewhere enumeration for 1/alpha from EGT primitives.
Measured value 137.035999177 (CODATA 2022, [datasheet]) is used ONLY as the comparison target (never as an input to any expression).
Grammar: leaves from a primitive set; binary ops {+,-,*,/,^}; complexity L = number of leaves. All expressions are enumerated
exactly (distinct values deduplicated at 1e-10 relative). Random targets are log-uniform in [100,200] (seeded)."""
import math, sys, time
import numpy as np
pi, e = math.pi, math.e
TARGET = 137.035999177
OPS = ['+', '-', '*', '/', '^']
WLO, WHI = 100.0, 200.0
rng = np.random.default_rng(20261130)

def key(v):
    with np.errstate(all='ignore'):
        return (np.sign(v) * np.round(np.log(np.abs(v)) * 1e10)).astype(np.int64)

def apply(op, a, b):
    with np.errstate(all='ignore'):
        if op == 0: return a + b
        if op == 1: return a - b
        if op == 2: return a * b
        if op == 3: return a / b
        if op == 4:
            out = np.full(np.broadcast(a, b).shape, np.nan)
            ok = (a > 0) & (np.abs(b) <= 30)
            out[ok] = np.power(a[ok] if a.shape == out.shape else np.broadcast_to(a, out.shape)[ok],
                               b[ok] if b.shape == out.shape else np.broadcast_to(b, out.shape)[ok])
            return out

class Space:
    def __init__(self, names, vals, maxL):
        self.names = names
        self.val = {}; self.lk = {}; self.li = {}; self.ri = {}; self.op = {}
        v = np.array(vals, float)
        k = key(v); _, ui = np.unique(k, return_index=True); ui = np.sort(ui)
        self.val[1] = v[ui]; self.leafname = [names[i] for i in ui]
        n = len(ui)
        self.lk[1] = np.zeros(n, np.int8); self.li[1] = np.zeros(n, np.int32); self.ri[1] = np.zeros(n, np.int32); self.op[1] = np.full(n, -1, np.int8)
        self.seen = set(key(self.val[1]).tolist())
        for L in range(2, maxL + 1): self._build(L)
        self.maxL = maxL
    def _build(self, L):
        V, LK, LI, RI, OP = [], [], [], [], []
        for i in range(1, L):
            j = L - i
            A = self.val[i]; B = self.val[j]
            for o in range(5):
                R = apply(o, A[:, None], B[None, :])
                ia, ib = np.indices(R.shape)
                R = R.ravel(); ia = ia.ravel(); ib = ib.ravel()
                ok = np.isfinite(R) & (np.abs(R) > 1e-12) & (np.abs(R) < 1e15)
                V.append(R[ok]); LK.append(np.full(ok.sum(), i, np.int8)); LI.append(ia[ok].astype(np.int32)); RI.append(ib[ok].astype(np.int32)); OP.append(np.full(ok.sum(), o, np.int8))
        V = np.concatenate(V); LK = np.concatenate(LK); LI = np.concatenate(LI); RI = np.concatenate(RI); OP = np.concatenate(OP)
        k = key(V); _, ui = np.unique(k, return_index=True)
        old = np.array(sorted(self.seen), dtype=np.int64)
        fresh = ~np.isin(k[ui], old)
        ui = np.sort(ui[fresh])
        self.val[L] = V[ui]; self.lk[L] = LK[ui]; self.li[L] = LI[ui]; self.ri[L] = RI[ui]; self.op[L] = OP[ui]
        self.seen.update(k[ui].tolist())
    def string(self, L, idx):
        if L == 1: return self.leafname[idx]
        i = int(self.lk[L][idx]); j = L - i
        return "(" + self.string(i, int(self.li[L][idx])) + OPS[int(self.op[L][idx])] + self.string(j, int(self.ri[L][idx])) + ")"
    def window_count(self, Lmax):
        return sum(int(((self.val[L] >= WLO) & (self.val[L] <= WHI)).sum()) for L in range(1, Lmax + 1))
    def sorted_upto(self, Lmax):
        vs = np.concatenate([self.val[L] for L in range(1, Lmax + 1)])
        Ls = np.concatenate([np.full(len(self.val[L]), L, np.int8) for L in range(1, Lmax + 1)])
        Is = np.concatenate([np.arange(len(self.val[L]), dtype=np.int32) for L in range(1, Lmax + 1)])
        o = np.argsort(vs); return vs[o], Ls[o], Is[o]
    def nearest(self, sv, Ls, Is, T):
        T = np.atleast_1d(T); pos = np.searchsorted(sv, T)
        best = np.full(T.shape, np.inf); bi = np.zeros(T.shape, int)
        for d in (-1, 0):
            p = np.clip(pos + d, 0, len(sv) - 1)
            dev = np.abs(sv[p] / T - 1)
            m = dev < best; best[m] = dev[m]; bi[m] = p[m]
        return best, bi

def mim_best(sp, T, Lmax_inner=4):
    """Best |rel dev| over expressions with exactly 5 leaves (meet-in-the-middle), returns (dev, string)."""
    best = (np.inf, None)
    srt = {j: np.argsort(sp.val[j]) for j in (3, 4)}
    for (i, j) in ((1, 4), (2, 3)):
        Ai = sp.val[i]; Bj = sp.val[j]; order = srt[j]; Bs = Bj[order]
        for (small_is_left) in (True, False):
            for o in range(5):
                with np.errstate(all='ignore'):
                    if small_is_left:   # a in S_i (left), find b in S_j (right): a o b = T
                        a = Ai
                        need = {0: T - a, 1: a - T, 2: T / a, 3: a / T, 4: np.where((a > 0) & (a != 1), np.log(T) / np.log(np.where(a > 0, a, 2)), np.nan)}[o]
                    else:               # b in S_i (right), find a in S_j (left)
                        b = Ai
                        need = {0: T - b, 1: T + b, 2: T / b, 3: T * b, 4: np.where(b != 0, np.power(T, 1.0 / np.where(b != 0, b, 1)), np.nan)}[o]
                okm = np.isfinite(need)
                pos = np.searchsorted(Bs, need)
                for d in (-1, 0):
                    p = np.clip(pos + d, 0, len(Bs) - 1)
                    other = Bs[p]; oi = order[p]
                    if small_is_left: val = apply(o, Ai, other)
                    else: val = apply(o, other, Ai)
                    dev = np.abs(val / T - 1); dev[~okm | ~np.isfinite(dev)] = np.inf
                    k = int(np.argmin(dev))
                    if dev[k] < best[0]:
                        s_small = sp.string(i, k); s_other = sp.string(j, int(oi[k]))
                        st = "(" + (s_small + OPS[o] + s_other if small_is_left else s_other + OPS[o] + s_small) + ")"
                        best = (float(dev[k]), st)
    return best

def run_variant(tag, names, vals, Lmax=4, n_rand=2000, n_rand5=250, do5=True):
    t0 = time.time()
    sp = Space(names, vals, Lmax)
    print(f"\n### Variant {tag}: leaves = {', '.join(sp.leafname)}   (build {time.time()-t0:.1f}s)")
    tot = 0
    for L in range(1, Lmax + 1):
        tot += len(sp.val[L])
        print(f"  L={L}: new distinct values {len(sp.val[L]):9d}   cumulative {tot:9d}   cumulative in [100,200]: {sp.window_count(L):8d}")
    out = {}
    for L in range(2, Lmax + 1):
        sv, Ls, Is = sp.sorted_upto(L)
        dev, bi = sp.nearest(sv, Ls, Is, TARGET)
        s = sp.string(int(Ls[bi[0]]), int(Is[bi[0]]))
        d = float(dev[0]) * 1e6
        # random targets
        rt = np.exp(rng.uniform(math.log(WLO), math.log(WHI), n_rand))
        rdev, _ = sp.nearest(sv, Ls, Is, rt)
        pct = float((rdev * 1e6 <= d).mean())
        Nw = sp.window_count(L)
        Eexp = Nw * 2 * (d * 1e-6) / math.log(2)
        print(f"  best for alpha^-1 at L<={L}: {s} = {sv[bi[0]]:.9f}  dev = {(sv[bi[0]]/TARGET-1)*1e6:+9.2f} ppm | median best-dev for random targets = {np.median(rdev)*1e6:9.2f} ppm | P(random target matched at <= this ppm) = {pct:.4f} | Poisson E = {Eexp:.3f}")
        # exact-hit check of the best few
        out[L] = (s, float(sv[bi[0]]), d, pct)
    if do5:
        sp5 = sp
        if Lmax >= 4:
            d5, s5 = mim_best(sp5, TARGET)
            rt = np.exp(rng.uniform(math.log(WLO), math.log(WHI), n_rand5))
            rd = np.array([mim_best(sp5, t)[0] for t in rt])
            # include L<=4 matches for fair "L<=5": min with L<=4 best
            sv, Ls, Is = sp.sorted_upto(4)
            r4, _ = sp.nearest(sv, Ls, Is, rt); rd = np.minimum(rd, r4)
            d4, _ = sp.nearest(sv, Ls, Is, TARGET)
            dbest = min(d5, float(d4[0]))
            pct = float((rd <= dbest).mean())
            print(f"  L=5 raw tree count = 14 shapes x {len(sp.leafname)}^5 x 5^4 = {14*len(sp.leafname)**5*625:.3e} (log2 = {math.log2(14*len(sp.leafname)**5*625):.1f} bits); bits needed to hit +/-{dbest*1e6:.2f} ppm in a ln2-wide window = {math.log2(math.log(2)/(2*dbest)):.1f}")
            print(f"  L=5 (meet-in-middle, exact): best exactly-5-leaf = {s5}  dev = {d5*1e6:.2f} ppm;  best at L<=5 = {dbest*1e6:.2f} ppm ; median best-dev random targets at L<=5 ({n_rand5} targets) = {np.median(rd)*1e6:.2f} ppm ; P(random target matched at <= {dbest*1e6:.2f} ppm) = {pct:.4f}")
            out[5] = (s5, None, dbest * 1e6, pct)
    return sp, out

if __name__ == "__main__":
    P = {'2': 2.0, '3': 3.0, 'pi': pi, 'e': e, '(5/2)': 2.5, '(1/3)': 1 / 3, '402': 402.0, '128': 128.0}
    print("COMPARISON TARGET 1/alpha = 137.035999177 (CODATA 2022, datasheet). Integer 137 deviation = %+.1f ppm" % ((137 / TARGET - 1) * 1e6))
    print("window for density counts: [100, 200]; random targets log-uniform in that window (seed 20261130)")
    res = {}
    P0 = dict(P)
    res['V0'] = run_variant('V0 (user primitive set)', list(P0), list(P0.values()), n_rand5=1000)
    P1 = dict(P); P1['402.3'] = P1.pop('402') + 0.3
    res['V1'] = run_variant('V1 (402 -> 402.3)', list(P1), list(P1.values()), n_rand5=500)
    P2 = dict(P); P2['402.163'] = 402.163; del P2['402']
    res['V2'] = run_variant('V2 (402 -> 402.163)', list(P2), list(P2.values()), n_rand5=500)
    P3 = dict(P); P3['402.3'] = 402.3; P3['402.163'] = 402.163; P3['36e^(-5/3)'] = 36 * math.exp(-5 / 3)
    res['V3'] = run_variant('V3 (V0 + 402.3 + 402.163 + 36 e^(-5/3)=|C/lam|^2)', list(P3), list(P3.values()), do5=False)
    # named candidates
    print("\n### Named candidates (hand-built; ppm = (value/137.035999177 - 1)*1e6)")
    named = [
        ("137 (integer)", 137.0, "1 free choice: the integer itself; no scale stated"),
        ("128 + 3^2 (leaves 128,3,2)", 128 + 3**2, "integer 137 from 3 primitives"),
        ("2^7 + 2^3 + 1", 2**7 + 2**3 + 1, "integer 137 from powers of 2"),
        ("402/3 + 3  (quadratic X^2-137X+402, root sum)", 402 / 3 + 3, "= 137 exactly because 3*134 = 402; 'target 3' is the free choice"),
        ("128*pi/3 + 3  (same quadratic with 128pi)", 128 * pi / 3 + 3, "target T=3 chosen; sum of roots T + 128pi/T"),
        ("402.3/3 + 3", 402.3 / 3 + 3, "same, with 402.3"),
        ("402.163/3 + 3", 402.163 / 3 + 3, "same, with 402.163"),
        ("20 * 36 e^(-5/3)  (C(r) peak height x 20)", 20 * 36 * math.exp(-5 / 3), "20 chosen"),
        ("402/e^(1+1/e)? skipped", None, ""),
        ("4 pi^3 + pi^2 + pi  (well-known numerology; 7 leaves from {2,pi,3})", 4 * pi**3 + pi**2 + pi, "numerology, not an EGT route"),
        ("Wyler: (9/(8 pi^4)) (pi^5/(2^4 5!))^(1/4) inverse", 1 / ((9 / (8 * pi**4)) * (pi**5 / (2**4 * 120))**0.25), "numerology; ~14 leaves"),
    ]
    for nm, v, note in named:
        if v is None: continue
        print(f"  {nm:62s} = {v:14.9f}   {(v/TARGET-1)*1e6:+12.2f} ppm   [{note}]")
    # density extrapolation
    sp0 = res['V0'][0]
    cum = [sp0.window_count(L) for L in range(1, 5)]
    print("\n### Chance density extrapolation (V0)  [derived from counts; extrapolated beyond L=4]")
    print("  cumulative distinct values in [100,200] at L<=1..4:", cum)
    ratio = (cum[3] / cum[2]); print(f"  growth factor L3->L4 = {ratio:.2f}")
    for L in (5, 6, 7, 8):
        N = cum[3] * ratio ** (L - 4)
        print(f"  L<={L}: N ~ {N:.3e} (extrapolated)  =>  expected number of expressions within +/-3 ppm of ANY given target = {N*2*3e-6/math.log(2):.3g};  within +/-263 ppm: {N*2*263e-6/math.log(2):.3g}")
    print("  Poisson P(>=1 match of a random target) = 1 - exp(-E).")

    # chance of matching at least as well, for the specific named EGT-route candidates (V0 grammar, same random-target method)
    print("\n### Look-elsewhere chance for named candidates (fraction of 4000 random log-uniform targets in [100,200] that the SAME grammar matches at <= the candidate's ppm)")
    sp0 = res['V0'][0]; sp2 = res['V2'][0]
    def p_at(sp, L, ppm, n=4000):
        sv, Ls, Is = sp.sorted_upto(L); rt = np.exp(rng.uniform(math.log(WLO), math.log(WHI), n))
        rd, _ = sp.nearest(sv, Ls, Is, rt); return float((rd * 1e6 <= ppm).mean())
    cands = [("integer 137 (e.g. 128+3^2, or 3+(1/3)*402)", sp0, 3, 262.70),
             ("402.163/3+3 (V2 leaves)", sp2, 3, 133.79),
             ("128*pi/3 + 3  (4 leaves: 128,pi,3,3)", sp0, 4, 38.58),
             ("128 + e^(5/2) - pi  (best at L<=4, V0)", sp0, 4, 35.77),
             ]
    for nm, sp, L, ppm in cands:
        pr = p_at(sp, L, ppm)
        print(f"  {nm:48s} L={L}  {ppm:8.2f} ppm   P_chance(random target does >= as well) = {pr:.3f}")
    print("  Best overall (V0, L<=5): (5/2)*(2+3)^(5/2) - e  -> see Variant V0 L=5 line above for ppm and P_chance.")
    v = 2.5 * 5**2.5 - math.e
    print(f"  value check: (5/2)*5^(5/2) - e = {v:.9f} ; dev = {(v/TARGET-1)*1e6:+.3f} ppm")

    # what a real derivation would have to beat
    sig = 0.000000021 / TARGET
    print("\n### Bar for a genuine derivation (CODATA 2022 1-sigma on 1/alpha = 0.000000021 -> relative %.3e = %.5f ppm)" % (sig, sig * 1e6))
    cum5 = cum[3] * ratio
    for L, N in ((4, cum[3]), (5, cum5), (6, cum5 * ratio), (7, cum5 * ratio**2), (8, cum5 * ratio**3)):
        E = N * 2 * (3 * sig) / math.log(2)
        print(f"  grammar L<={L}: N_window ~ {N:.3e}{' (extrapolated)' if L > 4 else ''}; expected chance expressions within +/-3 sigma of a random target = {E:.3e}  (P>=1 ~ {1-math.exp(-E):.3e})")
    print(f"  cross-check of the L<=5 extrapolation: empirical median best-dev (0.61 ppm) vs predicted median ~ 0.5*ln2*(ln2/N5)/1 -> {0.5*math.log(2)*(math.log(2)/cum5)*1e6:.2f} ppm")
