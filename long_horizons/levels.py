"""Tests the path claims of PROOF.md, Step 27, on the exact best plans. For each prior the margin eps is the smallest number
that makes rule (1) true at every state. Then random stacks test the bounds (a) and (b) on the idle values, the sign rule
(3), and the bound on E[number of steps before the paths meet]. Run: python long_horizons/levels.py (1 min)
"""
import numpy as np
from numba import njit

from transitive import advantages


@njit(cache=True)
def margin(D, n, p, s2):
    """The largest X_i - Y_j at which machine 2 is not worse, or the reverse, over all states after the first pull."""
    eps = 0.0
    for i in range(n):
        for w in range(i + 1):
            x = s2 * (w - p * i) / (s2 + i)
            for j in range(n - i):
                for v in range(j + 1):
                    if i + j:
                        gap, d = x - s2 * (v - p * j) / (s2 + j), D[w, i - w, v, j - v]
                        if (gap > 0 and d <= 0) or (gap < 0 and d >= 0):
                            eps = max(eps, abs(gap))
    return eps


@njit(cache=True)
def walk(D, n, p, s2, eps, stacks, seed):
    """Counts broken claims, returns them with the mean number of steps before the meeting and the most turns."""
    np.random.seed(seed)
    broken, steps, most = np.zeros(3), 0, 0
    X, Y, x, y = np.zeros(n + 1), np.zeros(n + 1), np.zeros(n + 1, np.int64), np.zeros(n + 1, np.int64)
    for _ in range(stacks):
        for t in range(n):
            x[t + 1], y[t + 1] = x[t] + (np.random.random() < p), y[t] + (np.random.random() < p)
            X[t + 1] = s2 * (x[t + 1] - p * (t + 1)) / (s2 + t + 1)
            Y[t + 1] = s2 * (y[t + 1] - p * (t + 1)) / (s2 + t + 1)
        i, j, i2, j2, on, on2, turns, turns2 = 0, 1, 1, 0, 2, 1, 0, 0
        for t in range(1, n):
            if i == i2:
                break
            d, d2 = D[x[i], i - x[i], y[j], j - y[j]], D[y[j2], j2 - y[j2], x[i2], i2 - x[i2]]
            new, new2 = (1 if d > 0 else 2 if d < 0 else on), (2 if d2 > 0 else 1 if d2 < 0 else on2)
            turns, turns2, on, on2 = turns + (new != on), turns2 + (new2 != on2), new, new2
            steps, most = steps + 1, max(most, turns + turns2)
            broken[0] += (Y[j] if on == 1 else X[i]) > turns * eps + 1e-9
            broken[0] += (Y[j2] if on2 == 1 else X[i2]) > turns2 * eps + 1e-9
            broken[1] += on == 2 and X[i] < -(turns + 1) * eps - 1e-9
            broken[1] += on2 == 1 and Y[j2] < -(turns2 + 1) * eps - 1e-9
            broken[2] += ((on == 2) - (on2 == 2)) * (X[i2] + Y[j]) < -(turns + turns2 + 4) * eps - 1e-9
            i, j, i2, j2 = i + (on == 1), j + (on == 2), i2 + (on2 == 1), j2 + (on2 == 2)
    return broken, steps / stacks, most


if __name__ == "__main__":
    rng, total, table = np.random.default_rng(27), np.zeros(3), []
    for trial in range(240):
        n, p = int(rng.integers(11, 41)), rng.uniform(0.1, 0.9)
        s1 = n ** rng.uniform(0.3, 2)
        s2 = s1 + rng.uniform(0, 1) ** 3 * n
        D = advantages(n, p * s1, (1 - p) * s1, p * s2, (1 - p) * s2)
        eps = margin(D, n, p, s2)
        broken, steps, most = walk(D, n, p, s2, eps, 20000, trial)
        total += broken
        table.append((eps, steps / np.sqrt(n), most))
    table = np.array(table)
    print(f"priors {len(table)}, stacks {20000 * len(table)}: broken (a) {total[0]:.0f}, (b) {total[1]:.0f}, (3) {total[2]:.0f}")
    print(f"margin eps: smallest {table[:, 0].min():.4f}, median {np.median(table[:, 0]):.3f}, largest {table[:, 0].max():.2f}")
    print(f"mean steps before the meeting / sqrt(n): {table[:, 1].min():.2f} to {table[:, 1].max():.2f}")
    print(f"most turns before the meeting on one pair of stacks: {table[:, 2].max():.0f}")
