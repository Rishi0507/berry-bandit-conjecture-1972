"""PROOF.md Step 28: the lag g rising in th2, one machine 1 stack at a time. Stacks x, y hold n - 1 results each and both
strategies read them; P1 starts on machine 1, P2 on machine 2, both then pull machine 1 iff D >= 0 (or D > 0).
G(x, y) = N1(P1) - N1(P2). The per-x form says the mean of G(x, y) over the y with b wins never falls as b grows.
For every stack pair and every loss y_k made a win, the script checks Lemma A (N1 of neither path rises), the per-x
form, the sum over flips that both paths read (the remaining case), and, for n <= 8,
the path count of Lemma P. Equal means, s1 <= s2, exhaustive stacks.
It also shows the both-read sum going negative at two priors outside the conjecture's region, and runs the same
checks at identical priors with the decisions just past v = 0 (those of v = 1e-7 c), and, in exact arithmetic, a pathwise
fall of G at identical priors (n = 8). About 50 s."""
from fractions import Fraction
import numpy as np
from numba import njit
from transitive import advantages


@njit(cache=True)
def walk(F, n, X, Y, start):
    """N1 of the path, and J = machine 2 pulls among its first n - 1 pulls (the results it uses)."""
    m = n - 1; i = 0; j = 0; wx = 0; wy = 0; J = 0
    for t in range(n):
        c = start if t == 0 else F[wx, i - wx, wy, j - wy]
        if c == 1:
            if i < m:
                wx += (X >> i) & 1
            i += 1
        else:
            if j < m:
                wy += (Y >> j) & 1
            if t < n - 1:
                J += 1
            j += 1
    return i, J


@njit(cache=True)
def confirming(F, n, X, Y, C, wx, wy):
    """Number of lattice paths of n - 1 steps from (0, 0) that land, at every step, on a node whose decision repeats
    that step (Lemma P). C, wx, wy are work arrays."""
    m = n - 1
    for i in range(m):
        wx[i + 1] = wx[i] + ((X >> i) & 1); wy[i + 1] = wy[i] + ((Y >> i) & 1)
    C[:, :] = 0; C[0, 0] = 1; tot = 0
    for t in range(1, n):
        for a in range(t + 1):
            b = t - a; c = F[wx[a], a - wx[a], wy[b], b - wy[b]]
            if c == 1 and a > 0:
                C[a, b] = C[a - 1, b]
            elif c == 2 and b > 0:
                C[a, b] = C[a, b - 1]
            if t == m:
                tot += C[a, b]
    return tot


@njit(cache=True)
def check(F, n):
    """Counts over one rule: Lemma A breaks, pathwise falls of G, per-x breaks, negative sums over flips both paths read,
    breaks of G >= 0 or J1 <= J2, and stack pairs where G differs from the count of Lemma P (checked for n <= 8)."""
    m = n - 1; N = 1 << m
    A1 = np.zeros((N, N), np.int64); B1 = np.zeros((N, N), np.int64)
    A2 = np.zeros((N, N), np.int64); B2 = np.zeros((N, N), np.int64)
    pc = np.zeros(N, np.int64)
    for Y in range(N):
        pc[Y] = pc[Y >> 1] + (Y & 1)
    for X in range(N):
        for Y in range(N):
            A1[X, Y], B1[X, Y] = walk(F, n, X, Y, 1)
            A2[X, Y], B2[X, Y] = walk(F, n, X, Y, 2)
    lemma = path = perx = both = basic = paths = 0
    C = np.zeros((n, n), np.int64); wx = np.zeros(n, np.int64); wy = np.zeros(n, np.int64)
    for X in range(N):
        tot = np.zeros(m + 1); cnt = np.zeros(m + 1); s11 = np.zeros(m + 1); has11 = np.zeros(m + 1, np.bool_)
        for Y in range(N):
            G = A1[X, Y] - A2[X, Y]
            if G < 0 or B1[X, Y] > B2[X, Y]:
                basic += 1
            if n <= 8 and confirming(F, n, X, Y, C, wx, wy) != G:
                paths += 1
            tot[pc[Y]] += G; cnt[pc[Y]] += 1
            for k in range(m):
                if (Y >> k) & 1 == 0:
                    Z = Y | (1 << k)
                    if A1[X, Z] > A1[X, Y] or A2[X, Z] > A2[X, Y]:
                        lemma += 1
                    d = (A1[X, Z] - A2[X, Z]) - G
                    if d < 0:
                        path += 1
                    if B1[X, Y] >= k + 1:
                        s11[pc[Y]] += d; has11[pc[Y]] = True
        bad = False
        for b in range(m):
            if tot[b + 1] / cnt[b + 1] < tot[b] / cnt[b] - 1e-12:
                bad = True
        perx += bad
        for b in range(m + 1):
            if has11[b] and s11[b] < 0:
                both += 1
    return lemma, path, perx, both, basic, paths


def rule(n, p, s1, s2, strict, q=None):
    q = p if q is None else q
    D = advantages(n, p * s1, (1 - p) * s1, q * s2, (1 - q) * s2)
    return np.where(D > 1e-12 if strict else D >= -1e-12, 1, 2).astype(np.int8)


def run(rng, count, nlo, nhi, targeted):
    tot = np.zeros(6, np.int64); rules = np.zeros(6, np.int64)
    for _ in range(count):
        n = int(rng.integers(nlo, nhi + 1)); p = float(rng.uniform(0.03, 0.97))
        if targeted:
            s1 = 10 ** rng.uniform(-2, 0.5); s2 = s1 * (1 + 10 ** rng.uniform(-3, 0))
        else:
            c = 10 ** rng.uniform(-1, 2); v = c * rng.uniform(0.01, 0.97); s1, s2 = c - v, c + v
        for strict in (False, True):
            r = np.array(check(rule(n, p, s1, s2, strict), n))
            tot += r; rules += r > 0
    return rules


def identical(rng, count):
    """Identical priors Beta(pc, (1-p)c), decisions of v = 1e-7 c; the two tie rules send |D| <= 1e-12 to either machine."""
    rules = np.zeros(6, np.int64)
    for _ in range(count):
        n = int(rng.integers(3, 11)); p = 0.5 if rng.random() < 0.3 else float(rng.uniform(0.03, 0.97))
        c = 10 ** rng.uniform(-0.5, 2.3); v = 1e-7 * c
        for strict in (False, True):
            rules += np.array(check(rule(n, p, c - v, c + v, strict), n)) > 0
    return rules


def exact_fall():
    """n = 8, identical priors p = 2994/10000, c = 6726/10000, decisions of v = c / 10^7 in exact arithmetic. Returns the
    number of tied states, the smallest |D|, and G before and after y = 1100100 -> 1110100 with x = 1000000."""
    n = 8; p = Fraction(2994, 10000); c = Fraction(6726, 10000); v = c / 10 ** 7
    a1, b1, a2, b2 = p * (c - v), (1 - p) * (c - v), p * (c + v), (1 - p) * (c + v)
    V = {}; F = np.ones((n + 1,) * 4, np.int8); ties = 0; least = None
    for t in range(n, -1, -1):
        for i in range(t + 1):
            for j in range(t - i + 1):
                for k in range(t - i - j + 1):
                    l = t - i - j - k
                    if t == n:
                        V[i, j, k, l] = Fraction(0); continue
                    m1 = (a1 + i) / (a1 + b1 + i + j); m2 = (a2 + k) / (a2 + b2 + k + l)
                    q1 = m1 * (1 + V[i + 1, j, k, l]) + (1 - m1) * V[i, j + 1, k, l]
                    q2 = m2 * (1 + V[i, j, k + 1, l]) + (1 - m2) * V[i, j, k, l + 1]
                    V[i, j, k, l] = max(q1, q2); F[i, j, k, l] = 1 if q1 > q2 else 2
                    ties += q1 == q2; least = abs(q1 - q2) if least is None else min(least, abs(q1 - q2))
    G = lambda X, Y: walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0]
    return ties, float(least), G(0b0000001, 0b0010011), G(0b0000001, 0b0010111)


if __name__ == "__main__":
    names = "Lemma A breaks", "pathwise falls of G", "per-x breaks", "negative both-read sums", "G < 0 or J1 > J2", "G differs from the path count (n <= 8)"
    r = np.array(check(rule(8, 0.308, 0.777, 0.777 + 0.00971, False), 8))
    print("known pathwise counterexample, n = 8, p = 0.308, s1 = 0.777, s2 = s1 + 0.00971, rule D >= 0:")
    print("  " + "; ".join(f"{a} {b}" for a, b in zip(names, r)))
    for label, args in (("random", (500, 3, 10, False)), ("small s1, s2 just above s1", (150, 8, 10, True))):
        rules = run(np.random.default_rng(1 if label == "random" else 2), *args)
        print(f"{label}: {2 * args[0]} rules (both tie rules), n {args[1]}-{args[2]}; rules with")
        print("  " + "; ".join(f"{a} {b}" for a, b in zip(names, rules)))
    rules = identical(np.random.default_rng(3), 100)
    print("identical priors, decisions of v = 1e-7 c: 200 rules (both tie rules), n 3-10; rules with")
    print("  " + "; ".join(f"{a} {b}" for a, b in zip(names, rules)))
    ties, least, g0, g1 = exact_fall()
    print(f"identical priors, exact: n = 8, p = 2994/10000, c = 6726/10000, decisions of v = c/10^7: {ties} tied states, "
          f"smallest |D| {least:.1e}; x = 1000000, y = 1100100 -> 1110100 moves G from {g0} to {g1}")
    for n, p, q, s1, s2 in ((4, 0.1351, 0.1351, 36.75, 6.85), (3, 0.4486, 0.4599, 67.6, 87.9)):
        r = check(rule(n, p, s1, s2, False, q), n)
        print(f"outside the conjecture's region, n = {n}, p = {p}, q = {q}, s1 = {s1}, s2 = {s2}: negative both-read sums {r[3]}")
