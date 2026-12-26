"""Test the claims in PROOF.md that would imply Berry's conjecture. Run: python invariants.py

Write machine 2 as Beta(q s, (1 - q) s): mean q, concentration s. D_n = Q1 - Q2 is the advantage
of pulling machine 1 first with n pulls left, and p1 is machine 1's mean.

Identity (Berry 1972): D_n(A, B) = E[max(D_{n-1}(A', B), 0)] - E[max(-D_{n-1}(A, B'), 0)] = T1 - T2,
where A' and B' are the beliefs after one pull of that machine.

H1: max(D_n, 0) never decreases in s, for any means. With p1 >= q this is Lemma S, which gives the
conjecture together with strict dominance (proven in PROOF.md, Step 4): D_n > 0 when p1 > q and both
have the same concentration.
H2*: where D_n > 0, T2 never increases in s. H1 at n - 1 and H2* at n would give H1 at n, but H2* is
false: see h2star_counterexample.
Lemma M, which asked D_n itself never to decrease in s when p1 >= q, is false: see boundary_test.

Known fact, checked here as a test of the solver: with the mean fixed, the total value
V_n = max(Q1, Q2) never rises as s grows (Yu 2011, result (ii), https://arxiv.org/abs/1101.4903).
"""
import numpy as np

from berry import deep_search, new_stats

STEP_TOL = 1e-12  # a change smaller than this is rounding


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


def boundary_test(count, seed):
    """q just below p1, fine grid in s. Returns Lemma M failures, those where D > 0 or s >= a1 + b1,
    H1 failures, and the largest drop of D as (step, n, a1, b1, q, s)."""
    rng = np.random.default_rng(seed)
    concentrations = np.arange(1, 321) / 20
    fails = fails_positive = fails_covered = h1_fails = 0
    largest = (0.0,)
    for _ in range(count):
        a1, b1 = rng.uniform(0.1, 3), rng.uniform(0.5, 12)
        q = a1 / (a1 + b1) * rng.uniform(0.9, 1)
        n = int(rng.integers(2, 14))
        d = np.array([advantage(n, a1, b1, q * s, (1 - q) * s) for s in concentrations])
        step = np.diff(d)
        drop = step < -STEP_TOL
        if drop.any():
            fails += 1
            fails_positive += bool((drop & (d[:-1] > STEP_TOL)).any())
            fails_covered += bool((drop & (concentrations[:-1] >= a1 + b1)).any())
            i = int(np.argmin(step))
            if step[i] < largest[0]:
                largest = (step[i], n, a1, b1, q, concentrations[i])
        h1_fails += np.diff(np.maximum(d, 0)).min() < -STEP_TOL
    return fails, fails_positive, fails_covered, h1_fails, largest


def h2_test(count, seed):
    """Means within 25% of each other, any order. Returns sequences with D > 0 somewhere and how many
    of them break H1, break H2* (T2 rises between two points where D > 0), and have the win term of
    T2 rise there; then points with D > 0 and how many of them have a positive loss term."""
    rng = np.random.default_rng(seed)
    concentrations = np.arange(1, 121) / 10
    nontrivial = h1_fails = h2_fails = win_rises = points = loss_points = 0
    for _ in range(count):
        a1, b1 = rng.uniform(0.1, 6), rng.uniform(0.1, 12)
        q = min(max(a1 / (a1 + b1) * rng.uniform(0.8, 1.25), 0.005), 0.995)
        n = int(rng.integers(2, 13))
        d = np.array([advantage(n, a1, b1, q * s, (1 - q) * s) for s in concentrations])
        positive = (d[:-1] > STEP_TOL) & (d[1:] > STEP_TOL)
        if not positive.any():
            continue
        nontrivial += 1
        h1_fails += np.diff(np.maximum(d, 0)).min() < -STEP_TOL
        win = np.array([max(-advantage(n - 1, a1, b1, q * s + 1, (1 - q) * s), 0) for s in concentrations])
        loss = np.array([max(-advantage(n - 1, a1, b1, q * s, (1 - q) * s + 1), 0) for s in concentrations])
        h2_fails += bool((np.diff(q * win + (1 - q) * loss)[positive] > STEP_TOL).any())
        win_rises += bool((np.diff(win)[positive] > STEP_TOL).any())
        points += int((d > STEP_TOL).sum())
        loss_points += int(((d > STEP_TOL) & (loss > STEP_TOL)).sum())
    return nontrivial, h1_fails, h2_fails, win_rises, points, loss_points


def win_test(count, seed):
    """Win term W(s) = max(-D_{n-1}(A, B_s^+), 0) with no condition on D_n, half the priors in the
    small-mean corner where Lemma M fails. Returns {q <= p1: [sequences, sequences where W rises]}."""
    rng = np.random.default_rng(seed)
    concentrations = np.arange(1, 201) / 20
    sides = {True: [0, 0], False: [0, 0]}
    for _ in range(count):
        if rng.random() < 0.5:
            a1, b1 = rng.uniform(0.1, 1.5), rng.uniform(3, 15)
        else:
            a1, b1 = rng.uniform(0.2, 8, 2)
        p1 = a1 / (a1 + b1)
        q = min(max(p1 * rng.uniform(0.85, 1.18), 0.002), 0.998)
        n = int(rng.integers(2, 15))
        w = [max(-advantage(n - 1, a1, b1, q * s + 1, (1 - q) * s), 0) for s in concentrations]
        row = sides[bool(q <= p1)]
        row[0] += 1
        row[1] += np.diff(w).max() > STEP_TOL
    return sides


def k_test(count, seed):
    """Equal means p, s1 <= s2. K_n: D_{n-1}(A+, B) + D_{n-1}(A, B+) >= 0 where D_{n-1}(A, B+) < 0.
    Returns cases, cases where D_{n-1}(A, B+) < 0, and failures there."""
    rng = np.random.default_rng(seed)
    active = fails = 0
    for _ in range(count):
        p, s1 = rng.uniform(0.01, 0.99), rng.uniform(0.1, 15)
        s2 = s1 + rng.exponential(3)
        n = int(rng.integers(2, 31))
        a1, b1, a2, b2 = p * s1, (1 - p) * s1, p * s2, (1 - p) * s2
        d_b_plus = advantage(n - 1, a1, b1, a2 + 1, b2)
        active += d_b_plus < 0
        fails += d_b_plus < 0 and advantage(n - 1, a1 + 1, b1, a2, b2) + d_b_plus < -STEP_TOL
    return count, active, fails


def small_horizon_check(count, seed):
    """Exact rational check of the n = 2 and n = 3 proofs in PROOF.md, Step 5. Returns the number of
    cases and of mismatches: closed forms of D_2(A+, B) and D_2(A, B+), the formula for S, D_3 >= 0,
    and E[theta^2] ordering with D_2 >= 0 for general means."""
    from fractions import Fraction as F
    from test_berry import exact_q

    def d(n, *prior):
        q1, q2 = exact_q(n, *prior)
        return q1 - q2

    rng = np.random.default_rng(seed)
    mismatches = 0
    for _ in range(count):
        p, s1 = F(int(rng.integers(1, 100)), 100), F(int(rng.integers(1, 401)), 40)
        s2 = s1 + F(int(rng.integers(0, 401)), 40)
        a1, b1, a2, b2 = p * s1, (1 - p) * s1, p * s2, (1 - p) * s2
        pp, qp = (a1 + 1) / (s1 + 1), (a2 + 1) / (s2 + 1)
        ppp, ppm, qpp, qpm = (a1 + 2) / (s1 + 2), (a1 + 1) / (s1 + 2), (a2 + 2) / (s2 + 2), (a2 + 1) / (s2 + 2)
        win1, win2 = d(2, a1 + 1, b1, a2, b2), d(2, a1, b1, a2 + 1, b2)
        mismatches += win1 != pp * (ppp - p) + (1 - pp) * max(ppm - p, 0)
        mismatches += win2 != p * (pp - qp) - qp * (qpp - p) - (1 - qp) * max(qpm - p, 0)
        mismatches += win1 + win2 != ((1 + p) * (pp - qp) if p < F(1, 2) else pp * ppp - qp * qpp)
        mismatches += d(3, a1, b1, a2, b2) < 0
        q = p * F(int(rng.integers(1, 101)), 100)
        second = lambda m, t: m * (m * t + 1) / (t + 1)
        mismatches += second(p, s1) < second(q, s2) or d(2, a1, b1, q * s2, (1 - q) * s2) < 0
    return count, mismatches


def horizon_four_check(count, seed):
    """Exact rational check of each closed form, identity and inequality in the n = 4 proof (PROOF.md,
    Step 6), at equal means p and s1 <= s2. Returns the number of cases and of failed checks."""
    from fractions import Fraction as F
    from test_berry import exact_q

    pos = lambda v: max(v, 0)
    up = lambda X: ((X[0] * X[1] + 1) / (X[1] + 1), X[1] + 1)  # (mean, concentration) after a win
    dn = lambda X: (X[0] * X[1] / (X[1] + 1), X[1] + 1)  # after a loss

    def d(n, X, Y):
        q1, q2 = exact_q(n, X[0] * X[1], (1 - X[0]) * X[1], Y[0] * Y[1], (1 - Y[0]) * Y[1])
        return q1 - q2

    rng = np.random.default_rng(seed)
    fails = 0
    for i in range(count):
        p = [F(1, 3), F(1, 2), F(2, 3)][i % 3] if i % 5 == 0 else F(int(rng.integers(1, 1000)), 1000)
        a = F(int(rng.integers(1, 601)), 60)
        b = a + F(int(rng.integers(0, 601)), 60)
        A, B = (p, a), (p, b)
        Ap, Am, Bp, Bm = up(A), dn(A), up(B), dn(B)
        App, Apm, Bpp, Bpm = up(Ap), dn(Ap), up(Bp), dn(Bp)
        pp, qp, ppp, qpp, ppm, qpm = Ap[0], Bp[0], App[0], Bpp[0], Apm[0], Bpm[0]
        M = lambda X, Y: pos(d(2, X, Y))
        N = lambda X, Y: pos(-d(2, X, Y))
        K4 = d(3, Ap, B) + d(3, A, Bp)
        fails += K4 != (pp * M(App, B) + (1 - pp) * M(Apm, B) - p * N(Ap, Bp) - (1 - p) * N(Ap, Bm)
                        + p * M(Ap, Bp) + (1 - p) * M(Am, Bp) - qp * N(A, Bpp) - (1 - qp) * N(A, Bpm))
        fails += N(Ap, Bp) != 0 or N(Ap, Bm) != 0
        fails += d(2, App, B) != ppp * (up(App)[0] - p) + (1 - ppp) * pos(dn(App)[0] - p) or d(2, App, B) <= 0
        fails += d(2, A, Bpp) != p * pos(pp - qpp) - qpp * (up(Bpp)[0] - p) - (1 - qpp) * pos(dn(Bpp)[0] - p)
        G = d(2, App, B) + d(2, A, Bpp)
        G_claim = ppp - qpp if p < F(2, 3) else ppp * (up(App)[0] - p) - qpp * (up(Bpp)[0] - p)
        fails += G != G_claim + p * pos(pp - qpp) or G < 0
        Ta = pp * M(App, B) - qp * N(A, Bpp)
        Tb = (1 - pp) * M(Apm, B) - (1 - qp) * N(A, Bpm)
        Tc = p * d(2, Ap, Bp)
        fails += Ta < 0 or Tc < 0
        if p >= F(1, 2):
            fails += N(A, Bpm) != 0
        else:
            H = d(2, Apm, B) + d(2, A, Bpm)
            H_claim = ppm - qpm if p < F(1, 3) else ppm * (up(Apm)[0] - p) - qpm * (up(Bpm)[0] - p)
            fails += H != H_claim + p * (pp - qpm) - p * pos(qp - ppm) or H < 0
            fails += Tb < -(pp - qp) * N(A, Bpm)
            fails += N(A, Bpp) > qpp - p or Ta < pp * (ppp - p) - qp * (qpp - p)
            U = qpm * pos(up(Bpm)[0] - p) + (1 - qpm) * pos(dn(Bpm)[0] - p)  # E[(q' - p)+]
            fails += U != ((1 - 2 * p) / (b + 2) if p < F(1, 3) else (p * b + 1) * (2 - 3 * p) / ((b + 2) * (b + 3)))
            fails += N(A, Bpm) > U
            bracket = 2 * (p * a * b + a + b + 3 - 2 * p) / ((a + 2) * (b + 2)) - U
            fails += pp * (ppp - p) - qp * (qpp - p) - (pp - qp) * U != (1 - p) * (b - a) / ((a + 1) * (b + 1)) * bracket
            fails += pp - qp != (1 - p) * (b - a) / ((a + 1) * (b + 1))
            fails += bracket <= 0
            if p < F(1, 3):
                fails += bracket != (2 * p * a * b + 2 * p * a + a + 2 * b + 4) / ((a + 2) * (b + 2))
        fails += d(4, A, B) < 0
    return count, fails


def offset_family_check(count, seed):
    """Exact rational check of Lemma F (PROOF.md, Step 7) at h = 2 and 3, and of the extra horizon-2
    inequality behind n = 6. Equal means p, s1 = a <= b = s2, random good offsets c and d.
    Returns the number of cases and of failed checks."""
    from fractions import Fraction as F
    from test_berry import exact_q

    pos = lambda v: max(v, 0)
    rng = np.random.default_rng(seed)
    fails = 0
    for i in range(count):
        p = F(int(rng.integers(1, 100)), 100)
        a = F(int(rng.integers(1, 241)), 40)
        b = a + F(int(rng.integers(0, 241)), 40)
        h = 2 + i % 2
        good = lambda o: o[0] >= p * (o[0] + o[1])
        pick = lambda: next(o for o in iter(lambda: (int(rng.integers(0, 4)), int(rng.integers(0, 4))), None) if good(o))
        c, d = pick(), pick()
        A = lambda o: (p * a + o[0], (1 - p) * a + o[1])
        B = lambda o: (p * b + o[0], (1 - p) * b + o[1])
        win = lambda o: (o[0] + 1, o[1])
        loss = lambda o: (o[0], o[1] + 1)

        def D(n, u, v):  # D_n(A + u, B + v)
            q1, q2 = exact_q(n, *A(u), *B(v))
            return q1 - q2

        M = lambda u, v: pos(D(h - 1, u, v))
        N = lambda u, v: pos(-D(h - 1, u, v))
        mean = lambda base, o: (p * base + o[0]) / (base + o[0] + o[1])
        Fh = lambda n, u, v: D(n, u, v) + D(n, v, u)
        total = 0
        for u, v in ((c, d), (d, c)):
            x, y = mean(a, u), mean(b, u)
            fails += x - y != (b - a) * (u[0] - p * (u[0] + u[1])) / ((a + u[0] + u[1]) * (b + u[0] + u[1]))
            branch = x * M(win(u), v) + (1 - x) * M(loss(u), v) - y * N(v, win(u)) - (1 - y) * N(v, loss(u))
            t1 = M(win(u), v) - N(v, win(u))
            t2 = M(win(u), v) - N(v, loss(u))
            t3 = M(loss(u), v) - N(v, loss(u))
            fails += branch != y * t1 + (x - y) * t2 + (1 - x) * t3
            fails += Fh(h - 1, win(u), v) < 0 or Fh(h - 1, u, v) < 0
            fails += D(h - 1, win(u), v) < D(h - 1, u, v) or D(h - 1, v, loss(u)) < D(h - 1, v, u)
            fails += Fh(h - 1, loss(u), v) < 0 if good(loss(u)) else D(h - 1, v, loss(u)) < 0
            fails += t1 < 0 or t2 < 0 or t3 < 0
            total += branch
        fails += total != Fh(h, c, d) or total < 0
        if p <= F(1, 3):  # n = 6: D_2(A + (1, 2), B-) >= 0 through second moments
            x, xp = (p * a + 1) / (a + 3), (p * a + 2) / (a + 4)
            y, yp = p * b / (b + 1), (p * b + 1) / (b + 2)
            fails += D(2, (1, 2), (0, 1)) < 0 or x * xp < p * (p * a + 1) / (a + 2) or p * (p * a + 1) / (a + 2) <= y * yp
            fails += (p * a + 2) * (a + 2) - p * (a + 3) * (a + 4) != (2 - 5 * p) * a + 4 - 12 * p
    return count, fails


def horizon_seven_check(count, seed):
    """Exact rational check of the n = 7 proof (PROOF.md, Step 7). Equal means p, s1 = a <= b = s2.
    Each case checks that every bad-branch condition n = 7 needs is covered by h = 1, the conjecture,
    dominance or one of the four open shapes, every step of the three new shape proofs, and K_7 >= 0
    and D_7 >= 0. Returns the number of cases and of failed checks."""
    from fractions import Fraction as F
    from test_berry import exact_q

    pos = lambda v: max(v, 0)
    rng = np.random.default_rng(seed)
    offs = [(k, j) for k in range(6) for j in range(6) if k + j <= 5]
    shapes = ((2, (1, 2)), (2, (2, 2)), (2, (1, 3)), (3, (1, 2)))  # (h, d) with c = 0
    fails = 0
    cases = []
    for i in range(count):
        if i % 5 == 0:
            p = [F(1, 4), F(1, 3), F(1, 2)][i % 3]
        else:
            p = F(int(rng.integers(501, 1000)), 1000) if i % 5 == 1 else F(int(rng.integers(1, 501)), 1000)
        a = F(int(rng.integers(1, 401)), 40)
        cases.append((p, a, a + F(int(rng.integers(0, 161)), 40)))
    # y+ <= x for d = (1, 3) needs p < 1/(3a + 16) and b - a near 8/3, which no random case reaches
    cases += [(F(1, 50), F(1, 4), F(23, 8)), (F(1, 50), F(2), F(37, 8)), (F(1, 100), F(10), F(101, 8))]
    for p, a, b in cases:
        A = lambda o: (p * a + o[0], (1 - p) * a + o[1])
        B = lambda o: (p * b + o[0], (1 - p) * b + o[1])
        good = lambda o: o[0] >= p * (o[0] + o[1])

        def D(n, u, v):  # D_n(A + u, B + v)
            q1, q2 = exact_q(n, *A(u), *B(v))
            return q1 - q2

        M = lambda u, v: pos(D(2, u, v))
        N = lambda u, v: pos(-D(2, u, v))
        for h in range(1, 6):  # conditions D_h(A + d, B + c-) >= 0, |c| + |d| <= 6 - h
            for c in offs:
                for d in offs:
                    e = (c[0], c[1] + 1)
                    if sum(c) + sum(d) > 6 - h or not (good(c) and good(d)) or good(e):
                        continue
                    if h == 1 or a + sum(d) <= b + sum(e):
                        continue
                    if p * (b - a) <= d[0] - c[0] and (1 - p) * (b - a) >= d[1] - c[1] - 1:
                        continue
                    fails += c != (0, 0) or (h, d) not in shapes or D(h, d, e) < 0
        Y = (0, 1)
        y, yp = p * b / (b + 1), (p * b + 1) / (b + 2)
        if good((2, 2)):  # horizon 2, d = (2, 2): machine 2's win never passes x
            x, xp = (p * a + 2) / (a + 4), (p * a + 3) / (a + 5)
            fails += yp > (p * a + 1) / (a + 2) or (p * a + 1) / (a + 2) > x or D(2, (2, 2), Y) < x * (xp - y)
            fails += (p * a + 2) * (a + 2) - (p * a + 1) * (a + 4) != a * (1 - 2 * p) or x * (xp - y) <= 0
        if good((1, 3)) and b - a < F(8, 3):  # horizon 2, d = (1, 3): second moments
            x, xp = (p * a + 1) / (a + 4), (p * a + 2) / (a + 5)
            lower = x * (xp - y) - y * pos(yp - x)
            fails += D(2, (1, 3), Y) < lower or lower != (x * (xp - y) if yp <= x else x * xp - y * yp)
            ybound = p * (3 * a + 8) / (3 * a + 11)
            fails += y >= ybound or yp > (p * a + 1) / (a + 2) or x * xp < ybound * (p * a + 1) / (a + 2)
            phi = lambda t: (t * a + 2) * (3 * a + 11) * (a + 2) - t * (3 * a + 8) * (a + 4) * (a + 5)
            fails += phi(p) != 2 * (3 * a + 11) * (a + 2) - p * (18 * a ** 2 + 110 * a + 160)
            fails += phi(F(1, 4)) != (6 * a ** 2 + 26 * a + 16) / 4
            gap = x * xp - ybound * (p * a + 1) / (a + 2)  # Phi >= 0 is the same inequality
            fails += gap != (p * a + 1) * phi(p) / ((a + 2) * (a + 4) * (a + 5) * (3 * a + 11))
        if good((1, 2)):  # horizon 3, d = (1, 2): one expansion
            X = (1, 2)
            x, x2 = (p * a + 1) / (a + 3), (p * a + 2) / (a + 4)
            d3 = D(3, X, Y)
            fails += d3 != x * M((2, 2), Y) + (1 - x) * M((1, 3), Y) - y * N(X, (1, 1)) - (1 - y) * N(X, (0, 2))
            fails += (p * b + 1) / (b + 3) > x or N(X, (0, 2)) != 0
            fails += yp > x2 or (p * a + 2) / (a + 5) < p or D(2, (2, 2), Y) != x2 - y
            u = (1 - 2 * p) / (b + 2)
            U = yp * pos((p * b + 2) / (b + 3) - p) + (1 - yp) * pos((p * b + 1) / (b + 3) - p)  # E[(y' - p)+]
            fails += U != u or yp - p != u or N(X, (1, 1)) > u
            fails += b / ((b + 1) * (b + 2)) > 1 / (a + 3) or x2 - p != 2 * (1 - 2 * p) / (a + 4)
            crude = (1 - 2 * p) * (2 * x / (a + 4) - p / (a + 3))
            fails += d3 < x * (x2 - y) - y * u or x * (x2 - y) - y * u < crude
            fails += crude != (1 - 2 * p) * (p * a + 2 - 4 * p) / ((a + 3) * (a + 4)) or crude <= 0
        fails += D(6, (1, 0), (0, 0)) + D(6, (0, 0), (1, 0)) < 0 or D(7, (0, 0), (0, 0)) < 0
    return len(cases), fails


def lemma_three_check(count, seed):
    """Exact rational check of Lemma 3 (PROOF.md, Step 10): D_3(Z, B-) > 0 when Z has mean z >= p and at most
    b + 2 data. At z = p < 1/2 it also checks D_3 >= S, the bound in the proof, and at b + 2 data that the last
    bracket is positive and the two polynomials. With two extra data the lemma fails at p = 3/200, b = 19/4, and
    the check asks for that too. Returns the number of failed checks."""
    from fractions import Fraction as F
    from test_berry import exact_q

    pos = lambda v: max(v, 0)
    rng = np.random.default_rng(seed)
    q1, q2 = exact_q(3, F(3, 200) * F(31, 4), F(197, 200) * F(31, 4), F(3, 200) * F(19, 4), F(197, 200) * F(19, 4) + 1)
    fails = q1 >= q2
    for i in range(count):
        p, b = F(int(rng.integers(1, 1000)), 1000), F(int(rng.integers(1, 4001)), 200)
        s = b + 2 if i % 2 == 0 else (b + 2) * F(int(rng.integers(1, 1001)), 1000)
        z = p if i % 5 else p + (1 - p) * F(int(rng.integers(1, 51)), 100)
        q1, q2 = exact_q(3, z * s, (1 - z) * s, p * b, (1 - p) * b + 1)
        fails += q1 <= q2
        if z > p or p >= F(1, 2):
            continue
        w, wp, zp = p * b / (b + 1), (p * b + 1) / (b + 2), (p * s + 1) / (s + 1)
        bracket = (wp * (2 - 3 * p) + (1 - wp) * pos(1 - 3 * p)) / (b + 3) - p * pos(zp - wp)
        bound = p * (zp - w - w * pos(wp - zp)) - w * pos(bracket)
        fails += not q1 - q2 >= bound > 0
        if s == b + 2:
            poly = (p * p * b * b + 4 * p * p * b + 2 * p * b * b + 7 * p * b + 4 * p + 2 if p < F(1, 3)
                    else (1 - 2 * p + 4 * p * p) * b * b + (1 + 2 * p) ** 2 * b + 2 + 4 * p)
            fails += bracket <= 0 or bound * (b + 1) * (b + 2) * (b + 3) / p != poly
    return fails


def exchange_check(count, seed):
    """Lemma E of PROOF.md (Step 11) in exact rational arithmetic, over all results of n <= 4 pulls of each
    machine. pi is the best strategy that starts with machine 2, or in odd cases the best strategy. rho pulls
    machine 1 until a random stopping rule fires, then follows pi and reuses the results it holds. The check
    compares rho's pull count with max(N, T), its extra reward with E[(T - N)^+ (theta1 - theta2)], and that
    value with D_n (or with 0, for the best strategy). Returns the number of failed checks."""
    from fractions import Fraction as F
    from itertools import product
    from test_berry import exact_q

    rng = np.random.default_rng(seed)
    fails = 0
    for case in range(count):
        n = int(rng.integers(2, 5))
        a1, b1, a2, b2 = (F(int(k), 20) for k in rng.integers(1, 61, 4))

        def first(i, j, x, y):
            """Whether pi pulls machine 1 after i pulls of machine 1 and j of machine 2."""
            if case % 2 == 0 and i + j == 0:
                return False
            w1, w2 = sum(x[:i]), sum(y[:j])
            q1, q2 = exact_q(n - i - j, a1 + w1, b1 + i - w1, a2 + w2, b2 + j - w2)
            return q1 >= q2

        def weigh(a, b, results):
            """Probability of the results, and the mean win rate given them."""
            chance = F(1)
            for win in results:
                chance *= (a if win else b) / (a + b)
                a, b = a + win, b + 1 - win
            return chance, a / (a + b)

        stops, gain, value = {}, 0, 0
        for x in product((0, 1), repeat=n):
            t = next((k for k in range(1, n) if stops.setdefault(x[:k], rng.random() < 0.35)), n)
            chance1, mean1 = weigh(a1, b1, x)
            for y in product((0, 1), repeat=n):
                chance2, mean2 = weigh(a2, b2, y)
                i = j = 0
                while i + j < n:
                    i, j = (i + 1, j) if first(i, j, x, y) else (i, j + 1)
                u = v = 0  # pulls pi has asked for: rho has made max(u, t) and v
                while max(u, t) + v < n:
                    u, v = (u + 1, v) if first(u, v, x, y) else (u, v + 1)
                fails += max(u, t) != max(i, t)
                gain += chance1 * chance2 * (sum(x[:max(u, t)]) + sum(y[:v]) - sum(x[:i]) - sum(y[:j]))
                value += chance1 * chance2 * max(t - i, 0) * (mean1 - mean2)
        q1, q2 = exact_q(n, a1, b1, a2, b2)
        fails += gain != value
        fails += value > (q1 - q2 if case % 2 == 0 else 0)
    return fails


def formula_check(count, seed):
    """The formula D_n = L0 + G - V of PROOF.md (Step 13) in exact rational arithmetic. Random priors in four
    groups: equal means with s1 < s2 at n <= 7, at n = 8 and at n = 9 (narrow ranges where V is often positive),
    and unequal means at n <= 7, where only the formula is checked. Returns the number of failed checks (the
    formula, L0 >= 0, claim P, and the rule of Step 15 for pairs with v > 0), the number of equal-mean priors with V > 0 and the number of priors where the
    first sum of G0 is positive."""
    from fractions import Fraction as F
    from itertools import product
    from test_berry import exact_q

    rng = np.random.default_rng(seed)
    fails = positive = first = 0
    ranges = [((2, 8), (5, 96), (30, 601), (10, 201)), ((8, 9), (25, 28), (38, 61), (1, 11)),
              ((9, 10), (14, 19), (25, 95), (100, 150)), ((2, 8), (5, 96), (30, 601), (10, 201))]
    for case in range(count):
        n, p, s, gap = (int(rng.integers(*r)) for r in ranges[case % 4])
        equal = case % 4 < 3
        p, q = F(p, 100), F(p if equal else int(rng.integers(5, 96)), 100)
        priors = [(m * c, (1 - m) * c) for m, c in ((p, F(s, 100)), (q, F(s + gap, 100)))]

        def lead(x, y):
            """D after results x of machine 1 and y of machine 2."""
            (a1, b1), (a2, b2) = priors
            q1, q2 = exact_q(n - len(x) - len(y), a1 + sum(x), b1 + len(x) - sum(x), a2 + sum(y), b2 + len(y) - sum(y))
            return q1 - q2

        def weigh(machine, results):
            """Probability of the results, and the mean win rate given them."""
            (a, b), chance = priors[machine], F(1)
            for win in results:
                chance *= (a if win else b) / (a + b)
                a, b = a + win, b + 1 - win
            return chance, a / (a + b)

        live, stopped = [()], []
        for x in live:
            for y in (x + (0,), x + (1,)):
                (stopped if len(y) == n or lead((), y) >= 0 else live).append(y)
        law = {(m, x): weigh(m, x) for m in (0, 1) for x in live + stopped}
        main = gain = loss = F(0)
        for x, y in product(stopped, stopped):
            (c1, m1), (c2, m2) = law[0, x], law[1, y]
            main += c1 * c2 * (m1 - m2) * max(len(x) + len(y) - n, 0)
        for x in live[1:]:
            gain += law[0, x][0] * max(-lead(x, ()), 0)
        first += gain > 0
        for x, y in product(stopped, live):
            if len(x) + len(y) < n:
                swapped = law[0, x][0] * law[1, y][0] * max(lead(x, y), 0)
                term = law[0, y][0] * law[1, x][0] * max(-lead(y, x), 0) if y else 0
                gain, loss, fails = gain + swapped, loss + term, fails + (equal and swapped < term)
                if equal and term > 0:
                    l, k = len(y) - sum(y), len(x) - sum(x)
                    fails += min(l, k) < 1 or l == k or (1 - p) * len(y) <= l or n < l // (1 - p) + k // (1 - p) + 3
        fails += lead((), ()) != main + gain - loss
        fails += equal and main < 0
        positive += equal and loss > 0
    return fails, positive, first


def mirror_check(count, seed):
    """Lemma W and the mirror strategy of PROOF.md (Step 14) in exact rational arithmetic, over all results of
    n <= 4 pulls of each machine at random equal-mean priors with s1 < s2. pi is the best strategy that starts with
    machine 2 and switches only to a strictly better machine. bar is its mirror image, and G is the final gap in
    machine 1 pulls if their paths never meet, else 0. rho makes G more machine 1 pulls than pi. Returns the number
    of failed checks (Lemma W at each state, G >= 0, G symmetric, pi earns Q2, rho earns at most Q1) and the
    largest (reward of rho - reward of pi) / D_n. Step 20 is checked too: the bound (S), G after two first losses and
    after a loss and a win, and the formula for M."""
    from fractions import Fraction as F
    from itertools import product
    from test_berry import exact_q

    rng = np.random.default_rng(seed)
    fails, best = 0, F(0)
    for _ in range(count):
        n, p = int(rng.integers(2, 5)), F(int(rng.integers(5, 96)), 100)
        s, gap = F(int(rng.integers(30, 601)), 100), F(int(rng.integers(1, 201)), 100)
        a1, b1, a2, b2 = p * s, (1 - p) * s, p * (s + gap), (1 - p) * (s + gap)

        def values(x, y):
            """Q1 and Q2 after results x of the machine with prior A and y of the machine with prior B."""
            return exact_q(n - len(x) - len(y), a1 + sum(x), b1 + len(x) - sum(x), a2 + sum(y), b2 + len(y) - sum(y))

        def lead(x, y):
            q1, q2 = values(x, y)
            return q1 - q2

        def path(x, y):
            """Pull counts (i, j) of pi on stacks x and y."""
            points, i, j, last = [(0, 1)], 0, 1, 2
            while i + j < n:
                d = lead(x[:i], y[:j])
                last = 1 if d > 0 else 2 if d < 0 else last
                i, j = (i + 1, j) if last == 1 else (i, j + 1)
                points.append((i, j))
            return points

        def pulls(x, y):
            """Machine 1 pulls of pi and of rho on stacks x and y."""
            ours, mirror = path(x, y), [(i, j) for j, i in path(y, x)]
            return ours[-1][0], (ours if set(ours) & set(mirror) else mirror)[-1][0]

        def weigh(a, b, results):
            """Probability of the results, and the mean win rate given them."""
            chance = F(1)
            for win in results:
                chance *= (a if win else b) / (a + b)
                a, b = a + win, b + 1 - win
            return chance, a / (a + b)

        for i, j in ((i, j) for i in range(n - 1) for j in range(n - 1 - i)):
            for x, y in product(product((0, 1), repeat=i), product((0, 1), repeat=j)):
                d = lead(x, y)
                fails += (d >= 0 and lead(x + (1,), y) < 0) + (d <= 0 and lead(x, y + (1,)) > 0)
        ours = mirrored = half = main = 0
        held = np.zeros((2, 2), dtype=object)
        for x, y in product(product((0, 1), repeat=n), repeat=2):
            (c1, m1), (c2, m2), (i, k), (i2, k2) = weigh(a1, b1, x), weigh(a2, b2, y), pulls(x, y), pulls(y, x)
            fails += (k < i) + (k - i != k2 - i2)
            ours += c1 * c2 * (i * m1 + (n - i) * m2)
            mirrored += c1 * c2 * (k * m1 + (n - k) * m2)
            (d2, r2), (d1, r1) = weigh(a2, b2, x), weigh(a1, b1, y)
            tilt = d2 * d1 * (r1 - r2) - c1 * c2 * (m2 - m1)
            half += tilt * (k - i) / 2
            if not x[0]:
                fails += k - i != (i == 0)
                main += tilt * (i == 0)
            if i == 0:
                held += np.array([[c1 * d1, c1 * d1 * r1], [c1 * c2, c1 * c2 * m2]], dtype=object)
        q1, q2 = values((), ())
        fails += (ours != q2) + (mirrored > q1) + (half != mirrored - ours)
        (f1, e1), (f2, e2) = held
        v1, v2 = (p * (1 - p) * t / (1 + t) for t in (s, s + gap))
        fails += main != (1 - p) * (e1 - e2) - v2 * (f1 - f2) - (v2 - v1) * f2
        best = max(best, (mirrored - ours) / (q1 - q2))
    return fails, float(best)


def first_order_check(count, seed):
    """First-order formula at the end of PROOF.md Step 17, in exact rational arithmetic, at random means and
    n = 2 to 7: with concentrations s = 10^-6 and k s, D_n / ((k - 1) s) is within 10^-3 of the formula, and the
    formula is at least p (1 - p) (p H_{n-1} + 1 - p). Returns the number of failed checks."""
    from fractions import Fraction as F
    from functools import lru_cache
    from test_berry import exact_q

    rng, fails, s = np.random.default_rng(seed), 0, F(1, 10 ** 6)
    for _ in range(count):
        n, k, p = int(rng.integers(2, 8)), int(rng.integers(2, 6)), F(int(rng.integers(5, 96)), 100)

        @lru_cache(None)
        def value(w, l, m):
            """Best value with m pulls left of a Beta(w, l) machine beside one that always wins (chance p) or loses."""
            if not m:
                return F(0)
            x = F(w, w + l)
            return max(x * (1 + value(w + 1, l, m - 1)) + (1 - x) * value(w, l + 1, m - 1), p * m + (1 - p) * (m - 1) * x)

        formula = p * (1 - p) * (sum((n - j - value(j, 1, n - j - 1)) / j for j in range(1, n)) - (1 - p) * (n - 2))
        q1, q2 = exact_q(n, p * s, (1 - p) * s, p * k * s, (1 - p) * k * s)
        fails += abs((q1 - q2) / ((k - 1) * s) - formula) > F(1, 1000)
        fails += formula < p * (1 - p) * (p * sum(F(1, j) for j in range(1, n)) + 1 - p)
    return fails


def swap_bound_check(count, seed):
    """Lemma K of PROOF.md Step 18 in exact rational arithmetic, for random machines with whole Beta parameters up
    to 6 and h = 1 to 5 pulls: D_h(S, F) >= m_S - m_F - m_F (h - 1) E(F+ - S)^+. Returns the number of failures and
    the smallest slack."""
    from fractions import Fraction as F
    from math import comb, factorial
    from test_berry import exact_q

    def excess(a, b, c, d):
        """E(x - y)^+ for x ~ Beta(a, b) and y ~ Beta(c, d): the integral of P(y <= t) P(x > t)."""
        m, n = a + b - 1, c + d - 1
        return sum(F(comb(m, i) * comb(n, j) * factorial(i + j) * factorial(m + n - i - j), factorial(m + n + 1))
                   for i in range(a) for j in range(c, n + 1))

    rng, fails, slack = np.random.default_rng(seed), 0, None
    for _ in range(count):
        h, (a, b, c, d) = int(rng.integers(1, 6)), map(int, rng.integers(1, 7, 4))
        mean_s, mean_f = F(a, a + b), F(c, c + d)
        q1, q2 = exact_q(h, F(a), F(b), F(c), F(d))
        gap = q1 - q2 - (mean_s - mean_f - mean_f * (h - 1) * excess(c + 1, d, a, b))
        fails += gap < 0
        slack = gap if slack is None else min(slack, gap)
    return fails, slack


def known_rate_check(count, seed):
    """Step 21 of PROOF.md in exact rational arithmetic, at random equal-mean priors with n = 2 to 12 and a rate c
    just above p: the variance and kurtosis of machine 1's mean after h = n // 2 pulls, the lower bound of Lemma J
    for its lead over a known rate c, and D_n(A, B) >= that bound - n E(M - c)^+ with M machine 2's mean after n
    pulls. Returns the number of failed checks and of cases with a positive last bound."""
    from fractions import Fraction as F
    from math import comb, prod
    from test_berry import exact_q

    def means(a, b, k):
        """(probability, mean win rate) for each number of wins in k pulls of a Beta(a, b) machine."""
        return [(comb(k, w) * prod([a + i for i in range(w)]) * prod([b + i for i in range(k - w)])
                 / prod([a + b + i for i in range(k)]), (a + w) / (a + b + k)) for w in range(k + 1)]

    def best(a, b, c, pulls):
        """Largest E T(theta - c) over stopping times 1 <= T <= pulls."""
        value = [F(0)] * (pulls + 1)
        for k in range(pulls - 1, -1, -1):
            rate = [(a + w) / (a + b + k) for w in range(k + 1)]
            go = [r - c + r * value[w + 1] + (1 - r) * value[w] for w, r in enumerate(rate)]
            value = [max(v, F(0)) for v in go]
        return go[0]

    rng, fails, positive = np.random.default_rng(seed), 0, 0
    for _ in range(count):
        n, p, s = int(rng.integers(2, 13)), F(int(rng.integers(5, 96)), 100), F(int(rng.integers(5, 1001)), 100)
        s2, h = s * int(rng.integers(2, 400)), n // 2
        a, b, spread, odds = p * s, (1 - p) * s, p * (1 - p), F(n - 1 - h, h)
        c = p + spread * F(int(rng.integers(0, 40)), 100) / (1 + int(s))
        after = means(a, b, h)
        second, fourth = (sum(w * (m - p) ** k for w, m in after) for k in (2, 4))
        base = h * (s + 2) * (s + 3) * (s + h)
        alpha = (s + 1) * (s * s - s + 6 * h * s + 6 * h * h) / base
        beta = 3 * (s + 1) * (s * s * (h - 2) + s * h * h - 6 * s * h - 6 * h * h) / base
        fails += second != spread * h / ((s + 1) * (s + h))
        fails += fourth / second ** 2 != alpha / spread + beta or alpha / spread + beta > F(25, 24) / spread
        lead = (odds * sum(w * max(m - c, 0) for w, m in after) - (c - p)) / (1 + odds)
        if lead <= 0:
            continue
        fails += best(a, b, c, n) - max(best(a, b, c, n - 1), 0) < lead
        q1, q2 = exact_q(n, a, b, p * s2, (1 - p) * s2)
        bound = lead - n * sum(w * max(m - c, 0) for w, m in means(p * s2, (1 - p) * s2, n))
        fails += q1 - q2 < bound
        positive += bound > 0
    return fails, positive


def ray_check(count, seed):
    """Lemma I of PROOF.md Step 23 in exact rational arithmetic, at random equal-mean priors with n = 2 to 9 and T the
    best rule against a random known rate: E phi(M) <= D_n(A, B), and it does not fall as s2 grows. Returns the number
    of failed checks and of cases with a positive bound."""
    from fractions import Fraction as F
    from math import comb, prod
    from test_berry import exact_q

    def phi(a, b, c, rate, n):
        value, rest, low = [F(0)] * (n + 1), [F(0)] * (n + 1), [F(0)] * (n + 1)
        for k in range(n - 1, -1, -1):
            win = [(a + w) / (a + b + k) for w in range(k + 1)]
            ahead = lambda v: [m * v[w + 1] + (1 - m) * v[w] for w, m in enumerate(win)]
            gain = [m - c + g for m, g in zip(win, ahead(value))]
            go = [k == 0 or g >= 0 for g in gain]
            left, later = [m - rate + r for m, r in zip(win, ahead(rest))], ahead(low)
            value = [max(g, F(0)) for g in gain]
            rest = [r if g else F(0) for r, g in zip(left, go)]
            low = [F(0) if not g else r if k == n - 1 else min(r, l) for r, l, g in zip(left, later, go)]
        return low[0]

    rng, fails, positive = np.random.default_rng(seed), 0, 0
    for _ in range(count):
        n, p, s = int(rng.integers(2, 10)), F(int(rng.integers(5, 96)), 100), F(int(rng.integers(5, 1001)), 100)
        c, last = p + (1 - p) * F(int(rng.integers(0, 60)), 100), None
        for ratio in (F(3, 2), 3, 12):
            a, b = p * s * ratio, (1 - p) * s * ratio
            bound = sum(comb(n, w) * prod([a + i for i in range(w)]) * prod([b + i for i in range(n - w)])
                        / prod([a + b + i for i in range(n)]) * phi(p * s, (1 - p) * s, c, (a + w) / (a + b + n), n)
                        for w in range(n + 1))
            q1, q2 = exact_q(n, p * s, (1 - p) * s, a, b)
            fails += bound > q1 - q2 or (last is not None and bound < last)
            positive += bound > 0
            last = bound
    return fails, positive


def common_record_check(pairs, priors, seed):
    """PROOF.md Step 24 in exact rational arithmetic. First Berry's criterion: at random pairs with more data on X and on
    the boundary of its condition, D_h(X, Y) >= 0. Then the theorem: at random priors, with the largest n < 18
    that condition (C) allows and with equality in condition (U), each bad-branch condition falls under Case 1, with the
    same condition for the reduced pair, or under Berry's criterion. Returns the failed checks of both parts, and the
    numbers of conditions in Case 1 and Case 2."""
    from fractions import Fraction as F
    from math import ceil
    from test_berry import exact_q

    def leads(a1, b1, a2, b2, h):
        """The mean of Beta(a1, b1) is at least that of Beta(a2, b2) after 0 results, h - 1 wins and h - 1 losses. The
        condition is linear in the numbers of wins and losses, so it holds after every record of up to h - 1 results."""
        one, two, h = a1 + b1, a2 + b2, h - 1
        return a1 * two >= a2 * one and a1 * (two + h) >= a2 * (one + h) and b1 * (two + h) <= b2 * (one + h)

    def allowed(p, size, data):
        """Condition (C) with N = size and s2 = data."""
        for m in range(1, ceil((size - 1) / 2)):
            part = p * m - ceil(p * m) + 1
            if part <= p and (1 - p) * (size - 2 * m - 1) ** 2 > 4 * part * (data + size - m - 1):
                return False
        return True

    rng, criterion, theorem, first, second = np.random.default_rng(seed), 0, 0, 0, 0
    while pairs:
        h, a2, b2 = int(rng.integers(2, 9)), F(int(rng.integers(1, 200)), 20), F(int(rng.integers(1, 200)), 20)
        two, one = a2 + b2, a2 + b2 + F(int(rng.integers(0, 120)), 20)
        a1 = one - b2 * (one + h - 1) / (two + h - 1)  # with more data on X, the mean after h - 1 wins decides
        if a1 > 0:
            q1, q2 = exact_q(h, a1, one - a1, a2, b2)
            criterion += q1 < q2 or not leads(a1, one - a1, a2, b2, h)
            pairs -= 1
    while priors:
        cubic, gap = priors % 2, F(int(rng.integers(0, 40)), int(rng.integers(3, 12)))
        d = int(rng.integers(2, 1001 if cubic else 14))
        p = F(int(rng.integers(1, d)), d)
        if cubic:
            n = int(rng.integers(5, 18))
            s1 = 4 * (1 - p) * (n - 2) ** 3 / 27 - gap
            if s1 <= 0:
                continue
        else:
            n, s1 = 2, F(int(rng.integers(1, 400)), int(rng.integers(3, 20)))
            while n < 17 and allowed(p, n + 1 - gap, s1 + gap):
                n += 1
            if n < 5:
                continue
        priors -= 1
        good = [(k, size - k) for size in range(n - 1) for k in range(size + 1) if k >= p * size]
        for h in range(2, n - 1):
            for kc, jc in good:
                for kd, jd in good:
                    if kc + jc + kd + jd > n - 1 - h or kc >= p * (kc + jc + 1):
                        continue
                    if jd <= jc + 1 + (1 - p) * gap:
                        one, two = s1 + jd / (1 - p), s1 + gap + (jc + 1) / (1 - p)
                        theorem += one > two or two < s1 + gap or not (cubic or allowed(p, h - (two - one), two))
                        first += 1
                    else:
                        x = p * s1 + kd, (1 - p) * s1 + jd
                        theorem += not leads(*x, p * (s1 + gap) + kc, (1 - p) * (s1 + gap) + jc + 1, h)
                        second += 1
    return criterion, theorem, first, second


def walk_check(count, seed):
    """Lemma G of PROOF.md Step 25 in exact rational arithmetic, for steps with two or three values and up to 7 pulls:
    d_m(u) + d_m(-lam u) >= 0 for u >= 0, positive for lam < 1 and u > 0, d_m(0) > 0 for lam < 1 and m >= 2, and
    d_m odd and increasing for lam = 1. Returns the number of failed checks."""
    from fractions import Fraction as F
    from functools import lru_cache

    rng, fails = np.random.default_rng(seed), 0
    for case in range(count):
        size = 2 + case // 4 % 2
        values, weights = rng.choice(19, size, replace=False), rng.integers(1, 9, size)
        mean = F(int(values @ weights), int(weights.sum()))
        law = [(int(v) - mean, F(int(w), int(weights.sum()))) for v, w in zip(values, weights)]
        lam = F(int(rng.integers(0, 20)), 20) if case % 4 else F(1)

        @lru_cache(None)
        def d(m, z):
            if m == 1:
                return z
            return sum(w * (max(d(m - 1, z + v), 0) - max(-d(m - 1, z - lam * v), 0)) for v, w in law)

        for m in range(1, 8):
            u, more = F(int(rng.integers(1, 60)), 7), F(int(rng.integers(1, 20)), 7)
            total = d(m, u) + d(m, -lam * u)
            fails += (total <= 0 or (m > 1 and d(m, F(0)) <= 0)) if lam < 1 else (total != 0 or d(m, u + more) <= d(m, u))
    return fails


def lag_sum_check(count, seed):
    """The exact sum (2) of PROOF.md Step 27 and the formula for beta, in exact rational arithmetic over all pairs of
    stacks, at random equal-mean priors with s1 < s2 and n <= 6. Returns the failed checks: the sum over the steps
    before the meeting against E[(X + Y) G], E[beta G] / 2 against E[(theta1 - theta2) G], and that against D_n."""
    from fractions import Fraction as F
    from functools import lru_cache
    from itertools import product

    rng, fails = np.random.default_rng(seed), 0
    for _ in range(count):
        n, p = int(rng.integers(2, 7)), F(int(rng.integers(5, 96)), 100)
        s1 = F(int(rng.integers(5, 2000)), 100)
        s2 = s1 + F(int(rng.integers(1, 400)), 100)

        @lru_cache(None)
        def lead(i, w, j, v):
            """D after w wins in i pulls of machine 1 and v wins in j pulls of machine 2."""
            x, y = (p * s1 + w) / (s1 + i), (p * s2 + v) / (s2 + j)
            if i + j == n - 1:
                return x - y
            return (x * max(lead(i + 1, w + 1, j, v), 0) + (1 - x) * max(lead(i + 1, w, j, v), 0)
                    + y * min(lead(i, w, j + 1, v + 1), 0) + (1 - y) * min(lead(i, w, j + 1, v), 0))

        def path(x, y):
            points, last = [(0, 0), (0, 1)], 2
            while sum(points[-1]) < n:
                i, j = points[-1]
                d = lead(i, sum(x[:i]), j, sum(y[:j]))
                last = 1 if d > 0 else 2 if d < 0 else last
                points.append((i + 1, j) if last == 1 else (i, j + 1))
            return points

        def record(s, x):
            """Probability of the results x under mean p and concentration s, and the mean after them."""
            chance, w = F(1), 0
            for i, win in enumerate(x):
                m = (p * s + w) / (s + i)
                chance, w = chance * (m if win else 1 - m), w + win
            return chance, (p * s + w) / (s + len(x))

        stacks = list(product((0, 1), repeat=n - 1))
        paths = {(x, y): path(x, y) for x in stacks for y in stacks}
        value = {x: [s2 * (record(s2, x[:i])[1] - p) for i in range(n)] for x in stacks}
        a, b = ({x: record(s, x) for x in stacks} for s in (s1, s2))
        total = steps = half = direct = 0
        for x, y in paths:
            ours, mirror = paths[x, y], [(i, j) for j, i in paths[y, x]]
            chance, t = b[x][0] * b[y][0], 1
            while t < n and ours[t] != mirror[t]:
                change = (mirror[t + 1][0] - mirror[t][0]) - (ours[t + 1][0] - ours[t][0])
                steps += chance * change * (value[x][mirror[t][0]] + value[y][ours[t][1]])
                t += 1
            lag = mirror[n][0] - ours[n][0] if ours[t] != mirror[t] else 0
            X, Y, rx, ry = value[x][-1], value[y][-1], a[x][0] / b[x][0], a[y][0] / b[y][0]
            beta = X + Y + (rx - 1) * X + (ry - 1) * Y + (s1 + n - 1) / (s2 - s1) * (rx - ry) * (X - Y)
            total += chance * (X + Y) * lag
            half += chance * beta * lag * (s2 - s1) / ((s1 + n - 1) * s2) / 2
            direct += a[x][0] * b[y][0] * (a[x][1] - b[y][1]) * lag
        fails += (steps != total) + (half != direct) + (direct > lead(0, 0, 0, 0))
    return fails


def route_limit():
    """D_3(A + (1, 7), B-) at p = 0.1249, a = 3.256, b = 4.188, exactly. n = 12 needs it to be >= 0."""
    from fractions import Fraction as F
    from test_berry import exact_q

    p, a, b = F(1249, 10000), F(3256, 1000), F(4188, 1000)
    q1, q2 = exact_q(3, p * a + 1, (1 - p) * a + 7, p * b, (1 - p) * b + 1)
    return q1 - q2


def horizon_counterexample():
    """D_15 to D_18, exactly. Machine 1 is Beta(155583/400000, 434417/400000): mean 0.2637, s = 1.475.
    Machine 2 is Beta(q s, (1 - q) s) with q = 120915/440228 and s = 63/40, so it has 1/10 more data.
    Machine 2 goes first with 15 or 17 pulls left and machine 1 with 16 or 18, so the mean at which
    the machine with more data ties can fall as the horizon grows."""
    from fractions import Fraction as F
    from functools import lru_cache

    q, s = F(120915, 440228), F(63, 40)
    a1, b1, a2, b2 = F(155583, 400000), F(434417, 400000), q * s, (1 - q) * s

    @lru_cache(maxsize=None)
    def values(n, k1, j1, k2, j2):
        """(Q1, Q2) with n pulls left, after k1 wins and j1 losses on machine 1 and k2, j2 on machine 2."""
        x, y = (a1 + k1) / (a1 + b1 + k1 + j1), (a2 + k2) / (a2 + b2 + k2 + j2)
        v = lambda *state: max(values(n - 1, *state)) if n > 1 else 0
        return (x * (1 + v(k1 + 1, j1, k2, j2)) + (1 - x) * v(k1, j1 + 1, k2, j2),
                y * (1 + v(k1, j1, k2 + 1, j2)) + (1 - y) * v(k1, j1, k2, j2 + 1))

    return [q1 - q2 for q1, q2 in (values(n, 0, 0, 0, 0) for n in range(15, 19))]

def h2star_counterexample():
    """T2 and D_4 at s = 12.09, 12.10, ..., 12.13, exactly. Machine 1 is Beta(6307/20000, 20193/20000), mean 119/500,
    the belief after one loss from Beta(6307/20000, 193/20000), whose mean 0.970 is above q = 3/8. Machine 2 is
    Beta(q s, (1 - q) s). H2* says T2 never rises where D_4 > 0. Returns the list of (T2, D_4)."""
    from fractions import Fraction as F
    from test_berry import exact_q

    q, a1, b1 = F(3, 8), F(6307, 20000), F(20193, 20000)
    d = lambda h, a2, b2: (lambda v: v[0] - v[1])(exact_q(h, a1, b1, a2, b2))
    rows = []
    for k in range(1209, 1214):
        s = F(k, 100)
        t2 = q * max(-d(3, q * s + 1, (1 - q) * s), 0) + (1 - q) * max(-d(3, q * s, (1 - q) * s + 1), 0)
        rows.append((t2, d(4, q * s, (1 - q) * s)))
    return rows


def offset_family_test(count, seed):
    """Float test of the offset family at equal means, h < 13, offsets with at most 6 outcomes.
    Returns (good pairs, F < 0 among them, gap cases where D(A+d, B+c-) < 0 with c, d good and c- bad,
    F(c-, d) < 0 among the gap cases)."""
    rng = np.random.default_rng(seed)
    offs = [(k, j) for k in range(7) for j in range(7) if k + j <= 6]
    pairs = negative = gaps = gap_negative = 0
    for _ in range(count):
        p, a = rng.uniform(0.01, 0.99), rng.exponential(2)
        b = a + rng.exponential(2)
        h = int(rng.integers(2, 13))
        c, d = offs[rng.integers(len(offs))], offs[rng.integers(len(offs))]
        good = lambda o: o[0] >= p * (o[0] + o[1]) - 1e-12
        if not (good(c) and good(d)):
            continue
        A = lambda o: (p * a + o[0], (1 - p) * a + o[1])
        B = lambda o: (p * b + o[0], (1 - p) * b + o[1])
        pairs += 1
        negative += advantage(h, *A(c), *B(d)) + advantage(h, *A(d), *B(c)) < -STEP_TOL
        e = (c[0], c[1] + 1)
        if not good(e):
            v = advantage(h, *A(d), *B(e))
            if v < -STEP_TOL:
                gaps += 1
                gap_negative += advantage(h, *A(e), *B(d)) + v < -STEP_TOL
    return pairs, negative, gaps, gap_negative


def dominance_test(count, seed):
    """Smallest D_n / (p1 - q) with equal concentrations and p1 > q (strict dominance asks > 0)."""
    rng = np.random.default_rng(seed)
    smallest = np.inf
    for _ in range(count):
        a1, b1 = rng.uniform(0.1, 10, 2)
        s, p1 = a1 + b1, a1 / (a1 + b1)
        q = p1 * rng.uniform(0, 0.9999)
        n = int(rng.integers(1, 30))
        smallest = min(smallest, advantage(n, a1, b1, q * s, (1 - q) * s) / (p1 - q))
    return smallest


if __name__ == "__main__":
    grid = dict(priors=[(0.5, 0.5), (1, 1), (1, 3), (3, 1), (2, 5), (5, 2), (1, 9), (9, 1)],
                means=np.round(np.arange(0.05, 0.96, 0.05), 10),
                horizons=(2, 3, 5, 10, 25),
                concentrations=np.round(np.arange(0.5, 12.0001, 0.25), 10))
    sides = lemma_test(**grid)
    for side, (count, fails, worst) in sides.items():
        label = "Lemma M, grid, p1 >= q" if side else "Lemma M, grid, p1 < q"
        print(f"{label:32s} sequences {count:5d}, decreasing {fails:5d}, worst step {worst:+.3e}")
    fails, positive, covered, h1_fails, largest = boundary_test(3000, seed=4)
    print(f"{'Lemma M, q just below p1':32s} sequences  3000, decreasing {fails:5d}, worst step {largest[0]:+.3e}")
    step, n, a1, b1, q, s = largest
    print(f"{'  largest drop':32s} n={n}, Beta({a1:.4f}, {b1:.4f}), q={q:.4f}, from s={s:.2f} to s={s + 0.05:.2f}")
    print(f"{'  drops while D > 0':32s} {positive:5d}")
    print(f"{'  drops at s >= a1 + b1':32s} {covered:5d}")
    print(f"{'H1, same sequences':32s} sequences  3000, decreasing {h1_fails:5d}")
    nontrivial, h1_fails, h2_fails, win_rises, points, loss_points = h2_test(3000, seed=5)
    print(f"{'H1, means within 25%':32s} sequences {nontrivial:5d}, decreasing {h1_fails:5d}")
    print(f"{'H2*, same sequences':32s} sequences {nontrivial:5d}, T2 rising where D > 0 {h2_fails:5d}")
    print(f"{'  win term alone':32s} sequences {nontrivial:5d}, rising where D > 0 {win_rises:5d}")
    print(f"{'  loss term positive':32s} at {loss_points} of {points} points where D > 0")
    for side, (count, rises) in win_test(6000, seed=7).items():
        label = "win term, q <= p1" if side else "win term, q > p1"
        print(f"{label:32s} sequences {count:5d}, rising {rises:5d}")
    count, active, fails = k_test(20000, seed=8)
    print(f"{'K_n, equal means, n <= 30':32s} cases    {count:6d}, D(A, B+) < 0 in {active:5d}, failures {fails:5d}")
    count, mismatches = small_horizon_check(150, seed=9)
    print(f"{'n <= 3 proof, exact check':32s} cases      {count:4d}, mismatches {mismatches:5d}")
    count, fails = horizon_four_check(300, seed=10)
    print(f"{'n = 4 proof, exact check':32s} cases      {count:4d}, failed checks {fails:3d}")
    count, fails = offset_family_check(400, seed=11)
    print(f"{'Lemma F and n = 6, exact check':32s} cases      {count:4d}, failed checks {fails:3d}")
    count, fails = horizon_seven_check(300, seed=13)
    print(f"{'n = 7 proof, exact check':32s} cases      {count:4d}, failed checks {fails:3d}")
    print(f"{'Lemma 3, exact check':32s} cases      3000, failed checks {lemma_three_check(3000, seed=14):3d}")
    print(f"{'Lemma E, exact check':32s} cases       200, failed checks {exchange_check(200, seed=15):3d}")
    fails, positive, first = formula_check(120, seed=16)
    print(f"{'Step 13 formula, exact check':32s} cases       120, failed checks {fails:3d}, V > 0 in {positive}, first sum of G0 > 0 in {first}")
    fails, share = mirror_check(60, seed=17)
    print(f"{'Step 14 mirror bound, exact':32s} cases        60, failed checks {fails:3d}, largest bound / D_n {share:.3f}")
    print(f"{'Step 17 formula, exact check':32s} cases        40, failed checks {first_order_check(40, seed=18):3d}")
    print(f"{'Lemma K, exact check':32s} cases       400, failed checks {swap_bound_check(400, seed=19)[0]:3d}")
    fails, positive = known_rate_check(200, seed=20)
    print(f"{'Step 21, exact check':32s} cases       200, failed checks {fails:3d}, bound > 0 in {positive}")
    fails, positive = ray_check(60, seed=21)
    print(f"{'Step 23, exact check':32s} cases       180, failed checks {fails:3d}, bound > 0 in {positive}")
    criterion, theorem, first, second = common_record_check(200, 120, seed=23)
    print(f"{'Step 24, exact check':32s} pairs       200, failed checks {criterion:3d}; conditions {first} + {second}, failed {theorem}")
    print(f"{'Lemma G, exact check':32s} cases       200, failed checks {walk_check(200, seed=22):3d}")
    print(f"{'Step 27 sums, exact check':32s} cases        60, failed checks {lag_sum_check(60, seed=24):3d}")
    print(f"{'route limit, n = 12':32s} D_3(A+(1,7), B-) = {float(route_limit()):+.3e}")
    d = ", ".join(f"{float(x):+.3e}" for x in horizon_counterexample())
    print(f"{'tie mean vs horizon, gap 1/10':32s} D_15 to D_18 = {d}")
    rows = h2star_counterexample()
    steps = " ".join(f"{float(b[0] - a[0]):+.2e}" for a, b in zip(rows, rows[1:]))
    flat = "the same at all five" if len({r[1] for r in rows}) == 1 else "NOT the same"
    print(f"{'H2* counterexample, n = 4':32s} T2 steps {steps}; D_4 = {float(rows[0][1]):.3e}, {flat}")
    pairs, negative, gaps, gap_negative = offset_family_test(60000, seed=12)
    print(f"{'F(c, d), good offsets, h < 13':32s} pairs   {pairs:6d}, negative {negative:5d}")
    print(f"{'gap D(A+d, B+c-) < 0':32s} cases   {gaps:6d}, F(c-, d) < 0 in {gap_negative:5d}")
    print(f"{'strict dominance':32s} cases      3000, smallest D_n / (p1 - q) {dominance_test(3000, seed=6):.3f}")
    count, rises = value_test(**grid)
    print(f"{'V_n vs s (Yu 2011)':32s} sequences {count:5d}, rising {rises:5d}")
    rng = np.random.default_rng(1)
    states = [(int(rng.integers(2, 25)), *rng.uniform(0.3, 8, 4)) for _ in range(300)]
    print(f"{'identity D = T1 - T2':32s} states      300, largest error {identity_test(states):.1e}")
