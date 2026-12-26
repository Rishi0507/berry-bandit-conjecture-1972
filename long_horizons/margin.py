"""The size of the margin in PROOF.md, Step 26: the smallest mean gap at which a machine with g more results is as good.

X has mean p + gap and concentration s + g, Y has mean p and concentration s. The table shows gap * s^2 / (g sqrt(h)).
Run: python long_horizons/margin.py > results/margin.txt
"""
import numpy as np
from numba import njit


@njit(cache=True)
def lead(h, a1, b1, a2, b2):
    """D_h of two Beta priors by the identity of Step 2."""
    D = np.empty((h + 1, h + 1, h + 1, h + 1))
    for r in range(h - 1, -1, -1):
        for i in range(r + 1):
            for j in range(r + 1 - i):
                for k in range(r + 1 - i - j):
                    l = r - i - j - k
                    x, y = (a1 + i) / (a1 + b1 + i + j), (a2 + k) / (a2 + b2 + k + l)
                    if r == h - 1:
                        D[i, j, k, l] = x - y
                    else:
                        D[i, j, k, l] = (x * max(D[i + 1, j, k, l], 0) + (1 - x) * max(D[i, j + 1, k, l], 0)
                                         + y * min(D[i, j, k + 1, l], 0) + (1 - y) * min(D[i, j, k, l + 1], 0))
    return D[0, 0, 0, 0]


def critical(h, p, s, g):
    low, high = 0.0, h * g / s ** 2
    for _ in range(40):
        gap = (low + high) / 2
        if lead(h, (p + gap) * (s + g), (1 - p - gap) * (s + g), p * s, (1 - p) * s) >= 0:
            high = gap
        else:
            low = gap
    return high


if __name__ == "__main__":
    horizons = (5, 10, 20, 40)
    print("   p     s   g" + "".join(f"  h = {h:2d}" for h in horizons))
    values = []
    for p in (0.3, 0.5, 0.8):
        for s in (300.0, 3000.0):
            for g in (1, 5, 20):
                row = [critical(h, p, s, g) * s ** 2 / (g * h ** 0.5) for h in horizons]
                values += row
                print(f"{p:4.1f} {s:5.0f} {g:3d}" + "".join(f"  {v:6.3f}" for v in row))
    print(f"smallest {min(values):.3f}, largest {max(values):.3f}")
