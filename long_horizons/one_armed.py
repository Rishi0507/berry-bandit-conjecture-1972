"""PROOF.md Step 28: the one-armed limit of the spreading claim. Machine 2 known with chance p, machine 1 Beta(ps, (1-p)s),
horizon n, D_n(s) the advantage of pulling machine 1 first. The spreading claim implies (OA): D_n(s) W(s) never rises in s,
with W(s) = B(ps, (1-p)s) / (p^(ps) (1-p)^((1-p)s)). Equivalently R = 1 - (d log D / ds) / (ell(p) - lbar(p, s)) >= 0 (one-sided
differences), with ell(p) = p log p + (1-p) log(1-p) and lbar(p, s) the prior mean of p log th + (1-p) log(1-th).
The main block, in order:
- the one-armed D against the two-armed D at s2 = 1e5; (OA) on grids of s; R at points that one-off local searches found;
- the level inequality g(th+(k)) >= g(th-(k)), where th- < p < th+ have KL(p || th) = k and g is the lag in machine 1 pulls
  between the optimal strategies that start on machines 1 and 2: it is false, and exact_counterexample certifies failures at
  n = 17, 25 (p = 1/2), 26 and 36;
- the martingale form: gap_terms lists the records x where only the horizon-n rule is still pulling machine 1, with Bayes
  weight P, d = m_x - p and c = ell(p) - L_x + 1/S_x; R equals sum P d c / (sum P d (ell(p) - lbar(p, s))), checked against
  margin, and the level sets {c <= gamma} and {c >= gamma} and the records at times >= t and <= t are tested; where the
  rules agree before the last pull, R >= 1 (D does not increase) is checked;
- the corner window at n = 64, and the window found by bisection at n = 128 and 256 against the heuristic limit corner_limit;
- the least R at s = 1 for n = 32, 64 and 128, with the longest run of losses from the start that each rule pulls through;
- Claim E+ at random priors with any mean;
- the least R at s = 0.1 to 30 for n = 64 and 128, on a log grid in p;
- the Poisson limit: x = n / s and a = p s fixed while s grows;
- the two-armed windows at s1 = 1, n = 32 and 64.
About 2 minutes."""
from decimal import Decimal, getcontext
from fractions import Fraction as Fr
import numpy as np
from numba import njit
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import betaln, digamma
from long_kb import tables
from long_spread import phi

CORNER = ((16, 0.03217939107, 0.1654331364), (32, 0.04093842619, 0.07539728478), (64, 0.07344871618, 0.03844649402))


def ell(p):
    """p log p + (1-p) log(1-p)."""
    return p * np.log(p) + (1 - p) * np.log1p(-p)


def lbar(p, s):
    """Mean of p log th + (1-p) log(1-th) under th ~ Beta(ps, (1-p)s)."""
    return p * (digamma(p * s) - digamma(s)) + (1 - p) * (digamma((1 - p) * s) - digamma(s))


@njit(cache=True)
def root_values(n, a, b, lam):
    """V_{n-1} at the records (1, 0), (0, 1) and (0, 0) of machine 1, against a known chance lam. A pull of the known arm
    teaches nothing, so once it is optimal it stays optimal, and its value with h pulls left is lam h."""
    V = np.zeros((n + 1, n + 1))
    for h in range(1, n):
        Vn = np.zeros((n + 1, n + 1))
        for t in range(n - h + 1):
            for w in range(t + 1):
                l = t - w; m = (a + w) / (a + b + t)
                Vn[w, l] = max(m * (1 + V[w + 1, l]) + (1 - m) * V[w, l + 1], lam * h)
        V = Vn
    return V[1, 0], V[0, 1], V[0, 0]


@njit(cache=True)
def stay(n, a, b, lam):
    """S[h, w, l] = 1 where machine 1 is the better pull with h pulls left at record (w, l), ties to machine 1."""
    S = np.zeros((n + 1, n + 1, n + 1), np.int8); V = np.zeros((n + 2, n + 2))
    for h in range(1, n + 1):
        Vn = np.zeros((n + 2, n + 2))
        for t in range(n - h + 1):
            for w in range(t + 1):
                l = t - w; m = (a + w) / (a + b + t); q1 = m * (1 + V[w + 1, l]) + (1 - m) * V[w, l + 1]
                Vn[w, l] = max(q1, lam * h); S[h, w, l] = 1 if q1 >= lam * h - 1e-12 else 0
        V = Vn
    return S


@njit(cache=True)
def pulls(S, h0, th):
    """Expected machine 1 pulls of the optimal rule that takes its first pull on machine 1 with h0 pulls left."""
    alive = np.zeros((h0 + 2, h0 + 2)); alive[0, 0] = 1.0; total = 0.0
    for t in range(h0):
        for w in range(t + 1):
            q = alive[w, t - w]
            if q > 0 and (t == 0 or S[h0 - t, w, t - w] == 1):
                total += q; alive[w + 1, t - w] += q * th; alive[w, t - w + 1] += q * (1 - th)
    return total


def levels(p, k):
    """The chances th- < p < th+ with KL(p || th) = k, by bisection."""
    kl = lambda t: p * np.log(p / t) + (1 - p) * np.log((1 - p) / (1 - t)); out = []
    for lo, hi, below in ((1e-300, p, True), (p, 1 - 1e-16, False)):
        for _ in range(200):
            mid = (lo + hi) / 2
            if (kl(mid) < k) == below: hi = mid
            else: lo = mid
        out.append((lo + hi) / 2)
    return out


def exact_counterexample(n=26, p=Fr(29, 50), s=Fr(4, 5), hi=Fr(9999976, 10 ** 7)):
    """Upper bound on g(th+) - g(th-) at the level of th+ = hi, for each tie rule. Exact rule and path counts (Fractions),
    levels in 60-digit decimals, th- bracketed to width 1e-30; |g'| <= n^2 / (2 x (1 - x)) covers the bracket."""
    getcontext().prec = 60; a0, b0 = p * s, (1 - p) * s; out = []
    for tie1 in (True, False):
        S, V = {}, {}
        for h in range(1, n + 1):
            Vn = {}
            for t in range(n - h + 1):
                for w in range(t + 1):
                    l = t - w; m = (a0 + w) / (a0 + b0 + t)
                    q1 = m * (1 + V.get((w + 1, l), 0)) + (1 - m) * V.get((w, l + 1), 0)
                    Vn[(w, l)] = max(q1, p * h); S[(h, w, l)] = q1 > p * h or (tie1 and q1 == p * h)
            V = Vn
        A, G, C = {(0, 0): 1}, {}, {}              # alive for both rules; alive for the horizon-n rule only
        for t in range(n):
            A2, G2 = {}, {}
            for (w, l), c in A.items():
                a1 = t == 0 or S[(n - t, w, l)]; a2 = t < n - 1 and (t == 0 or S[(n - 1 - t, w, l)])
                if a1: (A2 if a2 else G2)[(w, l)] = (A2 if a2 else G2).get((w, l), 0) + c
            for (w, l), c in G.items():
                if S[(n - t, w, l)]: G2[(w, l)] = G2.get((w, l), 0) + c
            for (w, l), c in G2.items(): C[(t, w)] = C.get((t, w), 0) + c
            A, G = {}, {}
            for src, dst in ((A2, A), (G2, G)):
                for (w, l), c in src.items():
                    dst[(w + 1, l)] = dst.get((w + 1, l), 0) + c; dst[(w, l + 1)] = dst.get((w, l + 1), 0) + c
        g = lambda x: sum(c * x ** w * (1 - x) ** (t - w) for (t, w), c in C.items())
        dec = lambda f: Decimal(f.numerator) / Decimal(f.denominator)
        kl = lambda x: dec(p) * (dec(p) / dec(x)).ln() + (1 - dec(p)) * ((1 - dec(p)) / (1 - dec(x))).ln()
        k, lo, up = kl(hi), Fr(1, 10 ** 12), p - Fr(1, 10 ** 9)
        assert kl(lo) > k > kl(up)
        while up - lo > Fr(1, 10 ** 30):
            mid = (lo + up) / 2
            if kl(mid) > k: lo = mid
            else: up = mid
        out.append((g(hi) - g(lo) + Fr(n * n, 2) / (lo * (1 - lo)) * (up - lo), g(Fr(3, 10))))
    return float(k), float(lo), out


def gap_terms(n, p, s):
    """Records x reached with the horizon-n rule still on machine 1 and the horizon-(n-1) rule stopped: Bayes weight P,
    d = m_x - p, c = ell(p) - L_x + 1/S_x, with L_x the posterior mean of p log th + (1-p) log(1-th) and S_x the posterior
    concentration, and the time t of each record."""
    a0, b0 = p * s, (1 - p) * s; S = stay(n, a0, b0, p); lp = ell(p)
    A, G, P, d, c, ts = {(0, 0): 1.0}, {}, [], [], [], []
    for t in range(n):
        A2, G2 = {}, {}
        for (w, l), q in A.items():
            a1 = t == 0 or S[n - t, w, l] == 1; a2 = t < n - 1 and (t == 0 or S[n - 1 - t, w, l] == 1)
            if a1: (A2 if a2 else G2)[(w, l)] = (A2 if a2 else G2).get((w, l), 0) + q
        for (w, l), q in G.items():
            if S[n - t, w, l] == 1: G2[(w, l)] = G2.get((w, l), 0) + q
        for (w, l), q in G2.items():
            a, b = a0 + w, b0 + l; T = a + b
            P.append(q); ts.append(t); d.append(a / T - p); c.append(lp - p * (digamma(a) - digamma(T)) - (1 - p) * (digamma(b) - digamma(T)) + 1 / T)
        A, G = {}, {}
        for src, dst in ((A2, A), (G2, G)):
            for (w, l), q in src.items():
                m = (a0 + w) / (a0 + b0 + t); dst[(w + 1, l)] = dst.get((w + 1, l), 0) + q * m; dst[(w, l + 1)] = dst.get((w, l + 1), 0) + q * (1 - m)
    return np.array(P), np.array(d), np.array(c), np.array(ts)


def corner_limit(p):
    """Heuristic limit of n R in the corner window: (2 / (1-p)^2) E[KL(p || th)], th with density 2 (th - p) / (1-p)^2 on (p, 1)."""
    kl = lambda t: p * np.log(p / t) + (1 - p) * np.log((1 - p) / (1 - t))
    return 4 * quad(lambda t: (t - p) * kl(t), p, 1, limit=200)[0] / (1 - p) ** 4


def window(n, p):
    """Values of s where the rules for horizons n and n - 1 start to pull machine 1 again after a first loss, by bisection."""
    out, lo = [], 0.25 / (1 - p) ** 2 / n
    for h in (n - 1, n - 2):
        a, b = lo, 5 / (1 - p) ** 2 / n
        for _ in range(30):
            mid = (a + b) / 2
            if stay(n, p * mid, (1 - p) * mid, p)[h, 0, 1] == 1: b = mid
            else: a = mid
        out.append(b); lo = b
    return out


def run_through(n, h0, S):
    """Longest run of losses from the start that the rule starting with h0 pulls left keeps pulling through."""
    return next(l for l in range(1, h0) if S[h0 - l, 0, l] == 0) - 1


def weighted_gain_step(h, a, b, p):
    """W(a, b) (U_h - U_{h-1})(a, b), with U_h = V_h - h p the gain of h pulls over the known arm (Claim E+)."""
    Uh = root_values(h + 1, a, b, p)[2] - h * p; Uh1 = root_values(h, a, b, p)[2] - (h - 1) * p
    return np.exp(betaln(a, b) - a * np.log(p) - b * np.log1p(-p)) * (Uh - Uh1)


def two_armed_window(n, s1, s2s, ps):
    """Least two-armed margin R of the spreading claim over a grid of (s2, p). The margin is least just inside the s2 where
    the window opens (R jumps from about 1.2 to about 0.3 there), so for p near the best grid point the opening edge is found
    by bisection between the grid value below and the best one, and R is taken just inside it."""
    H, binom = tables(n)
    def R(p, s2):
        F, _, _, D = phi(n, p, (s1 + s2) / 2, (s2 - s1) / 2, H, binom)
        return F / (D * (lbar(p, s2) - lbar(p, s1))) if D > 1e-13 else np.inf
    r, i, p0 = min((R(p, s2), i, p) for i, s2 in enumerate(s2s) for p in ps); best = (r, s2s[i], p0)
    for p in np.linspace(0.97 * p0, 1.03 * p0, 13):
        lo, hi = s2s[max(i - 1, 0)], s2s[i]
        if R(p, hi) >= 0.7 or R(p, lo) < 0.7: continue
        for _ in range(14):
            mid = (lo + hi) / 2
            if R(p, mid) < 0.7: hi = mid
            else: lo = mid
        best = min(best, (R(p, hi), hi, p))
    return best


def advantage(n, p, s):
    v1, v0, vm = root_values(n, p * s, (1 - p) * s, p)
    return p * (1 + v1) + (1 - p) * v0 - p - vm


def margin(n, p, s, e=1e-6):
    d = np.log(advantage(n, p, s)); up = np.log(advantage(n, p, s * (1 + e))) - d; down = d - np.log(advantage(n, p, s * (1 - e)))
    r = 1 - max(up, down) / (s * e) / (ell(p) - lbar(p, s))
    assert np.isfinite(r), (n, p, s)
    return r


def least_margin(n, s, ps, k):
    """Least R over the grid ps, refined with k points around each of the five lowest grid values: (R, p)."""
    R = np.array([margin(n, q, s) for q in ps]); best = (R.min(), ps[R.argmin()])
    for i in np.argsort(R)[:5]:
        best = min([best] + [(margin(n, q, s), q) for q in np.linspace(ps[max(i - 1, 0)], ps[min(i + 1, len(ps) - 1)], k)])
    return best


if __name__ == "__main__":
    worst = 0.0
    for n, p, s1 in ((12, 0.3, 1.5), (20, 0.1, 0.7), (16, 0.6, 4.0)):
        two = phi(n, p, (s1 + 1e5) / 2, (1e5 - s1) / 2, *tables(n))[3]
        worst = max(worst, abs(two - advantage(n, p, s1)))
    print(f"one-armed D against the two-armed D at s2 = 1e5, three priors: largest difference {worst:.0e}")
    rng = np.random.default_rng(5); rises = 0
    for _ in range(60):
        n = int(rng.integers(3, 41)); p = float(rng.uniform(0.02, 0.98))
        s = np.geomspace(10 ** rng.uniform(-2, 0), 10 ** rng.uniform(0.5, 2.5), 300)
        F = [np.log(advantage(n, p, x)) + betaln(p * x, (1 - p) * x) - x * ell(p) for x in s]
        assert np.all(np.isfinite(F))
        rises += np.diff(F).max() > 1e-10
    print(f"(OA) at 60 random (n, p) with 3 <= n <= 40, 300 values of s each: D W rose at {rises}")
    for n, p, s in CORNER + ((128, 0.07302439621, 0.01871403667), (256, 0.07126169016, 0.009189005733), (512, 0.07126, 0.00456201171875), (48, 0.1, 1.0205)):
        R = margin(n, p, s)
        print(f"n = {n}, p = {p:.4g}, s = {s:.4g} (s n = {s * n:.2f}): R = {R:.4f}, n R = {n * R:.2f}")
    rng = np.random.default_rng(139); fails = 0
    for _ in range(40):
        n = int(rng.integers(3, 61)); p = float(rng.uniform(0.02, 0.98)); s = float(10 ** rng.uniform(-2, 2.5))
        S = stay(n, p * s, (1 - p) * s, p); kmax = min(p * np.log(p / 1e-12), (1 - p) * np.log((1 - p) / 1e-12))
        for k in np.geomspace(1e-6, kmax, 120):
            lo, hi = levels(p, k)
            if pulls(S, n, hi) - pulls(S, n - 1, hi) < pulls(S, n, lo) - pulls(S, n - 1, lo) - 1e-10:
                fails += 1; break
    print(f"one-armed level inequality at 40 random (n, p, s) with 3 <= n <= 60, 120 levels each: fails at {fails}")
    k, lo, out = exact_counterexample(); S = stay(26, 0.58 * 0.8, 0.42 * 0.8, 0.58)
    fl = pulls(S, 26, 0.3) - pulls(S, 25, 0.3)
    print(f"exact, n = 26, p = 29/50, s = 4/5, level {k:.4f} (th+ = 0.9999976, th- = {lo:.4e}): g(th+) - g(th-) <= "
          f"{float(out[0][0]):.3e} (ties to machine 1), {float(out[1][0]):.3e} (ties to machine 2); exact g(0.3) against the "
          f"floating-point lag: difference {abs(float(out[0][1]) - fl):.0e}")
    k2, lo2, out2 = exact_counterexample(17, Fr(27, 50), Fr(5, 4), Fr(999999462, 10 ** 9))
    print(f"exact, n = 17, p = 27/50, s = 5/4, level {k2:.4f} (th+ = 0.999999462, th- = {lo2:.4e}): g(th+) - g(th-) <= "
          f"{float(out2[0][0]):.3e} (ties to machine 1), {float(out2[1][0]):.3e} (ties to machine 2)")
    k3, lo3, out3 = exact_counterexample(36, Fr(477, 1000), Fr(917, 20), Fr(423, 500))
    print(f"exact, n = 36, p = 477/1000, s = 917/20, level {k3:.4f} (th+ = 0.846, th- = {lo3:.4f}): g(th+) - g(th-) <= "
          f"{float(out3[0][0]):.4f} (ties to machine 1), {float(out3[1][0]):.4f} (ties to machine 2)")
    k4, lo4, out4 = exact_counterexample(25, Fr(1, 2), Fr(10), Fr(963281, 10 ** 6))
    print(f"exact, n = 25, p = 1/2, s = 10, level {k4:.4f} (th+ = 0.963281, th- = {lo4:.6f}): g(th+) - g(th-) <= "
          f"{float(out4[0][0]):.4f} (ties to machine 1), {float(out4[1][0]):.4f} (ties to machine 2)")
    assert all(o[0] < 0 for o in out + out2 + out3 + out4)
    worst = 0.0
    for n, p, s in CORNER + ((12, 0.3, 1.5), (20, 0.6, 4.0), (36, 0.477, 45.85)):
        P, d, c, _ = gap_terms(n, p, s)
        Rm = (P * d * c).sum() / ((P * d).sum() * (ell(p) - lbar(p, s)))
        worst = max(worst, abs(Rm - margin(n, p, s)))
    print(f"R from the martingale sum against R from differences, six points: largest difference {worst:.1e}")
    rng = np.random.default_rng(193); cases = up_f = lo_f = neg = suf_f = pre_f = agree = below1 = 0
    while cases < 3000:
        n = int(rng.integers(3, 41)); p = float(rng.uniform(0.02, 0.98)); s = float(10 ** rng.uniform(-2, 2.5))
        P, d, c, tt = gap_terms(n, p, s)
        if len(P) == 0: continue
        cases += 1; tot = (P * np.abs(d)).sum(); neg += (P * d * c).sum() < -1e-12 * tot * c.max()
        up_f += np.cumsum((P * d)[np.argsort(-c)]).min() < -1e-12 * tot; lo_f += np.cumsum((P * d)[np.argsort(c)]).min() < -1e-12 * tot
        by_t = np.bincount(np.unique(tt, return_inverse=True)[1], P * d * c)   # (OA) sum at each time
        suf_f += np.cumsum(by_t[::-1]).min() < -1e-12 * tot * c.max(); pre_f += np.cumsum(by_t).min() < -1e-12 * tot * c.max()
        if tt.min() == n - 1: agree += 1; below1 += margin(n, p, s) < 1 - 1e-6   # rules agree before the last pull
    print(f"{cases} random (n, p, s) with 3 <= n <= 40: martingale sum of (OA) negative at {neg}; sum of P d over "
          f"{{c <= gamma}} negative at {lo_f}, over {{c >= gamma}} negative at {up_f}")
    print(f"same priors: (OA) sum over the records at times >= t negative for some t at {suf_f}, over times <= t at {pre_f}")
    print(f"same priors, rules agreeing before the last pull at {agree}: R below 1 at {below1}")
    n, p = 64, 0.07344871618; lp = ell(p)
    for x in (2.40, 2.466, 2.485, 2.495, 2.52):
        s = x / n; S = stay(n, p * s, (1 - p) * s, p); v0 = root_values(n, p * s, (1 - p) * s, p)[1]; D = advantage(n, p, s)
        print(f"n = 64, p = {p:.4f}, s n = {x}: pull again after a first loss: horizon n {S[n - 1, 0, 1]}, horizon n - 1 "
              f"{S[n - 2, 0, 1]}; D = {D:.5f}, (1 - p)(p + max(v, 0)) = {(1 - p) * (v0 - (n - 2) * p):.5f}, D / s = {D / s:.4f}, "
              f"W D = {np.exp(betaln(p * s, (1 - p) * s) - s * lp) * D:.4f}, R = {margin(n, p, s):.4f}")
    for p in (0.0713, 0.2, 0.5):
        for n in (128, 256):
            a, b = window(n, p); mid = (a + b) / 2; S = stay(n, p * mid, (1 - p) * mid, p)
            r = min(margin(n, p, a + f * (b - a)) for f in (0.25, 0.5, 0.75))
            print(f"p = {p}, n = {n}: window s n in ({a * n:.4f}, {b * n:.4f}), limit {2 / (1 - p) ** 2:.4f}; quits after two losses "
                  f"{S[n - 2, 0, 2] == 0}; n R = {n * r:.4f}, limit {corner_limit(p):.4f}")
    best = minimize_scalar(corner_limit, bounds=(0.005, 0.5), method="bounded", options={"xatol": 1e-8})
    print(f"least heuristic limit of n R over p: {best.fun:.4f} at p = {best.x:.4f}")
    for n in (32, 64, 128):
        best = least_margin(n, 1.0, np.linspace(0.004, 0.7, 800), 41)
        S = stay(n, best[1], 1 - best[1], best[1])
        print(f"s = 1, n = {n}: least R on the grid {best[0]:.4f} at p = {best[1]:.5f}, sqrt(n) R = {np.sqrt(n) * best[0]:.3f}; "
              f"losses pulled through: horizon n {run_through(n, n, S)}, horizon n - 1 {run_through(n, n - 1, S)}")
    rng = np.random.default_rng(31); top = {False: (-np.inf, None), True: (-np.inf, None)}
    for _ in range(100000):
        h = int(rng.integers(2, 31)); p = float(rng.uniform(0.02, 0.98)); s = float(10 ** rng.uniform(-1.5, 2))
        for below in (False, True):
            m = float(rng.uniform(max(0.001, p - 0.3), p)) if below else float(rng.uniform(p, min(0.999, p + 0.5)))
            a, b = m * s, (1 - m) * s; e = 1e-5 * s; e0 = weighted_gain_step(h, a, b, p)
            if e0 <= 0: continue   # both rules stop
            r = s * (weighted_gain_step(h, a + e * p, b + e * (1 - p), p) - e0) / (e * e0)   # elasticity along (p, 1 - p)
            if r > top[below][0]: top[below] = (r, (h, round(p, 4), round(m, 4), round(s, 4)))
    for below in (False, True):
        print(f"Claim E+, 100000 random priors with mean {'below' if below else 'at least'} p, h 2 to 30, where W (U_h - U_(h-1)) > 0: largest s (log W (U_h - U_(h-1)))' "
              f"along (p, 1 - p) = {top[below][0]:.4g} at (h, p, mean, s) {top[below][1]}")
    for s in (0.1, 0.3, 3.0, 10.0, 30.0):
        for n in (64, 128):
            best = least_margin(n, s, np.geomspace(2e-4, 0.97, 600), 31)
            print(f"s = {s:g}, n = {n}: least R on a log grid {best[0]:.4f} at p = {best[1]:.5f} (ps = {best[1] * s:.4f}), "
                  f"sqrt(n / s) R = {np.sqrt(n / s) * best[0]:.3f}")
    for x, svals, k in ((16, (1, 2, 4, 8), 200), (64, (1, 2), 200), (256, (0.5, 1), 120)):
        a_grid = np.geomspace(0.004, 0.4, k)
        for s in svals:
            n = int(round(x * s)); R = np.array([margin(n, a / s, s) for a in a_grid]); i = R.argmin()
            print(f"Poisson limit, x = n / s = {x}, s = {s:g} (n = {n}): least R {R[i]:.4f} at a = ps = {a_grid[i]:.4f}; "
                  f"R at a = 0.01, 0.03, 0.1: " + ", ".join(f"{np.interp(np.log(v), np.log(a_grid), R):.3f}" for v in (0.01, 0.03, 0.1)))
    for n, s2s, ps in ((32, np.geomspace(20, 300, 29), np.geomspace(0.005, 0.1, 80)), (64, np.geomspace(60, 110, 6), np.linspace(0.020, 0.025, 7))):
        r, s2, p = two_armed_window(n, 1.0, s2s, ps)
        print(f"two arms, s1 = 1, n = {n}: least R {r:.4f} at s2 = {s2:.2f}, p = {p:.5f}, sqrt(n / s1) R = {np.sqrt(n) * r:.3f}")
