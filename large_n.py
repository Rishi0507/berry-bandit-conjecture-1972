"""Evidence for PROOF.md, Step 8: the needed-triples induction for large n. Run: python large_n.py

Equal means p, A = Beta(pa, (1 - p) a), B = Beta(pb, (1 - p) b), a <= b. Lemma F unrolled from K_n needs
F_h(c, d) >= 0 only at needed triples (h, c, d), and at those only the bad-branch conditions
D_{h-1}(A+v, B+u-) >= 0 where u- is bad. Each condition is sorted by what proves it:
  conjecture : A+v has no more data than B+u- (the conjecture at a lower horizon)
  Berry      : A+v >=^{h-2} B+u- (Berry and Fristedt 1985, Corollary 4.3.7)
  HM step    : swap side, from the triple's sign condition, HM and F_{h-1}(c, d) >= 0
  corner     : same side, nothing yet
HM: with s_X > s_Y + 1, D_h(Y, X) < 0 implies D_{h-1}(Y, X) <= 0.
"""
from collections import Counter

import numpy as np

from invariants import advantage

TOL = 1e-12


def berry_ordered(a1, b1, a2, b2, m):
    """Machine 1's posterior mean is at least machine 2's after any common data of size <= m."""
    return all((a1 + s) / (a1 + b1 + s + f) >= (a2 + s) / (a2 + b2 + s + f) - TOL
               for s in range(m + 1) for f in range(m + 1 - s))


def needed_triples(n, p, a, b, tally):
    """Walk the needed triples down from K_n, count every bad-branch condition in tally.
    Returns the gaps s(A+d) - s(B+c-) at corner conditions."""
    A, B = (p * a, (1 - p) * a), (p * b, (1 - p) * b)
    arm = lambda prior, o: (prior[0] + o[0], prior[1] + o[1])
    memo = {}

    def D(h, u, v):
        """D_h(A + u, B + v)."""
        if (h, u, v) not in memo:
            memo[(h, u, v)] = advantage(h, *arm(A, u), *arm(B, v))
        return memo[(h, u, v)]

    good = lambda o: o[0] >= p * (o[0] + o[1]) - TOL
    win, loss = (lambda o: (o[0] + 1, o[1])), (lambda o: (o[0], o[1] + 1))
    seen, stack, hm_triples, corner_gaps = set(), [], [], []
    if D(n - 1, (0, 0), (1, 0)) < -TOL:
        stack.append((n - 1, (1, 0), (0, 0)))
    while stack:
        h, c, d = stack.pop()
        if (h, c, d) in seen:
            continue
        seen.add((h, c, d))
        tally["sign condition fails"] += D(h, d, c) >= -TOL  # every triple has D_h(A+d, B+c) < 0
        tally["F negative"] += D(h, c, d) + D(h, d, c) < -TOL  # Lemma N's conclusion; K_n at the first triple
        if h == 1:
            continue
        for side, (u, v) in (("same", (c, d)), ("swap", (d, c))):  # offset u moves, v stays
            if D(h - 1, v, win(u)) < -TOL:
                stack.append((h - 1, win(u), v))
            if not good(loss(u)):
                X, Y = arm(A, v), arm(B, loss(u))
                if sum(X) <= sum(Y) + TOL:
                    kind = "conjecture"
                elif berry_ordered(*X, *Y, h - 2):
                    kind = "Berry"
                elif side == "swap":
                    kind = "HM step"
                    tally["HM step fails"] += D(h - 1, u, v) > TOL  # D_{h-1}(A+d, B+c) <= 0
                    tally["HM gap <= 1"] += sum(arm(B, v)) - sum(arm(A, u)) <= 1  # s(B+c) - s(A+d)
                    hm_triples.append((h - 1, v, u))
                else:
                    kind = "corner"
                    tally["corner, one horizon up negative"] += D(h, v, loss(u)) < -TOL
                    tally["corner with b - a > 1"] += b - a > 1
                    tally[("corner offset", u)] += 1
                    corner_gaps.append(sum(X) - sum(Y))
                tally[kind] += 1
                tally["negative"] += D(h - 1, v, loss(u)) < -TOL
            if D(h - 1, v, loss(u)) < -TOL:
                stack.append((h - 1, u, v))
                if good(loss(u)):
                    stack.append((h - 1, loss(u), v))
    tally["triples"] += len(seen)
    tally["D_n negative"] += advantage(n, *A, *B) < -TOL
    tally["HM triple not needed"] += sum(triple not in seen for triple in hm_triples)
    return corner_gaps


def tie_mean(h, a, s, p):
    """Mean m of machine 2, Beta(m s, (1 - m) s), at which D_h(Beta(pa, (1 - p) a), machine 2) = 0."""
    lo, hi = 1e-9, 1 - 1e-9
    for _ in range(45):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if advantage(h, p * a, (1 - p) * a, m * s, (1 - m) * s) > 0 else (lo, m)
    return (lo + hi) / 2


def hm_test(count, seed, horizon=20):
    """HM in threshold form at gaps s - a from 1 to 3: the tie mean never falls as h grows."""
    rng = np.random.default_rng(seed)
    falls, smallest = 0, 1.0
    for _ in range(count):
        p, a = rng.uniform(0.02, 0.98), rng.uniform(0.05, 10)
        s = a + rng.uniform(1, 3)
        step = np.diff([tie_mean(h, a, s, p) for h in range(1, horizon + 1)]).min()
        falls += step < -1e-9
        smallest = min(smallest, step)
    return count, falls, smallest


if __name__ == "__main__":
    rng = np.random.default_rng(15)
    for lo, hi, count in ((8, 16, 3000), (17, 20, 250)):
        tally, gaps = Counter(), []
        for _ in range(count):
            n, p, a = int(rng.integers(lo, hi + 1)), rng.uniform(0.03, 0.97), rng.exponential(3) + 0.05
            gaps += needed_triples(n, p, a, a + rng.exponential(2), tally)
        total = sum(tally[k] for k in ("conjecture", "Berry", "HM step", "corner"))
        print(f"{f'needed triples, n = {lo} to {hi}':32s} cases {count:5d}, triples {tally['triples']:8d}, "
              f"sign condition fails {tally['sign condition fails']}, F negative {tally['F negative']}, "
              f"D_n negative {tally['D_n negative']}")
        print(f"{'  bad-branch conditions':32s} {total:7d}: conjecture {tally['conjecture']}, Berry {tally['Berry']}, "
              f"HM step {tally['HM step']}, corner {tally['corner']}, negative {tally['negative']}")
        print(f"{'  HM step':32s} fails {tally['HM step fails']}, gap <= 1 {tally['HM gap <= 1']}, "
              f"triple (h-1, c, d) not needed {tally['HM triple not needed']}")
        print(f"{'  corner':32s} one horizon up negative {tally['corner, one horizon up negative']}, "
              f"smallest gap {min(gaps, default=float('nan')):.3f}, with b - a > 1 {tally['corner with b - a > 1']}")
        offsets = sorted((k[1], v) for k, v in tally.items() if isinstance(k, tuple))
        print(f"{'  corner offsets c':32s} " + ", ".join(f"{c}: {v}" for c, v in offsets))
    tally = Counter()
    needed_triples(12, 0.1249, 3.256, 4.188, tally)  # where Step 7's route fails: D_3(A+(1,7), B-) < 0
    print(f"{'Step 7 failure, n = 12':32s} triples {tally['triples']}, negative {tally['negative']}")
    count, falls, smallest = hm_test(250, seed=16)
    print(f"{'HM, gaps 1 to 3, h <= 20':32s} cases {count:5d}, tie mean falls {falls}, smallest step {smallest:+.3e}")
