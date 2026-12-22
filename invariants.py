"""Test candidate lemmas that would imply Berry's conjecture. Run: python invariants.py

Write machine 2 as Beta(q s, (1 - q) s): mean q, concentration s. D_n = Q1 - Q2 is the advantage
of pulling machine 1 first with n pulls left.

Candidate lemma: if machine 1's mean p1 >= q, then D_n never decreases as s grows.
It implies the conjecture: at s = a1 + b1, Berry (1972, Theorem 6.4) gives D_n >= 0 by dominance,
and raising s to a2 + b2 cannot lower D_n.
"""
import numpy as np

from berry import deep_search, new_stats

STEP_TOL = 1e-12  # a decrease smaller than this is rounding


def advantage(n, a1, b1, a2, b2):
    counts, worst = new_stats()
    q1, q2 = deep_search(n, float(a1), float(b1), float(a2), float(b2), counts, worst)
    return q1 - q2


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
    sides = lemma_test(priors=[(0.5, 0.5), (1, 1), (1, 3), (3, 1), (2, 5), (5, 2), (1, 9), (9, 1)],
                       means=np.round(np.arange(0.05, 0.96, 0.05), 10),
                       horizons=(2, 3, 5, 10, 25),
                       concentrations=np.round(np.arange(0.5, 12.0001, 0.25), 10))
    for side, (count, fails, worst) in sides.items():
        label = "p1 >= q (lemma applies)" if side else "p1 < q (lemma not claimed)"
        print(f"{label:28s} sequences {count:4d}, decreasing {fails:4d}, worst step {worst:+.3e}")
