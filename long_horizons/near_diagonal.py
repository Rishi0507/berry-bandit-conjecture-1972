"""Gain and loss of PROOF.md, Step 14, per unit of the gap s2 - s1 as machine 2's prior tends to machine 1's.
theta1, theta2 ~ A = Beta(a, b), pi is the best strategy that pulls machine 2 first and its mirror image pulls
machine 1 first. G is the final gap in machine 1 pulls if their paths never meet, else 0. The mean of
(l(theta1) - l(theta2)) (theta2 - theta1) G over theta1 < theta2, with l = p log theta + (1 - p) log(1 - theta),
splits by sign into gain and loss. "odd" is the share of runs with theta1 < p that break the pattern of the proof,
G = 0 if sigma <= n - f and G <= f if not, f = machine 1's first loss. Monte Carlo, about a minute.
Run: python near_diagonal.py [runs]"""
import sys

import numpy as np
from numba import njit

from transitive import advantages


@njit(cache=True)
def paths(X, Y, D, n):
    """G, and machine 2 pulls before the first pull of machine 1. Ties keep the machine just pulled."""
    i, j, u, v, sigma, on1, bar1 = 1, 0, 0, 1, n, False, True
    w1, w2, z1, z2 = X[0], 0, 0, Y[0]
    for t in range(1, n):
        d = D[z1, u - z1, z2, v - z2]
        on1 = d > 1e-12 or (on1 and d >= -1e-12)
        if on1 and sigma == n:
            sigma = v
        d = D[w2, j - w2, w1, i - w1]
        bar1 = d < -1e-12 or (bar1 and d <= 1e-12)
        if on1:
            z1, u = z1 + X[u], u + 1
        else:
            z2, v = z2 + Y[v], v + 1
        if bar1:
            w1, i = w1 + X[i], i + 1
        else:
            w2, j = w2 + Y[j], j + 1
        if i == u:
            return 0, sigma
    return i - u, sigma


@njit(cache=True)
def simulate(n, a, b, runs, seed):
    np.random.seed(seed)
    D, p = advantages(n, a, b, a, b), a / (a + b)
    X, Y = np.zeros(n, np.int64), np.zeros(n, np.int64)
    total, square, odd = np.zeros(2), np.zeros(2), 0
    for _ in range(runs):
        t1, t2 = np.random.beta(a, b), np.random.beta(a, b)
        t1, t2 = max(min(t1, t2), 1e-300), min(max(t1, t2), 1 - 1e-16)
        for k in range(n):
            X[k], Y[k] = np.random.random() < t1, np.random.random() < t2
        g, sigma = paths(X, Y, D, n)
        if g == 0:
            continue
        first = n
        for k in range(n):
            if not X[k]:
                first = k + 1
                break
        odd += t1 < p and (sigma <= n - first or g > first)
        value = (p * np.log(t1 / t2) + (1 - p) * np.log((1 - t1) / (1 - t2))) * (t2 - t1) * g
        side = 0 if value > 0 else 1
        total[side] += abs(value)
        square[side] += value * value
    return total / runs, np.sqrt(square) / runs, odd / runs


if __name__ == "__main__":
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
    for a, b in ((0.5, 0.5), (1, 1), (1, 2), (2, 1), (3, 5)):
        for n in (10, 20, 40, 60):
            (gain, loss), (e1, e2), odd = simulate(n, float(a), float(b), runs, 1)
            print(f"Beta({a}, {b})  n {n:3d}  gain {gain:.4f} +- {e1:.4f}  loss {loss:.5f} +- {e2:.5f}  "
                  f"loss/gain {loss / gain:.3f}  odd {odd:.1e}", flush=True)
