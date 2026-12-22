"""Search for counterexamples to Berry's (1972) conjecture on the two-armed Bernoulli bandit.

Arm i has prior Beta(a_i, b_i). You make n pulls and want the most expected successes, with no
discounting. Berry conjectured: if a1/(a1+b1) >= a2/(a2+b2) and a1+b1 <= a2+b2, pulling arm 1
first is optimal for every n.

Both searches solve the Bellman recursion in floating point:
    V_0 = 0
    Q1 = p1 (1 + V_{n-1}(a1+1, b1, a2, b2)) + (1 - p1) V_{n-1}(a1, b1+1, a2, b2),  p1 = a1/(a1+b1)
    Q2 = the same for arm 2,  V_n = max(Q1, Q2)
A state that meets the hypotheses is a violation when Q2 exceeds Q1 by more than TOL.

Known proofs cover part of the hypotheses: every n when a1 >= a2 (Berry 1972, Corollary 2 in
Zhang and Wu 2023), and n <= a1/b1 + 1 (Zhang and Wu 2023, Theorem 7). The searches also count
the cases outside both.

Usage:
    python berry.py grid L [OFFSETS]      priors o+k on a grid, every horizon n < L
    python berry.py deep N [O1 O2 O3 O4]  states reachable from one base prior, horizons up to N
"""
import sys
import time

import numpy as np
from numba import njit

TOL = 1e-9
EPS = 1e-9  # rounding slack for offsets like 0.1; real gaps between grid values are at least 0.01


@njit(cache=True, inline="always")
def _meets_hypotheses(a1, b1, a2, b2):
    # EPS keeps boundary cases (equal means or sums) that rounding would drop. Identical arms give q1 == q2: skip them.
    return (a1 * (a2 + b2) >= a2 * (a1 + b1) - EPS and a1 + b1 <= a2 + b2 + EPS
            and not (abs(a1 - a2) < EPS and abs(b1 - b2) < EPS))


@njit(cache=True, error_model="numpy")
def grid_search(L, o1, o2, o3, o4, counts, worst):
    """Priors (o1+i1, o2+j1, o3+i2, o4+j2) and every horizon n < L, with each index below L - n."""
    s1, s2, s3 = L, L * L, L * L * L
    checked = unproven = violations = 0  # counts: checked, not covered by a known proof, violations
    smallest = worst[0]
    prev = np.zeros(L * s3)  # V_{n-1}, valid on indices below L - n + 1
    cur = np.zeros(L * s3)
    for n in range(1, L):
        B = L - n
        for i1 in range(B):
            for j1 in range(B):
                for i2 in range(B):
                    for j2 in range(B):
                        a1, b1, a2, b2 = o1 + i1, o2 + j1, o3 + i2, o4 + j2
                        x = i1 * s3 + j1 * s2 + i2 * s1 + j2
                        p1, p2 = a1 / (a1 + b1), a2 / (a2 + b2)
                        q1 = p1 * (1 + prev[x + s3]) + (1 - p1) * prev[x + s2]
                        q2 = p2 * (1 + prev[x + s1]) + (1 - p2) * prev[x + 1]
                        cur[x] = max(q1, q2)
                        if _meets_hypotheses(a1, b1, a2, b2):
                            checked += 1
                            if a1 < a2 - EPS and (n - 1) * b1 > a1 + EPS:  # outside both known proofs
                                unproven += 1
                            d = q1 - q2
                            if d < -TOL:
                                violations += 1
                            if d < smallest:
                                smallest = d
                                worst[0], worst[1], worst[2], worst[3], worst[4], worst[5] = d, n, a1, b1, a2, b2
        prev, cur = cur, prev
    counts[0] += checked
    counts[1] += unproven
    counts[2] += violations


@njit(cache=True, error_model="numpy")
def deep_search(N, o1, o2, o3, o4, counts, worst):
    """Every state base + (i, j, k, l) at depth t = i+j+k+l < N, with horizon n = N - t.

    Solves one depth layer at a time, so memory grows as N^3. Returns (Q1, Q2) at the base.
    """
    W = N + 1
    si, sj = W * W, W  # triple (i, j, k) -> i*si + j*sj + k, and l = t - i - j - k
    nxt = np.zeros(W * si)  # depth t + 1, so n - 1 pulls left; depth N has V_0 = 0
    cur = np.zeros(W * si)
    base_q1 = base_q2 = 0.0
    checked = unproven = violations = 0  # counts: checked, not covered by a known proof, violations
    smallest = worst[0]
    for t in range(N - 1, -1, -1):
        n = N - t
        for i in range(t + 1):
            for j in range(t - i + 1):
                for k in range(t - i - j + 1):
                    a1, b1, a2, b2 = o1 + i, o2 + j, o3 + k, o4 + t - i - j - k
                    x = i * si + j * sj + k
                    p1, p2 = a1 / (a1 + b1), a2 / (a2 + b2)
                    q1 = p1 * (1 + nxt[x + si]) + (1 - p1) * nxt[x + sj]
                    q2 = p2 * (1 + nxt[x + 1]) + (1 - p2) * nxt[x]  # same triple, l + 1
                    cur[x] = max(q1, q2)
                    if _meets_hypotheses(a1, b1, a2, b2):
                        checked += 1
                        if a1 < a2 - EPS and (n - 1) * b1 > a1 + EPS:  # outside both known proofs
                            unproven += 1
                        d = q1 - q2
                        if d < -TOL:
                            violations += 1
                        if d < smallest:
                            smallest = d
                            worst[0], worst[1], worst[2], worst[3], worst[4], worst[5] = d, n, a1, b1, a2, b2
                    base_q1, base_q2 = q1, q2
        nxt, cur = cur, nxt
    counts[0] += checked
    counts[1] += unproven
    counts[2] += violations
    return base_q1, base_q2  # the last state visited is the base, at t = 0


def new_stats():
    """Counters (checked, not covered by a known proof, violations) and the worst case (margin, n, a1, b1, a2, b2)."""
    return np.zeros(3, np.int64), np.full(6, np.inf)


def main(argv):
    mode, size = argv[1], int(argv[2])
    counts, worst = new_stats()
    start = time.perf_counter()
    if mode == "grid":
        offs = [float(o) for o in (argv[3] if len(argv) > 3 else "1").split(",")]
        for o1 in offs:
            for o2 in offs:
                for o3 in offs:
                    for o4 in offs:
                        grid_search(size, o1, o2, o3, o4, counts, worst)
    elif mode == "deep":
        base = [float(o) for o in argv[3:7]] or [1.0] * 4
        deep_search(size, *base, counts, worst)
    else:
        sys.exit(__doc__)
    d, n, a1, b1, a2, b2 = worst
    print(f"{mode} {' '.join(argv[2:])}: {counts[0]:,} cases ({counts[1]:,} not covered by a known proof), "
          f"{counts[2]} violations, smallest margin {d:.3e} at n={n:.0f}, "
          f"Beta({a1:g},{b1:g}) vs Beta({a2:g},{b2:g})")
    print(f"time {time.perf_counter() - start:.1f} s")


if __name__ == "__main__":
    main(sys.argv)
