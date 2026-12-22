"""Tests: the fast solvers must agree with an exact solver in rational arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

import pytest

from berry import TOL, deep_search, grid_search, new_stats


@lru_cache(maxsize=None)
def exact_q(n, a1, b1, a2, b2):
    """Exact (Q1, Q2) with n pulls left."""
    p1, p2 = a1 / (a1 + b1), a2 / (a2 + b2)
    q1 = p1 * (1 + exact_v(n - 1, a1 + 1, b1, a2, b2)) + (1 - p1) * exact_v(n - 1, a1, b1 + 1, a2, b2)
    q2 = p2 * (1 + exact_v(n - 1, a1, b1, a2 + 1, b2)) + (1 - p2) * exact_v(n - 1, a1, b1, a2, b2 + 1)
    return q1, q2


def exact_v(n, a1, b1, a2, b2):
    return max(exact_q(n, a1, b1, a2, b2)) if n else F(0)


def brute(cases):
    """Counters and smallest margin over (n, a1, b1, a2, b2) cases, computed exactly."""
    checked = unproven = violations = 0
    smallest = None
    for n, a1, b1, a2, b2 in cases:
        if a1 / (a1 + b1) >= a2 / (a2 + b2) and a1 + b1 <= a2 + b2 and (a1, b1) != (a2, b2):
            q1, q2 = exact_q(n, a1, b1, a2, b2)
            checked += 1
            unproven += a1 < a2 and (n - 1) * b1 > a1  # outside both known proofs
            violations += q1 - q2 < -TOL
            smallest = q1 - q2 if smallest is None else min(smallest, q1 - q2)
    return checked, unproven, violations, smallest


def grid_cases(L, offs):
    for o1, o2, o3, o4 in product(offs, repeat=4):
        for n in range(1, L):
            for i1, j1, i2, j2 in product(range(L - n), repeat=4):
                yield n, o1 + i1, o2 + j1, o3 + i2, o4 + j2


def deep_cases(N, o1, o2, o3, o4):
    for t in range(N):
        for i in range(t + 1):
            for j in range(t - i + 1):
                for k in range(t - i - j + 1):
                    yield N - t, o1 + i, o2 + j, o3 + k, o4 + t - i - j - k


def test_two_pulls_by_hand():
    # Pull arm 1. On a success its mean is 2/3, so pull it again; on a failure switch to arm 2 (1/2).
    assert exact_v(2, F(1), F(1), F(1), F(1)) == F(1, 2) * (1 + F(2, 3)) + F(1, 2) * F(1, 2) == F(13, 12)


@pytest.mark.parametrize("offs", [[F(1), F(1, 2)], [F(1, 10), F(3, 10)]])
def test_grid_matches_exact(offs):
    L = 8
    counts, worst = new_stats()
    for o in product(offs, repeat=4):
        grid_search(L, *map(float, o), counts, worst)
    checked, unproven, violations, smallest = brute(grid_cases(L, offs))
    assert list(counts) == [checked, unproven, violations]
    assert worst[0] == pytest.approx(float(smallest), abs=1e-12)


@pytest.mark.parametrize("base", [(1, 1, 1, 1), (F(1, 2), F(1, 4), F(3, 4), F(1, 2))])
def test_deep_matches_exact(base):
    N = 10
    counts, worst = new_stats()
    base_q1, base_q2 = deep_search(N, *map(float, base), counts, worst)
    checked, unproven, violations, smallest = brute(deep_cases(N, *map(F, base)))
    assert list(counts) == [checked, unproven, violations]
    assert worst[0] == pytest.approx(float(smallest), abs=1e-12)
    q1, q2 = exact_q(N, *map(F, base))
    assert (base_q1, base_q2) == (pytest.approx(float(q1), abs=1e-12), pytest.approx(float(q2), abs=1e-12))


def test_counts_match_first_implementation():
    # Cases checked and violations, recorded from the first (Java) implementation on 2026-12-22.
    counts, worst = new_stats()
    for o in product([1.0, 0.5], repeat=4):
        grid_search(14, *o, counts, worst)
    assert (counts[0], counts[2]) == (368458, 0)
    for base, expected in [((1.0, 1.0, 1.0, 1.0), (630, 0)), ((0.5, 0.25, 0.75, 0.5), (677, 0))]:
        counts, worst = new_stats()
        deep_search(14, *base, counts, worst)
        assert (counts[0], counts[2]) == expected
