"""Swap argument test.

Equal means p, A = Beta(p s1, (1-p) s1), B = Beta(p t, (1-p) t), t > s1.
pi = optimal policy among those that pull arm 2 first, at priors (A, B).
G(y) = E[reward of pi | arm1 ~ A, arm2 = y] - E[reward of pi | arm1 = y, arm2 ~ A].
Delta(t) = int G dB_t; Delta(s1) = 0. If G is convex, Delta(t) <= 0 and D_n(A,B) >= 0.
"""
import sys
from functools import lru_cache
import numpy as np


def make_policy(n, a1, b1, a2, b2):
    @lru_cache(maxsize=None)
    def V(m, i1, j1, i2, j2):
        if m == 0:
            return 0.0
        return max(Q(m, i1, j1, i2, j2, 1), Q(m, i1, j1, i2, j2, 2))

    @lru_cache(maxsize=None)
    def Q(m, i1, j1, i2, j2, arm):
        if arm == 1:
            r = (a1 + i1) / (a1 + b1 + i1 + j1)
            return r * (1 + V(m - 1, i1 + 1, j1, i2, j2)) + (1 - r) * V(m - 1, i1, j1 + 1, i2, j2)
        r = (a2 + i2) / (a2 + b2 + i2 + j2)
        return r * (1 + V(m - 1, i1, j1, i2 + 1, j2)) + (1 - r) * V(m - 1, i1, j1, i2, j2 + 1)

    def act(m, i1, j1, i2, j2):
        if m == n and i1 + j1 + i2 + j2 == 0:
            return 2
        return 1 if Q(m, i1, j1, i2, j2, 1) > Q(m, i1, j1, i2, j2, 2) else 2

    D = Q(n, 0, 0, 0, 0, 1) - Q(n, 0, 0, 0, 0, 2)
    return act, D


def evaluate(n, act, pa, pb, ys, which):
    """Expected reward of pi; which=1: arm1 Bayesian Beta(pa,pb), arm2 known y.
    which=2: arm1 known y, arm2 Bayesian Beta(pa,pb). Vectorised over ys."""
    # states keyed by counts; weight arrays over ys
    layer = {(0, 0, 0, 0): np.ones_like(ys)}
    total = np.zeros_like(ys)
    for m in range(n, 0, -1):
        nxt = {}
        for (i1, j1, i2, j2), w in layer.items():
            arm = act(m, i1, j1, i2, j2)
            if arm == 1:
                r = (pa + i1) / (pa + pb + i1 + j1) if which == 1 else ys
                win, lose = (i1 + 1, j1, i2, j2), (i1, j1 + 1, i2, j2)
            else:
                r = ys if which == 1 else (pa + i2) / (pa + pb + i2 + j2)
                win, lose = (i1, j1, i2 + 1, j2), (i1, j1, i2, j2 + 1)
            total = total + w * r
            nxt[win] = nxt.get(win, 0) + w * r
            nxt[lose] = nxt.get(lose, 0) + w * (1 - r)
        layer = nxt
    return total


def case(n, p, s1, t, ys):
    a1, b1 = p * s1, (1 - p) * s1
    act, D = make_policy(n, a1, b1, p * t, (1 - p) * t)
    G = evaluate(n, act, a1, b1, ys, 1) - evaluate(n, act, a1, b1, ys, 2)
    return D, G


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    ys = np.linspace(0, 1, 201)
    h = ys[1] - ys[0]
    worst = 0.0
    bad = 0
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    for k in range(N):
        n = int(rng.integers(3, 13))
        p = rng.uniform(0.03, 0.97)
        s1 = 0.2 + rng.exponential(3)
        t = s1 + rng.exponential(2)
        D, G = case(n, p, s1, t, ys)
        sec = (G[2:] - 2 * G[1:-1] + G[:-2]) / h**2
        scale = np.max(np.abs(G)) + 1e-300
        mn = sec.min() / scale
        if mn < -1e-6:
            bad += 1
            if bad <= 10:
                print(f"nonconvex n={n} p={p:.3f} s1={s1:.3f} t={t:.3f} D={D:.3e} minG''/max|G|={mn:.3e} at y={ys[1+sec.argmin()]:.3f}")
        worst = min(worst, mn)
    print(f"{bad} of {N} nonconvex; worst {worst:.3e}")
