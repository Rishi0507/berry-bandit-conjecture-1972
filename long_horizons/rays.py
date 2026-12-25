"""How much data machine 2 needs before one computation settles the conjecture (PROOF.md, Step 23).
For a stopping rule T of machine 1 let phi(M) be the least E (T - N)^+ (theta1 - M) over stopping times N <= n - 1.
Then D_n(A, B) >= E phi(M), with M machine 2's mean after n results, and the right side never falls as s2 grows.
So a positive value at one s2 settles every larger s2 and every q <= p. T is the best rule against a known rate c,
and the script tries 50 values of c. phi is concave, so interpolating it on a grid only lowers the bound.
Floating point. Prints the least such s2 / s1. Run: python rays.py (1 min)"""
import numpy as np
from numba import njit, prange
from scipy.special import betaln, gammaln


@njit(cache=True)
def rule(a, b, c, n):
    """go[k, w]: pull machine 1 again after k pulls with w wins, against a known rate c. The first pull is forced."""
    go, value = np.zeros((n, n + 1), np.bool_), np.zeros(n + 2)
    for k in range(n - 1, -1, -1):
        for w in range(k + 1):
            m = (a + w) / (a + b + k)
            gain = m - c + m * value[w + 1] + (1 - m) * value[w]
            go[k, w] = gain >= 0 or k == 0
            value[w] = max(gain, 0.0)
    return go


@njit(cache=True)
def least(a, b, go, rate, n):
    """phi(rate): rest is the mean of the pulls T still makes, low the smallest value N can leave."""
    rest, low = np.zeros(n + 2), np.zeros(n + 2)
    for k in range(n - 1, -1, -1):
        for w in range(k + 1):
            m = (a + w) / (a + b + k)
            r = m - rate + m * rest[w + 1] + (1 - m) * rest[w]
            later = m * low[w + 1] + (1 - m) * low[w]
            rest[w] = r if go[k, w] else 0.0
            low[w] = 0.0 if not go[k, w] else r if k == n - 1 else min(r, later)
    return low[0]


@njit(parallel=True, cache=True)
def table(a, b, rates, grid, n):
    out = np.zeros((len(rates), len(grid)))
    for i in prange(len(rates)):
        go = rule(a, b, rates[i], n)
        for j in range(len(grid)):
            out[i, j] = least(a, b, go, grid[j], n)
    return out


def bound(p, s2, n, grid, phis):
    w = np.arange(n + 1)
    a, b = p * s2, (1 - p) * s2
    chance = np.exp(gammaln(n + 1) - gammaln(w + 1) - gammaln(n - w + 1) + betaln(a + w, b + n - w) - betaln(a, b))
    return max(np.sum(chance * np.interp((a + w) / (s2 + n), grid, phi)) for phi in phis)


def threshold(p, s1, n):
    """An s2 / s1 at which the bound exceeds 10^-9, within 0.5 percent of the least one, rounded up."""
    rates = np.concatenate((p + (1 - p) * np.geomspace(1e-3, 0.5, 30), 1 - (1 - p) * np.geomspace(0.45, 1e-3, 20)))
    grid = np.unique(np.concatenate((p * (1 - np.geomspace(1e-4, 1, 40)), p + (1 - p) * np.geomspace(1e-4, 0.5, 60),
                                     1 - (1 - p) * np.geomspace(0.45, 1e-3, 40), (p, 1))))
    phis = table(p * s1, (1 - p) * s1, rates, grid, n)
    low, high = 1.0, 1e6
    while high / low > 1.005:
        mid = (low * high) ** 0.5
        low, high = (low, mid) if bound(p, mid * s1, n, grid, phis) > 1e-9 else (mid, high)
    return np.ceil(100 * high) / 100


if __name__ == "__main__":
    horizons = (11, 18, 30, 50, 85, 140, 230, 380, 640)
    print("Every s2 / s1 from the printed value on is settled at that n, for every q <= p")
    print("   p     s1   n = " + " ".join(f"{n:6d}" for n in horizons))
    for p in (0.2, 0.5, 0.8):
        for s1 in (0.1, 1, 10, 100):
            print(f"{p:4.1f} {s1:6.1f}       " + " ".join(f"{threshold(p, s1, n):6.2f}" for n in horizons), flush=True)
