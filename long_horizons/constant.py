"""Leading constant of D_n for b1 < b2, from a heuristic (NOTES.md, section 5), against the runs in
results/decay-rate.txt. Prints D_n / prediction for n = 20 to 640. Run: python constant.py"""
import re
from pathlib import Path

from scipy.optimize import brentq
from scipy.stats import beta


def predicted(a1, b1, a2, b2, n):
    q, r = a2 / (a2 + b2), b1 / (1 + b2)
    # n E(x - zeta)^+ - 1 for zeta ~ Beta(b2, a2); its zero is the loss rate that makes a test of machine 2 worthless
    surplus = lambda x: n * (x * beta.cdf(x, b2, a2) - (1 - q) * beta.cdf(x, b2 + 1, a2)) - 1
    return beta.cdf(brentq(surplus, 0, 1), b1, a1) * (1 - q ** (1 + r)) / (1 + r)


if __name__ == "__main__":
    for line in (Path(__file__).parent.parent / "results" / "decay-rate.txt").read_text().splitlines():
        prior = [float(x) for x in re.findall(r"[\d.]+", line.split("  r ")[0])]
        ratios = [float(d) / predicted(*prior, 20 * 2 ** i) for i, d in enumerate(line.split("D_n")[1].split())]
        print(line.split("  r ")[0], " ".join(f"{x:.3f}" for x in ratios))
