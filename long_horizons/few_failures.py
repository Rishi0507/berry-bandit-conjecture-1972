"""D_n when machine 1 has few pseudo-losses, against the size in PROOF.md, Step 16. With s = a1 + b1, T = n / s,
kappa = b1 log T, r = b1 / (1 + b1) and mu = s2/s1 - 1, the conclusion there compares D_n with M T^-r, where
M = min(1, kappa) min(1, mu (1 + kappa)). Prints the smallest and the largest D_n / (M T^-r) for each b1, over n, a1
and mu with T >= 10. The ratio falls as s grows, so its size matters only at fixed a1: there it should not fall to 0
with b1. For b1 <= 0.001 these horizons lie inside the range of Step 15. Equal means, about 20 s.
Run: python few_failures.py"""
import numpy as np

from transitive import advantages

if __name__ == "__main__":
    print("b1        smallest D_n/(M T^-r)     largest")
    for b in (0.2, 0.05, 0.01, 0.001, 0.0001):
        rows = []
        for n in (11, 20, 40, 60):
            for a in (0.1, 0.3, 1.0, 3.0):
                s = a + b
                if n / s < 10:
                    continue
                for mu in (1e-4, 0.01, 0.1, 1.0, 10.0):
                    lead = advantages(n, a, b, a * (1 + mu), b * (1 + mu))[0, 0, 0, 0]
                    kappa = b * np.log(n / s)
                    size = min(1, kappa) * min(1, mu * (1 + kappa)) * (n / s) ** (-b / (1 + b))
                    rows.append((lead / size, n, a, mu))
        (low, *at), (high, *top) = min(rows), max(rows)
        print(f"{b:<8} {low:8.3f} at n, a1, mu = {at}   {high:8.3f} at {top}", flush=True)
