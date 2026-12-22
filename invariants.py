"""Test candidate lemmas that would imply Berry's conjecture. Run: python invariants.py

Write machine 2 as Beta(q s, (1 - q) s): mean q, concentration s. D_n = Q1 - Q2 is the advantage
of pulling machine 1 first with n pulls left.

Candidate lemma: if machine 1's mean p1 >= q, then D_n never decreases as s grows.
It implies the conjecture: at s = a1 + b1, Berry (1972, Theorem 6.4) gives D_n >= 0 by dominance,
and raising s to a2 + b2 cannot lower D_n.

Identity (PROOF.md): D_n(A, B) = E[max(D_{n-1}(A', B), 0)] - E[max(-D_{n-1}(A, B'), 0)] = T1 - T2,
where A' and B' are the beliefs after one pull of that machine. The lemma follows from
H1: max(D_n, 0) never decreases in s, for any means, and
H2: T2 never increases in s when p1 >= q.

Known companion fact, checked here as a test of the solver: with the mean fixed, the total value
V_n = max(Q1, Q2) never rises as s grows (Yu 2011, result (ii), https://arxiv.org/abs/1101.4903).
"""
import numpy as np

from berry import deep_search, new_stats

STEP_TOL = 1e-12  # a decrease smaller than this is rounding


def solve(n, a1, b1, a2, b2):
    counts, worst = new_stats()
    return deep_search(n, float(a1), float(b1), float(a2), float(b2), counts, worst)


def advantage(n, a1, b1, a2, b2):
    q1, q2 = solve(n, a1, b1, a2, b2)
    return q1 - q2


def split(n, a1, b1, a2, b2):
    """(T1, T2) of the identity, for n >= 2."""
    p, q = a1 / (a1 + b1), a2 / (a2 + b2)
    t1 = p * max(advantage(n - 1, a1 + 1, b1, a2, b2), 0) + (1 - p) * max(advantage(n - 1, a1, b1 + 1, a2, b2), 0)
    t2 = q * max(-advantage(n - 1, a1, b1, a2 + 1, b2), 0) + (1 - q) * max(-advantage(n - 1, a1, b1, a2, b2 + 1), 0)
    return t1, t2


def identity_test(states):
    """Largest |D_n - (T1 - T2)| over (n, a1, b1, a2, b2) states."""
    worst = 0.0
    for state in states:
        t1, t2 = split(*state)
        worst = max(worst, abs(advantage(*state) - (t1 - t2)))
    return worst


def split_test(priors, means, horizons, concentrations):
    """Count sequences where H1 fails (any means) and where H2 fails (p1 >= q)."""
    h1 = [0, 0]
    h2 = [0, 0]
    for a1, b1 in priors:
        p1 = a1 / (a1 + b1)
        for q in means:
            for n in horizons:
                d = np.diff([max(advantage(n, a1, b1, q * s, (1 - q) * s), 0) for s in concentrations])
                h1[0] += 1
                h1[1] += d.min() < -STEP_TOL
                if q <= p1 and n >= 2:
                    t2 = np.diff([split(n, a1, b1, q * s, (1 - q) * s)[1] for s in concentrations])
                    h2[0] += 1
                    h2[1] += t2.max() > STEP_TOL
    return h1, h2


def value_test(priors, means, horizons, concentrations):
    """Count sequences where V_n rises somewhere as s grows (Yu 2011 says none)."""
    count = rises = 0
    for a1, b1 in priors:
        for q in means:
            for n in horizons:
                v = [max(solve(n, a1, b1, q * s, (1 - q) * s)) for s in concentrations]
                count += 1
                rises += np.diff(v).max() > STEP_TOL
    return count, rises


def lemma_test(priors, means, horizons, concentrations):
    """For each machine 1 prior, machine 2 mean and horizon, check D_n is nondecreasing in s."""
    sides = {True: [0, 0, np.inf], False: [0, 0, np.inf]}  # p1 >= q: sequences, failures, worst step
    for a1, b1 in priors:
        p1 = a1 / (a1 + b1)
        for q in means:
            for n in horizons:
                d = np.diff([advantage(n, a1, b1, q * s, (1 - q) * s) for s in concentrations])
                row = sides[bool(q <= p1)]
                row[0] += 1
                row[1] += d.min() < -STEP_TOL
                row[2] = min(row[2], d.min())
    return sides


if __name__ == "__main__":
    grid = dict(priors=[(0.5, 0.5), (1, 1), (1, 3), (3, 1), (2, 5), (5, 2), (1, 9), (9, 1)],
                means=np.round(np.arange(0.05, 0.96, 0.05), 10),
                horizons=(2, 3, 5, 10, 25),
                concentrations=np.round(np.arange(0.5, 12.0001, 0.25), 10))
    sides = lemma_test(**grid)
    for side, (count, fails, worst) in sides.items():
        label = "p1 >= q (lemma applies)" if side else "p1 < q (lemma not claimed)"
        print(f"{label:28s} sequences {count:4d}, decreasing {fails:4d}, worst step {worst:+.3e}")
    count, rises = value_test(**grid)
    print(f"{'V_n vs s (Yu 2011)':28s} sequences {count:4d}, rising {rises:4d}")
    rng = np.random.default_rng(1)
    states = [(int(rng.integers(2, 25)), *rng.uniform(0.3, 8, 4)) for _ in range(300)]
    print(f"{'identity D = T1 - T2':28s} states    300, largest error {identity_test(states):.1e}")
    small = dict(grid, priors=grid["priors"][:6], means=np.round(np.arange(0.1, 0.91, 0.1), 10),
                 horizons=(2, 3, 5, 10, 20))
    (n1, f1), (n2, f2) = split_test(**small)
    print(f"{'H1 (any means)':28s} sequences {n1:4d}, decreasing {f1:4d}")
    print(f"{'H2 (p1 >= q)':28s} sequences {n2:4d}, increasing {f2:4d}")
