"""PROOF.md Step 28: the one-armed limit of the spreading claim. Machine 2 known with chance p, machine 1 Beta(ps, (1-p)s),
horizon n, D_n(s) the advantage of pulling machine 1 first. The spreading claim implies (OA): D_n(s) W(s) never rises in s,
with W(s) = B(ps, (1-p)s) / (p^(ps) (1-p)^((1-p)s)). Equivalently R = 1 - (d log D / ds) / (l(p) - lbar(s)) >= 0 (one-sided
differences, l(p) = p log p + (1-p) log(1-p), lbar(s) the prior mean of l). Checks the one-armed D against the two-armed D at
s2 = 1e5, tests (OA) on grids of s, and evaluates R at points that one-off local searches found. Last, the one-armed level
inequality g(th+(k)) >= g(th-(k)), where th- < p < th+ have KL(p || th) = k and g is the lag in machine 1 pulls between the
optimal strategies that start on machines 1 and 2. About 10 s."""
import numpy as np
from numba import njit
from scipy.special import betaln, digamma
from long_kb import tables
from long_spread import phi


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


def advantage(n, p, s):
    v1, v0, vm = root_values(n, p * s, (1 - p) * s, p)
    return p * (1 + v1) + (1 - p) * v0 - p - vm


def margin(n, p, s, e=1e-6):
    d = np.log(advantage(n, p, s)); up = np.log(advantage(n, p, s * (1 + e))) - d; down = d - np.log(advantage(n, p, s * (1 - e)))
    lbar = p * (digamma(p * s) - digamma(s)) + (1 - p) * (digamma((1 - p) * s) - digamma(s))
    return 1 - max(up, down) / (s * e) / (p * np.log(p) + (1 - p) * np.log1p(-p) - lbar)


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
        F = [np.log(advantage(n, p, x)) + betaln(p * x, (1 - p) * x) - x * (p * np.log(p) + (1 - p) * np.log1p(-p)) for x in s]
        rises += np.diff(F).max() > 1e-10
    print(f"(OA) at 60 random (n, p) with 3 <= n <= 40, 300 values of s each: D W rose at {rises}")
    for n, p, s in ((16, 0.03217939107, 0.1654331364), (32, 0.04093842619, 0.07539728478), (64, 0.07344871618, 0.03844649402),
                    (128, 0.07302439621, 0.01871403667), (256, 0.07126169016, 0.009189005733), (48, 0.1, 1.0205)):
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
