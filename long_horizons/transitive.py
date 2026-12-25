"""The exact formula of PROOF.md, Step 13, at random equal-mean priors with s1 < s2. sigma is the first time the
best strategy that starts with machine 2 leaves it, read as a stopping rule on one machine's own results.

    D_n = L0 + G - V,  L0 = E[(theta1 - theta2) (sigma(x) + sigma(y) - n)^+]

L0 >= 0 is proven. V sums over pairs (xi, eta): sigma has not stopped on results xi, stops on eta, and machine 2 is
still the better pull when machine 1 has shown xi and machine 2 eta. G contains the same pairs with the two results
swapped. Claim P says that each swapped term is at least as large. Prints for each n the largest error of the
formula, the priors with V > 0, their pairs, the pairs that break claim P, the smallest (ratio - 1) / (s2 - s1) of
the two terms, the priors with L0 < V and the smallest (D_n - L0) / D_n.
Run: python transitive.py [seconds per n] [n ...]"""
import sys
import time

import numpy as np
from numba import njit


@njit(cache=True)
def advantages(n, a1, b1, a2, b2):
    """D with n - (pulls so far) pulls left, for each state (wins 1, losses 1, wins 2, losses 2)."""
    V, D = np.zeros((n + 2, n + 2, n + 2, n + 2)), np.zeros((n + 1, n + 1, n + 1, n + 1))
    for d in range(n - 1, -1, -1):
        for i in range(d + 1):
            for j in range(d - i + 1):
                for k in range(d - i - j + 1):
                    l = d - i - j - k
                    x, y = (a1 + i) / (a1 + b1 + i + j), (a2 + k) / (a2 + b2 + k + l)
                    q1 = x * (1 + V[i + 1, j, k, l]) + (1 - x) * V[i, j + 1, k, l]
                    q2 = y * (1 + V[i, j, k + 1, l]) + (1 - y) * V[i, j, k, l + 1]
                    V[i, j, k, l], D[i, j, k, l] = max(q1, q2), q1 - q2
    return D


@njit(cache=True)
def leave_law(n, a, b, D):
    """For a machine with prior Beta(a, b): the chance of each state (pulls, wins) before sigma and at sigma, with
    P(sigma = k) and E[theta; sigma = k]."""
    live, stop = np.zeros((n + 1, n + 1)), np.zeros((n + 1, n + 1))
    chance, mean = np.zeros(n + 1), np.zeros(n + 1)
    live[0, 0] = 1
    for k in range(n + 1):
        for w in range(k + 1):
            m, q = live[k, w], (a + w) / (a + b + k)
            if m == 0:
                continue
            if k == n or (k > 0 and D[0, 0, w, k - w] >= -1e-13):
                live[k, w], stop[k, w] = 0, m
                chance[k] += m
                mean[k] += m * q
            else:
                live[k + 1, w + 1] += m * q
                live[k + 1, w] += m * (1 - q)
    return live, stop, chance, mean


@njit(cache=True)
def study(n, a1, b1, a2, b2):
    """D_n, L0, G, V, the pairs in V, those that break claim P and the smallest ratio of their two terms."""
    D = advantages(n, a1, b1, a2, b2)
    live1, stop1, chance1, mean1 = leave_law(n, a1, b1, D)
    live2, stop2, chance2, mean2 = leave_law(n, a2, b2, D)
    main = gain = loss = 0.0
    pairs, breaks, ratio = 0, 0, np.inf
    for k in range(1, n + 1):
        for l in range(n + 1 - k, n + 1):
            main += (k + l - n) * (mean1[k] * chance2[l] - chance1[k] * mean2[l])
    for i in range(1, n):
        for w in range(i + 1):
            gain += stop1[i, w] * max(D[w, i - w, 0, 0], 0) + live1[i, w] * max(-D[w, i - w, 0, 0], 0)
            if live1[i, w] == 0:
                continue
            for j in range(1, n - i):
                for z in range(j + 1):
                    if stop2[j, z] == 0:
                        continue
                    swapped = stop1[j, z] * live2[i, w] * max(D[z, j - z, w, i - w], 0)
                    gain += swapped
                    if D[w, i - w, z, j - z] < -1e-10:
                        term = -live1[i, w] * stop2[j, z] * D[w, i - w, z, j - z]
                        loss += term
                        pairs += 1
                        breaks += swapped < term * (1 - 1e-9)
                        ratio = min(ratio, swapped / term)
    return D[0, 0, 0, 0], main, gain, loss, pairs, breaks, ratio


if __name__ == "__main__":
    seconds, horizons = float(sys.argv[1]) if len(sys.argv) > 1 else 5, [int(x) for x in sys.argv[2:]] or [7, 10, 15, 20, 30]
    study(3, 1.0, 1.0, 1.0, 1.0)
    for n in horizons:
        rng, end = np.random.default_rng(n), time.time() + seconds
        count = broken = uncovered = pairs = breaks = 0
        error, slack, margin = 0.0, np.inf, np.inf
        while time.time() < end:
            p, s, gap = rng.uniform(0.02, 0.98), 0.05 + rng.exponential(3), 10 ** rng.uniform(-4, 1.3)
            t = s + gap
            lead, main, gain, loss, more, bad, ratio = study(n, p * s, (1 - p) * s, p * t, (1 - p) * t)
            count, broken, uncovered = count + 1, broken + (loss > 0), uncovered + (loss > main)
            pairs, breaks = pairs + more, breaks + bad
            error = max(error, abs(lead - main - gain + loss))
            margin = min(margin, (ratio - 1) / gap)
            if lead > 1e-8:
                slack = min(slack, (lead - main) / lead)
        print(f"n = {n:3d}  priors {count:6d}  formula error {error:.0e}  V > 0 {broken:5d}  pairs {pairs:7d}  "
              f"claim P fails {breaks}  min (ratio - 1)/gap {margin:.1e}  L0 < V {uncovered:4d}  "
              f"min (D_n - L0)/D_n {slack:+.0e}", flush=True)
