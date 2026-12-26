"""PROOF.md Step 28: spreading the data at a fixed total. At equal means p, s1 = c - v, s2 = c + v, and
Dt(v) = Z(s1) Z(s2) D_n with Z(s) = B(ps, (1-p)s). Step 28 proves Dt'(v) = Z(s1) Z(s2) Phi(v), with
Phi = sum over final records r of N1(r) (P1(r) - P2(r)) H(r) and
H = (m1 - m2)(L2 - L1) + (m1 - p)/S1 + (m2 - p)/S2 at the posterior after r (m mean, S concentration, L mean of
l = p log th + (1-p) log(1-th)). The spreading claim is Phi >= 0. This script checks the identity against a finite
difference, tests the claim at random priors and by a local search, counts the priors where D itself falls, and at
p = 1/2 tests the flip inequality g(th) >= g(1 - th) on th1 + th2 > 1, by region and on eight-point orbits. It also tests the two parts of the quadrant flip: g never falls in th2 (any
mean), and the level-pair inequality (p = 1/2). About 60 s."""
import numpy as np
from numba import njit
from scipy.special import betaln, digamma
from transitive import advantages


@njit(cache=True)
def coef(n, D):
    """N1 * (number of start-1 result strings - number of start-2 strings) at each final record (i, j, k, l)."""
    out = np.zeros((n + 1, n + 1, n + 1, n + 1))
    for s in range(2):
        W = np.zeros((n + 2, n + 2, n + 2, n + 2))
        W[0, 0, 0, 0] = 1.0
        for d in range(n):
            for i in range(d + 1):
                for j in range(d - i + 1):
                    for k in range(d - i - j + 1):
                        l = d - i - j - k
                        w = W[i, j, k, l]
                        if w == 0.0:
                            continue
                        if (s == 0) if d == 0 else D[i, j, k, l] >= 0:
                            W[i + 1, j, k, l] += w
                            W[i, j + 1, k, l] += w
                        else:
                            W[i, j, k + 1, l] += w
                            W[i, j, k, l + 1] += w
        for i in range(n + 1):
            for j in range(n + 1 - i):
                for k in range(n + 1 - i - j):
                    out[i, j, k, n - i - j - k] += (1 - 2 * s) * (i + j) * W[i, j, k, n - i - j - k]
    return out


@njit(cache=True)
def lag(n, C, T):
    """g(th) = E_th[N1(start 1) - N1(start 2)] at every pair of grid points of T."""
    m = T.size
    P = np.zeros((m, n + 1, n + 1))
    for a in range(m):
        for i in range(n + 1):
            for j in range(n + 1):
                P[a, i, j] = T[a] ** i * (1 - T[a]) ** j
    G = np.zeros((m, m))
    for i in range(n + 1):
        for j in range(n + 1 - i):
            for k in range(n + 1 - i - j):
                c = C[i, j, k, n - i - j - k]
                if c != 0.0:
                    for a in range(m):
                        for b in range(m):
                            G[a, b] += c * P[a, i, j] * P[b, k, n - i - j - k]
    return G


def table(n, p, s1, s2):
    return advantages(n, p * s1, (1 - p) * s1, p * s2, (1 - p) * s2)


def phi(n, p, c, v):
    """D, and the two parts of Phi and the sum of |terms|, from the record form."""
    s1, s2 = c - v, c + v
    D = table(n, p, s1, s2)
    C = coef(n, D)
    i, j, k = (np.array(z) for z in zip(*[(i, j, k) for i in range(n + 1) for j in range(n + 1 - i) for k in range(n + 1 - i - j)]))
    l = n - i - j - k
    a1, b1, a2, b2 = p * s1 + i, (1 - p) * s1 + j, p * s2 + k, (1 - p) * s2 + l
    w = C[i, j, k, l] * np.exp(betaln(a1, b1) - betaln(p * s1, (1 - p) * s1) + betaln(a2, b2) - betaln(p * s2, (1 - p) * s2))
    S1, S2 = a1 + b1, a2 + b2
    m1, m2 = a1 / S1, a2 / S2
    L1 = p * (digamma(a1) - digamma(S1)) + (1 - p) * (digamma(b1) - digamma(S1))
    L2 = p * (digamma(a2) - digamma(S2)) + (1 - p) * (digamma(b2) - digamma(S2))
    near, far = (m1 - p) / S1 + (m2 - p) / S2, (m1 - m2) * (L2 - L1)
    return D[0, 0, 0, 0], np.sum(w * near), np.sum(w * far), np.sum(np.abs(w * (near + far)))


def tilde(n, p, c, v):
    lz = lambda s: betaln(p * s, (1 - p) * s)
    return table(n, p, c - v, c + v)[0, 0, 0, 0] * np.exp(lz(c - v) + lz(c + v) - 2 * lz(c))


def draw(rng, nlo, nhi):
    c = 10 ** rng.uniform(-0.5, 2.3)
    return int(rng.integers(nlo, nhi + 1)), float(rng.uniform(0.03, 0.97)), c, c * float(rng.uniform(0.01, 0.97))


def identity(rng, count):
    worst = 0.0
    for _ in range(count):
        n, p, c, v = draw(rng, 2, 16)
        D, near, far, _ = phi(n, p, c, v)
        e = 1e-5 * c
        fd = (tilde(n, p, c, v + e) - tilde(n, p, c, v - e)) / (2 * e) * np.exp(2 * betaln(p * c, (1 - p) * c) - betaln(p * (c - v), (1 - p) * (c - v)) - betaln(p * (c + v), (1 - p) * (c + v)))
        worst = max(worst, abs(fd - near - far) / abs(near + far))
    print(f"identity: {count} priors, n 2-16, largest relative gap between Phi and a central difference of Dt: {worst:.1e}")


def random_test(rng, count):
    neg = falls = nneg = fneg = 0
    least = 1.0
    for _ in range(count):
        n, p, c, v = draw(rng, 2, 30)
        if rng.random() < 0.5:
            p = 0.5
        D, near, far, tot = phi(n, p, c, v)
        F = near + far
        neg += F < 0
        nneg += near < 0
        fneg += far < 0
        least = min(least, F / tot)
        e = 1e-5 * c
        falls += table(n, p, c - v - e, c + v + e)[0, 0, 0, 0] < table(n, p, c - v + e, c + v - e)[0, 0, 0, 0] - 1e-12
    print(f"random: {count} priors, n 2-30, half at p = 1/2: Phi < 0 at {neg}; least Phi / sum|terms| {least:.2e}")
    print(f"  the part (m1 - p)/S1 + (m2 - p)/S2 is negative at {nneg}, the part (m1 - m2)(L2 - L1) at {fneg}; D itself falls at {falls}")


def search(rng, starts, steps):
    best = (2.0, None)
    for _ in range(starts):
        x = list(draw(rng, 3, 24))
        D, near, far, tot = phi(*x)
        r = (near + far) / tot
        for _ in range(steps):
            y = [x[0], min(0.99, max(0.01, x[1] + rng.normal(0, 0.03))), x[2] * np.exp(rng.normal(0, 0.2)), 0.0]
            y[3] = y[2] * min(0.995, max(0.001, x[3] / x[2] + rng.normal(0, 0.05)))
            D, near, far, tot = phi(*y)
            if (near + far) / tot < r:
                x, r = y, (near + far) / tot
        if r < best[0]:
            best = (r, x)
    r, (n, p, c, v) = best
    print(f"search: {starts} starts x {steps} steps, n 3-24: least Phi / sum|terms| {r:.2e} at n {n}, p {p:.4f}, s1 {c - v:.4f}, s2 {c + v:.4f}")


def flip(rng, count):
    m = 81
    T = (np.arange(m) + 0.5) / m
    X1, X2 = np.meshgrid(T, T, indexing="ij")
    ell = lambda t: 0.5 * np.log(t * (1 - t))
    h = (X1 - X2) * (ell(X2) - ell(X1))
    quad = (X1 > 0.5) & (X2 > 0.5)
    mixed = (X1 + X2 > 1) & ~quad
    fq = fm = mneg = 0
    lo, hi = np.inf, 0.0
    for _ in range(count):
        n, _, c, v = draw(rng, 3, 20)
        s1, s2 = c - v, c + v
        G = lag(n, coef(n, table(n, 0.5, s1, s2)), T)
        F = G - G[::-1, ::-1]
        fq += F[quad].min() < -1e-9 * np.abs(G).max()
        fm += F[mixed].min() < -1e-9 * np.abs(G).max()
        dens = np.exp((s1 / 2 - 1) * np.log(X1 * (1 - X1)) + (s2 / 2 - 1) * np.log(X2 * (1 - X2)))
        q, x = np.sum(dens * F * h * quad), np.sum(dens * F * h * mixed)
        mneg += x < 0
        lo, hi = min(lo, x / q), max(hi, x / q)
    print(f"p = 1/2, {count} priors, n 3-20, {m} x {m} grid: g(th) < g(1 - th) somewhere on the quadrant th1, th2 > 1/2 at {fq},")
    print(f"  somewhere on the mixed part of th1 + th2 > 1 at {fm}; mixed part of Phi negative at {mneg}, mixed / quadrant from {lo:.2f} to {hi:.2f}")


def orbits(rng, count):
    """p = 1/2: the flip inequality by region, and the eight-point inequality I1 + rho I2 >= 0 for deviations a > b > 0."""
    m = 120
    T = (np.arange(m) + 0.5) / m
    U = T - 0.5
    X1, X2 = np.meshgrid(T, T, indexing="ij")
    one = (X1 + X2 > 1) & (X1 > 0.5) & (X2 < 0.5)
    two = (X1 + X2 > 1) & (X2 > 0.5) & (X1 < 0.5)
    A, B = np.meshgrid(np.arange(m // 2, m), np.arange(m // 2, m), indexing="ij")
    A, B = A[U[A] > U[B]], B[U[A] > U[B]]
    a, b, rA, rB = U[A], U[B], m - 1 - A, m - 1 - B
    f1 = f2 = f8 = 0
    w1 = w8 = 0.0
    for _ in range(count):
        n, _, c, v = draw(rng, 3, 22)
        G = lag(n, coef(n, table(n, 0.5, c - v, c + v)), T)
        G /= np.abs(G).max()
        F = G - G[::-1, ::-1]
        w1 = min(w1, F[one].min())
        f1 += F[one].min() < -1e-9
        f2 += F[two].min() < -1e-9
        I1 = (a - b) * (G[A, B] - G[rA, rB]) + (a + b) * (G[A, rB] - G[rA, B])
        I2 = (a - b) * (G[B, A] - G[rB, rA]) + (a + b) * (G[rB, A] - G[B, rA])
        x = (I1 + ((0.25 - a ** 2) / (0.25 - b ** 2)) ** v * I2).min()
        w8 = min(w8, x)
        f8 += x < -1e-12
    print(f"p = 1/2, {count} priors, n 3-22, {m}-point grid: flip fails where machine 1 is good at {f1} (worst {w1:.1e} of the")
    print(f"  largest lag), where machine 2 is good at {f2}; I1 + rho I2 < 0 at some a > b at {f8} (worst {w8:.1e})")


def quadrant(rng, count):
    """The two parts of the quadrant flip: g never falls in th2 (any mean), and b_a >= b_{n-a} for a > n/2 at mean 1/2,
    where b_a are the degree-n Bernstein coefficients of g(., 1/2)."""
    from math import comb
    T = np.linspace(0.0, 1.0, 81)
    falls = pairs = half = 0
    for _ in range(count):
        n, p, c, v = draw(rng, 3, 22)
        if rng.random() < 0.5:
            p = 0.5
        C = coef(n, table(n, p, c - v, c + v))
        G = lag(n, C, T)
        falls += np.diff(G, axis=1).min() < -1e-9 * np.abs(G).max()
        if p == 0.5:
            half += 1
            b = np.zeros(n + 1)
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    for k in range(n + 1 - i - j):
                        w = C[i, j, k, n - i - j - k] * 0.5 ** (n - i - j)
                        for r in range(n - i - j + 1):
                            b[i + r] += w * comb(n - i - j, r)
            b /= np.array([comb(n, a) for a in range(n + 1)])
            pairs += any(b[a] < b[n - a] - 1e-9 * np.abs(b).max() for a in range(n // 2 + 1, n + 1))
    print(f"quadrant flip parts, {count} priors, n 3-22, half at p = 1/2: g falls in th2 somewhere at {falls};")
    print(f"  level-pair inequality b_a >= b_(n-a) fails at {pairs} of the {half} at p = 1/2")


if __name__ == "__main__":
    identity(np.random.default_rng(1), 300)
    random_test(np.random.default_rng(2), 3000)
    search(np.random.default_rng(3), 80, 25)
    flip(np.random.default_rng(4), 3000)
    orbits(np.random.default_rng(5), 3000)
    quadrant(np.random.default_rng(6), 1000)
