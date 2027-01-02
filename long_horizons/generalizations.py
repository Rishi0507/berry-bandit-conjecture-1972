"""PROOF.md Step 29: which structure Berry's conjecture needs. Machine 1 has prior A, machine 2 prior B, n pulls.
1. Exact (rational) counterexamples to two broader claims: (a) predictive weights, where a Beta arm's next-pull win
   chance w_k p + (1 - w_k) W/k with w_k = s/(s + k) is replaced by any nonincreasing sequence and w1 <= w2; (b) convex
   order, B a fusion of A (same mean, B <=_cx A); (c) stochastic order with a ratio dB/dA that is not unimodal.
2. Random tests of the pseudo-data form: A a discrete prior with 3 to 6 atoms, B proportional to A th^al (1 - th)^be,
   mean(B) <= mean(A), split by the signs of al and be.
3. Random tests of a unimodal ratio dB/dA with mean(B) <= mean(A). About 30 s."""
import numpy as np
from fractions import Fraction as F
from numba import njit
from spread import table


def exact_weights(n, p, w1, w2):
    """D_n for arms with next-pull win chance w_k p + (1 - w_k) W/k after k pulls and W wins (chance p before any pull)."""
    V = {}
    r = lambda w, k, W: p if k == 0 else w[k] * p + (1 - w[k]) * F(W, k)
    for d in range(n - 1, -1, -1):
        for k1 in range(d + 1):
            k2 = d - k1
            for W1 in range(k1 + 1):
                for W2 in range(k2 + 1):
                    r1, r2 = r(w1, k1, W1), r(w2, k2, W2)
                    q1 = r1 * (1 + V.get((k1 + 1, W1 + 1, k2, W2), 0)) + (1 - r1) * V.get((k1 + 1, W1, k2, W2), 0)
                    q2 = r2 * (1 + V.get((k1, W1, k2 + 1, W2 + 1), 0)) + (1 - r2) * V.get((k1, W1, k2 + 1, W2), 0)
                    V[k1, W1, k2, W2] = max(q1, q2)
                    if d == 0:
                        return q1 - q2


def exact_atoms(n, t1, a1, t2, a2):
    """D_n for discrete priors (atoms t, weights a), in exact arithmetic."""
    def pred(t, a, k, W):
        w = [ai * ti ** W * (1 - ti) ** (k - W) for ti, ai in zip(t, a)]
        return sum(wi * ti for wi, ti in zip(w, t)) / sum(w)
    V = {}
    for d in range(n - 1, -1, -1):
        for k1 in range(d + 1):
            k2 = d - k1
            for W1 in range(k1 + 1):
                for W2 in range(k2 + 1):
                    r1, r2 = pred(t1, a1, k1, W1), pred(t2, a2, k2, W2)
                    q1 = r1 * (1 + V.get((k1 + 1, W1 + 1, k2, W2), 0)) + (1 - r1) * V.get((k1 + 1, W1, k2, W2), 0)
                    q2 = r2 * (1 + V.get((k1, W1, k2 + 1, W2 + 1), 0)) + (1 - r2) * V.get((k1, W1, k2 + 1, W2), 0)
                    V[k1, W1, k2, W2] = max(q1, q2)
                    if d == 0:
                        return q1 - q2


@njit(cache=True)
def atoms(n, t1, a1, t2, a2):
    """D_n for discrete priors, in floating point."""
    def pred(t, a, k, W):
        num = 0.0; den = 0.0
        for i in range(t.size):
            w = a[i] * t[i] ** W * (1 - t[i]) ** (k - W); num += w * t[i]; den += w
        return num / den
    V = np.zeros((n + 2, n + 2, n + 2, n + 2)); root = 0.0
    for d in range(n - 1, -1, -1):
        for k1 in range(d + 1):
            k2 = d - k1
            for W1 in range(k1 + 1):
                r1 = pred(t1, a1, k1, W1)
                for W2 in range(k2 + 1):
                    r2 = pred(t2, a2, k2, W2)
                    q1 = r1 * (1 + V[k1 + 1, W1 + 1, k2, W2]) + (1 - r1) * V[k1 + 1, W1, k2, W2]
                    q2 = r2 * (1 + V[k1, W1, k2 + 1, W2 + 1]) + (1 - r2) * V[k1, W1, k2 + 1, W2]
                    V[k1, W1, k2, W2] = max(q1, q2)
                    if d == 0:
                        root = q1 - q2
    return root


if __name__ == "__main__":
    # Beta check of the weight form: w_k = s/(s + k) gives the Beta arm.
    s1, s2, p = F(13, 10), F(41, 10), F(37, 100)
    beta = float(exact_weights(5, p, [s1 / (s1 + k) for k in range(6)], [s2 / (s2 + k) for k in range(6)]))
    assert abs(beta - table(5, 0.37, 1.3, 4.1)[0, 0, 0, 0]) < 1e-12
    print("weight form at Beta sequences, n = 5:", beta, "(matches the Beta solver)")
    w2 = [F(1), F(944, 1000)] + [F(867, 1000)] * 5 + [F(452, 1000)]
    w1 = list(w2); w1[1] = F(914, 1000)
    print("(a) nonincreasing weights, w1 <= w2, n = 8, p = 0.2097: D =", float(exact_weights(8, F(2097, 10000), w1, w2)))
    t = [F(44, 1000), F(466, 1000), F(772, 1000), F(901, 1000)]; a = [F(313, 1000), F(122, 1000), F(114, 1000), F(451, 1000)]
    tb = [(a[0] * t[0] + a[1] * t[1]) / (a[0] + a[1]), t[2], t[3]]; b = [a[0] + a[1], a[2], a[3]]
    assert sum(x * y for x, y in zip(t, a)) == sum(x * y for x, y in zip(tb, b))
    print("(b) fusion of the two lowest atoms, same mean, n = 10: D =", float(exact_atoms(10, t, a, tb, b)))
    t = [F(3, 200), F(53, 200), F(39, 50)]; a = [F(39, 200), F(217, 1000), F(147, 250)]; b = [F(423, 1000), F(0), F(577, 1000)]
    print("(c) B <=_st A, lower mean, ratio dB/dA not unimodal (middle atom removed), n = 6: D =", float(exact_atoms(6, t, a, t, b)))
    rng = np.random.default_rng(29); count = {}; bad = {}
    for _ in range(120000):
        n, m = int(rng.integers(2, 11)), int(rng.integers(3, 7))
        t = np.sort(rng.uniform(0.01, 0.99, m)); a = rng.dirichlet(np.ones(m)); al, be = rng.uniform(-5, 10, 2)
        b = a * t ** al * (1 - t) ** be; b /= b.sum()
        if b @ t > a @ t:
            continue
        key = "both >= 0" if min(al, be) >= 0 else "both < 0" if max(al, be) < 0 else "one < 0"
        count[key] = count.get(key, 0) + 1
        bad[key] = bad.get(key, 0) + (atoms(n, t, a, t, b) < -1e-10)
    print("pseudo-data tilts with mean(B) <= mean(A), n 2-10, 3-6 atoms (tested, D < 0):", {k: (count[k], bad[k]) for k in sorted(count)})
    tested = failed = 0
    for _ in range(60000):
        n, m = int(rng.integers(2, 11)), int(rng.integers(3, 7))
        t = np.sort(rng.uniform(0.01, 0.99, m)); a = rng.dirichlet(np.ones(m)); k = int(rng.integers(0, m))
        up, dn = np.sort(rng.uniform(0.01, 1, k + 1)), np.sort(rng.uniform(0.01, 1, m - k))[::-1]
        L = np.concatenate([up[:-1], [max(up[-1], dn[0])], dn[1:]])          # a unimodal sequence of multipliers
        b = a * L; b /= b.sum()
        if b @ t > a @ t:
            continue
        tested += 1; failed += atoms(n, t, a, t, b) < -1e-10
    print(f"unimodal ratio dB/dA with mean(B) <= mean(A), n 2-10, 3-6 atoms: {tested} tested, D < 0 at {failed}")
