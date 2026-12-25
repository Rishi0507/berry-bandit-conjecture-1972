"""How fast D_n falls, against the rate n^(-b1/(1 + b2)) of PROOF.md, Step 11.
Prints D_n for n = 20 to 640 and the decay exponent log2(D_n / D_2n). Run: python rate.py"""
from math import log2

from longD2 import D

PAIRS = [(1, 0.1, 1, 0.3), (1, 0.3, 1, 0.6), (1, 0.5, 1, 1), (1, 1, 1, 2), (1, 2, 2, 4), (1, 2, 1.5, 3)]
HORIZONS = [20, 40, 80, 160, 320, 640]

if __name__ == "__main__":
    for a1, b1, a2, b2 in PAIRS:
        d = [D(n, float(a1), float(b1), float(a2), float(b2)) for n in HORIZONS]
        rates = [log2(x / y) for x, y in zip(d, d[1:])]
        print(f"Beta({a1}, {b1}) vs Beta({a2}, {b2})  r {b1 / (1 + b2):.3f}  exponents",
              " ".join(f"{x:.3f}" for x in rates), " D_n", " ".join(f"{x:.5f}" for x in d), flush=True)
