"""PROOF.md Step 28, identical priors. For levels la > lb, chances A- < B- < p < B+ < A+ (A at level la, B at lb),
a1..a4 = g at (A+,B+), (A+,B-), (A-,B+), (A-,B-) (machine 1 first), b1..b4 = g at (B+,A+), (B-,A+), (B+,A-), (B-,A-),
gamma = 1/D_b - 1/D_a on each side (D the distance from p) and sigma = 1/D_a+ + 1/D_a-, the bracket of level_orbits.py is
K(la, lb) - rho K(lb, la) = gp(a1 - a3) + gm(a2 - a4) + rho[gp(b1 - b3) + gm(b2 - b4)] + sigma[(a2 - b3) + rho(b2 - a3)]
                            + sigma(1 - rho)(b3 - a3).
The script checks this identity against level_orbits.bracket. Then, at identical priors (s1 = s2 = c), it takes the
decisions of v = 1e-7 c as those just past v = 0. States with |D| < 1e-12 there are ties (D vanishes for every v, as at
p = 1/2 with balanced records); it sends them all to machine 1, then all to machine 2. For each rule it tests that the
Bernstein coefficients of g never fall in either index: a floating-point certificate that g never falls as either
chance rises. About 30 s."""
import numpy as np
from math import comb
from spread import coef, table, lag
from level_orbits import sides, bracket


def orbit_identity(rng, count):
    worst = 0.0
    for _ in range(count):
        n = int(rng.integers(3, 16)); p = float(rng.uniform(0.03, 0.97))
        c = 10 ** rng.uniform(-0.5, 2); v = c * rng.uniform(0.01, 0.97); s1, s2 = c - v, c + v
        lam, K, M, above = bracket(n, p, s1, s2, 25)
        _, up, dn = sides(p, 25)
        G = lag(n, coef(n, table(n, p, s1, s2)), np.concatenate([up, dn]))
        gpp, gpm, gmp, gmm = G[:25, :25], G[:25, 25:], G[25:, :25], G[25:, 25:]
        i, j = np.nonzero(above)
        a1, a2, a3, a4 = gpp[i, j], gpm[i, j], gmp[i, j], gmm[i, j]
        b1, b2, b3, b4 = gpp[j, i], gmp[j, i], gpm[j, i], gmm[j, i]
        Dp, Dm = up - p, p - dn
        gp, gm, sg = 1 / Dp[j] - 1 / Dp[i], 1 / Dm[j] - 1 / Dm[i], 1 / Dp[i] + 1 / Dm[i]
        rho = np.exp(-(s2 - s1) * (lam[i] - lam[j]))
        rhs = (gp * (a1 - a3) + gm * (a2 - a4) + rho * (gp * (b1 - b3) + gm * (b2 - b4))
               + sg * ((a2 - b3) + rho * (b2 - a3)) + sg * (1 - rho) * (b3 - a3))
        worst = max(worst, np.max(np.abs(M[i, j] - rhs)) / np.max(np.abs(M)))
    print(f"orbit identity against the bracket, {count} priors, n 3-15, 25 levels: largest gap / largest |bracket| {worst:.1e}")


def bernstein(n, C):
    """beta[a, b]: coefficients of g in the degree-n Bernstein basis of each chance."""
    m = n + 1
    E = np.zeros((m, m, m))
    for i in range(m):
        for j in range(m - i):
            for a in range(i, n - j + 1):
                E[i, j, a] = comb(n - i - j, a - i)
    cn = np.array([comb(n, a) for a in range(m)], float)
    return np.einsum('akl,klb->ab', np.einsum('ijkl,ija->akl', C, E), E) / np.outer(cn, cn)


def identical(rng, count):
    falls = [0, 0, 0, 0]; ties = 0; gap = 0.0; th = np.array([0.3, 0.8])
    for t in range(count):
        n = int(rng.integers(3, 23)); p = 0.5 if rng.random() < 0.3 else float(rng.uniform(0.01, 0.99))
        c = 10 ** rng.uniform(-0.5, 2.5); v = 1e-7 * c
        D = table(n, p, c - v, c + v); tied = np.abs(D) < 1e-12
        made = np.indices(D.shape).sum(axis=0); ties += (tied & (made >= 1) & (made < n)).any()
        for r, fill in enumerate((0.0, -1.0)):
            C = coef(n, np.where(tied, fill, D)); beta = bernstein(n, C)
            if t < 50 and r == 0:
                B = lambda x: np.array([comb(n, a) * x ** a * (1 - x) ** (n - a) for a in range(n + 1)])
                G = lag(n, C, th)
                gap = max(gap, abs(B(0.3) @ beta @ B(0.8) - G[0, 1]) / np.abs(G).max())
            sc = np.abs(beta).max()
            falls[2 * r] += np.diff(beta, axis=0).min() < -1e-9 * sc
            falls[2 * r + 1] += np.diff(beta, axis=1).min() < -1e-9 * sc
    print(f"identical priors, {count} priors, n 3-22, decisions of v = 1e-7 c, {ties} with tied states: Bernstein form against g, largest gap {gap:.1e};")
    print(f"  ties to machine 1: coefficients fall in machine 1's index at {falls[0]} priors, in machine 2's at {falls[1]}")
    print(f"  ties to machine 2: coefficients fall in machine 1's index at {falls[2]} priors, in machine 2's at {falls[3]}")


if __name__ == "__main__":
    orbit_identity(np.random.default_rng(1), 60)
    identical(np.random.default_rng(2), 2000)
