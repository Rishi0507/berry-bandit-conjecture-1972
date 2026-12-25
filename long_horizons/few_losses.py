"""The pairs of histories with v > 0 in the exact formula (PROOF.md, Step 13) against the rule proven in Step 15.
xi is live with i results and l losses, eta is stopped with j results and l' losses, and e = s1/b1. If the
conjecture holds strictly below n, v > 0 needs l, l' >= 1, l != l', i > l e and n >= floor(l e) + floor(l' e) + 3.
Random equal-mean priors with e between n/7 and n/2.2. Prints the pairs that break the rule and, for each (l, l'), the number of pairs and the
smallest n - (floor(l e) + floor(l' e) + 3), which is 0 where the rule is sharp.
Run: python few_losses.py [seconds] [seed] [n ...]"""
import sys
import time
from math import floor

import numpy as np
from numba import njit

from transitive import advantages, leave_law


@njit(cache=True)
def positive_pairs(n, a1, b1, a2, b2, out):
    """Fills out with rows (i, l, j, l') of the pairs with v > 0 and returns their number."""
    D = advantages(n, a1, b1, a2, b2)
    live, stop, _, _ = leave_law(n, a2, b2, D)
    count = 0
    for i in range(1, n):
        for w in range(i + 1):
            if live[i, w] == 0:
                continue
            for j in range(1, n - i):
                for z in range(j + 1):
                    if stop[j, z] > 0 and D[w, i - w, z, j - z] < -1e-11:
                        out[count] = i, i - w, j, j - z
                        count += 1
    return count


if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]) if len(sys.argv) > 1 else 45, int(sys.argv[2]) if len(sys.argv) > 2 else 1
    horizons = [int(x) for x in sys.argv[3:]] or list(range(8, 21))
    rng, out = np.random.default_rng(seed), np.zeros((20000, 4), np.int64)
    positive_pairs(3, 1.0, 1.0, 2.0, 2.0, out)
    priors = broken = 0
    seen, end = {}, time.time() + seconds
    while time.time() < end:
        n, s, gap = int(rng.choice(horizons)), np.exp(rng.uniform(-4, 4)), np.exp(rng.uniform(-9, 3.5))
        e = n / rng.uniform(2.2, min(7, 0.95 * n))
        p, t, priors = 1 - 1 / e, s + gap, priors + 1
        for i, l, j, k in out[:positive_pairs(n, p * s, (1 - p) * s, p * t, (1 - p) * t, out)].tolist():
            spare = n - (floor(l * e) + floor(k * e) + 3)
            broken += not (l >= 1 and k >= 1 and l != k and i > l * e and spare >= 0)
            count, least = seen.get((l, k), (0, spare))
            seen[l, k] = count + 1, min(least, spare)
    print(f"n {horizons}  priors {priors}  pairs with v > 0 {sum(c for c, _ in seen.values())}  break the rule {broken}")
    for (l, k), (count, least) in sorted(seen.items()):
        print(f"  l {l}, l' {k}: pairs {count:5d}, smallest spare n {least}")
