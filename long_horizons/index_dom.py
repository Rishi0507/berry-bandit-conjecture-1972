"""Claim T: if nu_m(A) >= nu_m(B) for every m <= n (finite-horizon one-armed indices),
then D_n(A, B) >= 0. Stress test: choose q so that min_m (nu_m(A) - nu_m(B)) is just above 0."""
import sys
import numpy as np
from functools import lru_cache
from hconv import policies


def W(m, a, b, lam):
    # one-armed value with known arm lam, m pulls; returns Q_unknown_first - m*lam
    @lru_cache(maxsize=None)
    def V(k, i, j):
        if k == 0: return 0.0
        r = (a+i)/(a+b+i+j)
        return max(k*lam, r*(1+V(k-1, i+1, j)) + (1-r)*V(k-1, i, j+1))
    r = a/(a+b)
    return r*(1+V(m-1, 1, 0)) + (1-r)*V(m-1, 0, 1) - m*lam


def nu(m, a, b):
    lo, hi = 0.0, 1.0
    for _ in range(45):
        mid = (lo+hi)/2
        if W(m, a, b, mid) >= 0: lo = mid
        else: hi = mid
    return lo


def margin(n, A, B):
    return min(nu(m, *A) - nu(m, *B) for m in range(1, n+1))


rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
fails = 0
for k in range(N):
    n = int(rng.integers(2, 10)); p = rng.uniform(0.05, 0.95)
    s1 = 0.3 + rng.exponential(3); s2 = s1 + rng.exponential(2) if len(sys.argv) < 4 else s1 - rng.uniform(0, s1 - 0.05)
    A = (p*s1, (1-p)*s1)
    # bisection on q so that margin just >= 0
    lo, hi = 0.001, 0.999
    for _ in range(40):
        q = (lo+hi)/2
        if margin(n, A, (q*s2, (1-q)*s2)) >= 0: lo = q
        else: hi = q
    q = lo
    _, _, D = policies(n, *A, q*s2, (1-q)*s2)
    if D < -1e-9:
        fails += 1
        print(f"FAIL n={n} p={p:.4f} s1={s1:.3f} q={q:.4f} s2={s2:.3f} D={D:.3e}")
print(f"{fails} fails of {N}")
