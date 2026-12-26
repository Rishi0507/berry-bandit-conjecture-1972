"""The margin of claim P (PROOF.md, Step 13) as the gap tau = s2 - s1 goes to 0, at the pairs where it is smallest.

At tau = 0, g = v, so the margin is c = d/dtau log(g/v) at tau = 0. For a pair with m = 1 pull left, D_1 is a
difference of means, and c has a closed form (checked once against a central difference). The script takes the
family xi = (2 pulls, 1 win), eta = (n - 3 pulls, (n - 4)//2 + {-1, 0, 1} wins), imposes every condition of claim P
(xi live, eta stopped, v > 0) with the stopping rule at tau = 0, and prints the least c * s1 over a grid in
n (1/2 - p) and s1 / n^2, refined by a local search. One backward pass with layer memory gives the stopping rule.
Floating point. Run: python long_horizons/claim_p_margin.py > results/claim-p-margin.txt (2 min)"""
import math

import numpy as np
from numba import njit


@njit(cache=True)
def prefix_leads(n, a, b):
    """E[k, l] = D_{n-k-l}(A, A + (k wins, l losses)) with machine 1 not yet pulled, A = Beta(a, b)."""
    E = np.full((n + 1, n + 1), np.nan)
    nxt = np.zeros((n + 2, n + 2, n + 2))
    for d in range(n - 1, -1, -1):
        cur = np.zeros((n + 2, n + 2, n + 2))
        for i in range(d + 1):
            for j in range(d - i + 1):
                for k in range(d - i - j + 1):
                    l = d - i - j - k
                    x, y = (a + i) / (a + b + i + j), (a + k) / (a + b + k + l)
                    q1 = x * (1 + nxt[i + 1, j, k]) + (1 - x) * nxt[i, j + 1, k]
                    q2 = y * (1 + nxt[i, j, k + 1]) + (1 - y) * nxt[i, j, k]
                    cur[i, j, k] = max(q1, q2)
                    if i == 0 and j == 0:
                        E[k, l] = q1 - q2
        nxt = cur
    return E


def mean(p, s, r):
    return (p * s + r[1]) / (s + r[0])


def margin(p, s, xi, eta):
    """c for an m = 1 pair; records are (pulls, wins)."""
    def score(r):
        w, l = r[1], r[0] - r[1]
        return (sum(p / (p * s + i) for i in range(w)) + sum((1 - p) / ((1 - p) * s + j) for j in range(l))
                - sum(1 / (s + k) for k in range(r[0])))
    mx, me = mean(p, s, xi), mean(p, s, eta)
    return score(xi) - score(eta) + ((mx - p) / (s + xi[0]) + (me - p) / (s + eta[0])) / (me - mx)


def log_ratio(p, s, tau, xi, eta):
    """log(g/v) for an m = 1 pair at gap tau, directly from the Beta weights and means."""
    def weight(t, r):
        a, b, w, l = p * t, (1 - p) * t, r[1], r[0] - r[1]
        return math.lgamma(a + w) + math.lgamma(b + l) - math.lgamma(t + r[0]) - math.lgamma(a) - math.lgamma(b) + math.lgamma(t)
    t = s + tau
    return (weight(s, eta) + weight(t, xi) - weight(s, xi) - weight(t, eta)
            + math.log(mean(p, s, eta) - mean(p, t, xi)) - math.log(mean(p, t, eta) - mean(p, s, xi)))


def least(n, p, s):
    """Least c * s1 over the family at (p, s1), or None if no member is a claim-P pair."""
    E = prefix_leads(n, p * s, (1 - p) * s)
    live, stop, front = {(0, 0)}, set(), {(0, 0)}
    for v in range(1, n + 1):
        new = set()
        for _, w in front:
            for x in (w, w + 1):
                (stop.add if v == n or E[x, v - x] >= 0 else new.add)((v, x))
        live, front = live | new, new
    xi, best = (2, 1), None
    for z in range((n - 4) // 2 - 1, (n - 4) // 2 + 2):
        eta = (n - 3, z)
        if xi in live and eta in stop and mean(p, s, xi) < mean(p, s, eta):
            best = min(best or (np.inf,), (margin(p, s, xi, eta) * s, eta))
    return best


if __name__ == "__main__":
    p, s, xi, eta, h = 0.47, 60.0, (2, 1), (25, 12), 1e-5
    print(f"closed form c {margin(p, s, xi, eta):.8f}, central difference "
          f"{(log_ratio(p, s, h, xi, eta) - log_ratio(p, s, -h, xi, eta)) / (2 * h):.8f}")
    rng = np.random.default_rng(1)
    for n, K, tries in ((28, 20, 80), (44, 20, 80), (60, 16, 60), (80, 12, 40), (100, 10, 30)):
        found = []
        for u in np.linspace(0.45, 0.8, K):
            for r in np.linspace(0.05, 0.11, K):
                f = least(n, 0.5 - u / n, r * n * n)
                if f:
                    found.append((f, u, r))
        found.sort()
        best = found[0]
        for f, u, r in found[:4]:
            du, dr = 0.5 * 0.35 / (K - 1), 0.5 * 0.06 / (K - 1)
            for _ in range(tries):
                u2, r2 = u + rng.normal() * du, r + rng.normal() * dr
                f2 = least(n, 0.5 - u2 / n, r2 * n * n)
                if f2 and f2[0] < f[0]:
                    f, u, r = f2, u2, r2
                else:
                    du, dr = 0.93 * du, 0.93 * dr
            best = min(best, (f, u, r))
        (cs, eta), u, r = best
        print(f"n = {n:3d}  valid grid points {len(found):3d}/{K * K}  least c * s1 {cs:.3f}  c {cs / (r * n * n):.2e}  "
              f"n(1/2 - p) {u:.3f}  s1/n^2 {r:.4f}  eta {eta}", flush=True)
