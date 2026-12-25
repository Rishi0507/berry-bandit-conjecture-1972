"""D_n for a machine 1 with a small mean p, at horizons n = x/p (PROOF.md, Step 18). Equal means, s2 = k s1, b1 fixed.
Prints D_n / (p (k - 1)) as p falls at a fixed x, next to a heuristic that counts only runs whose first pull wins:
E(u - x E(v - u)^+)^+ - E(v - x E(u - v)^+)^+ with u ~ Beta(1, b1) and v ~ Beta(1, b2) independent, the inner mean
being over the other machine. It should be the limit of D_n / p when one loss makes machine 1 the worse pull, and a
lower estimate if not. It is not part of the proof. Run: python small_means.py (20 s)"""
import numpy as np
from numba import njit


@njit(cache=True)
def lead(n, a1, b1, a2, b2):
    """D_n(A, B). value[w1, l1, w2] holds the best value after i pulls, and l2 = i - w1 - l1 - w2."""
    value = np.zeros((n + 1, n + 1, n + 1))
    for i in range(n - 1, -1, -1):
        for w1 in range(i + 1):
            for l1 in range(i - w1 + 1):
                p = (a1 + w1) / (a1 + b1 + w1 + l1)
                for w2 in range(i - w1 - l1 + 1):
                    j = i - w1 - l1
                    q = (a2 + w2) / (a2 + b2 + j)
                    q1 = p * (1 + value[w1 + 1, l1, w2]) + (1 - p) * value[w1, l1 + 1, w2]
                    q2 = q * (1 + value[w1, l1, w2 + 1]) + (1 - q) * value[w1, l1, w2]
                    value[w1, l1, w2] = max(q1, q2)
    return q1 - q2


def heuristic(x, b1, b2):
    """The heuristic for D_n / p, by the midpoint rule. E(v - t)^+ = (1 - t)^(b2 + 1) / (b2 + 1)."""
    t = (np.arange(200000) + 0.5) / 200000
    good = np.maximum(t - x * (1 - t) ** (b2 + 1) / (b2 + 1), 0) * b1 * (1 - t) ** (b1 - 1)
    other = np.maximum(t - x * (1 - t) ** (b1 + 1) / (b1 + 1), 0) * b2 * (1 - t) ** (b2 - 1)
    return np.mean(good - other)


if __name__ == "__main__":
    sizes = (30, 60, 120, 240)
    print("x = np   b1   s2/s1   D_n/(p (s2/s1 - 1)) at n = " + ", ".join(map(str, sizes)) + "   heuristic")
    for x in (0.5, 2, 5):
        for b in (0.5, 1, 3):
            for k in (1.01, 1.5, 4):
                row = [lead(n, b * x / (n - x), b, k * b * x / (n - x), k * b) * n / x / (k - 1) for n in sizes]
                print(f"{x:<8} {b:<4} {k:<7}" + "".join(f" {v:7.4f}" for v in row) + f"   {heuristic(x, b, k * b) / (k - 1):7.4f}", flush=True)
