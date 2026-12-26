"""PROOF.md Step 28 at any mean: write each chance by its likelihood level lam = l(p) - l(th) >= 0, with
l(th) = p log th + (1-p) log(1-th), and by its side of p. Then, up to a positive constant,
Phi = int_{lam1 > lam2} (lam1 - lam2) e^{-s1 lam1 - s2 lam2} [K(lam1, lam2) - rho K(lam2, lam1)] dlam1 dlam2,
rho = e^{-(s2 - s1)(lam1 - lam2)}, K(lam1, lam2) = sum over the four side pairs of (sgn d1/|d2| - sgn d2/|d1|) g(th1, th2),
d = th - p. The script checks the change of variables, the term (lam1 - lam2) e^{-s1 lam1 - s2 lam2} K, against the
integrand of Phi at each pair of levels, then tests the bracket pointwise,
averaged over machine 2's level (the row version), and summed over every region of level pairs closed downward in both
levels, on a grid of 70 levels. About 45 s."""
import itertools
import numpy as np
from scipy.special import betaln
from spread import coef, table, lag, phi


def ell(t, p):
    return p * np.log(t) + (1 - p) * np.log1p(-t)


def sides(p, L):
    """L levels, the chance above p at each level, and the chance below p at the same level (bisection)."""
    u = (np.arange(L) + 0.5) / L
    up = p + (1 - p) * u ** 1.5 * (1 - 1e-9)
    lam = ell(p, p) - ell(up, p)
    lo, hi = np.full(L, 1e-300), np.full(L, p)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        f = ell(p, p) - ell(mid, p) - lam
        lo, hi = np.where(f > 0, mid, lo), np.where(f > 0, hi, mid)
    return lam, up, 0.5 * (lo + hi)


def bracket(n, p, s1, s2, L):
    """Levels, K[i, j] (machine 1 at level i, machine 2 at level j), and the bracket M on lam1 > lam2."""
    lam, up, dn = sides(p, L)
    G = lag(n, coef(n, table(n, p, s1, s2)), np.concatenate([up, dn]))
    gpp, gpm, gmp, gmm = G[:L, :L], G[:L, L:], G[L:, :L], G[L:, L:]
    dp, dm = up - p, p - dn
    K = (gpp - gmp) / dp[None, :] + (gpm - gmm) / dm[None, :] - (gpp - gpm) / dp[:, None] - (gmp - gmm) / dm[:, None]
    above = lam[:, None] > lam[None, :]
    rho = np.exp(-(s2 - s1) * np.where(above, lam[:, None] - lam[None, :], 0.0))
    return lam, K, np.where(above, K - rho * K.T, 0.0), above


def identity(rng, count):
    """At each pair of levels, compare (lam1 - lam2) e^{-s1 lam1 - s2 lam2} K times the constant with the integrand
    (th1 - th2)(l(th2) - l(th1)) g f1 f2 summed over the four side pairs, times |dth1/dlam1| |dth2/dlam2|."""
    worst = 0.0
    for _ in range(count):
        n = int(rng.integers(3, 16)); p = float(rng.uniform(0.03, 0.97))
        c = 10 ** rng.uniform(-0.5, 2.3); v = c * rng.uniform(0.01, 0.97); s1, s2 = c - v, c + v
        lam, up, dn = sides(p, 30)
        T = np.concatenate([up, dn]); G = lag(n, coef(n, table(n, p, s1, s2)), T)
        L = np.concatenate([lam, lam])
        logf = lambda s: (p * s - 1) * np.log(T) + ((1 - p) * s - 1) * np.log1p(-T) - betaln(p * s, (1 - p) * s)
        jac = T * (1 - T) / np.abs(T - p)
        A = np.exp(logf(s1)) * jac; B = np.exp(logf(s2)) * jac
        lhs = (T[:, None] - T[None, :]) * (L[:, None] - L[None, :]) * G * A[:, None] * B[None, :]
        lhs = lhs[:30, :30] + lhs[:30, 30:] + lhs[30:, :30] + lhs[30:, 30:]
        _, K, _, _ = bracket(n, p, s1, s2, 30)
        const = np.exp((s1 + s2) * ell(p, p) - betaln(p * s1, (1 - p) * s1) - betaln(p * s2, (1 - p) * s2))
        rhs = const * (lam[:, None] - lam[None, :]) * np.exp(-s1 * lam[:, None] - s2 * lam[None, :]) * K
        worst = max(worst, np.max(np.abs(lhs - rhs)) / max(np.max(np.abs(lhs)), 1e-300))
    print(f"level formula against the integrand, {count} priors, n 3-15, 30 x 30 level pairs: largest gap / largest term {worst:.1e}")


def lower_min(w):
    """Least sum of w over the regions closed downward in both levels: column j keeps the rows j < i < T(j), with T
    nonincreasing in j (w is zero on i <= j). Dynamic program over T."""
    f = np.zeros(w.shape[0] + 1)
    for j in range(w.shape[0]):
        f = np.concatenate([[0.0], np.cumsum(w[:, j])]) + np.minimum.accumulate(f[::-1])[::-1]
    return f.min()


def staircase_check(rng, count):
    """lower_min against every nonincreasing T on small random matrices."""
    bad = 0
    for _ in range(count):
        L = int(rng.integers(2, 5)); w = np.tril(rng.normal(size=(L, L)), -1)
        best = min(sum(w[i, j] for j in range(L) for i in range(j + 1, T[j]))
                   for T in itertools.product(range(L + 1), repeat=L) if all(T[j] <= T[j - 1] for j in range(1, L)))
        bad += abs(min(best, 0.0) - lower_min(w)) > 1e-12
    print(f"least sum over downward-closed regions against brute force, {count} matrices of size 2-4: {bad} mismatches")


def test(rng, count):
    half = point = point_half = row = row_half = neg = down = up = 0
    first = None; share = 0.0
    for _ in range(count):
        n = int(rng.integers(3, 21)); p = 0.5 if rng.random() < 0.25 else float(rng.uniform(0.03, 0.97))
        c = 10 ** rng.uniform(-0.5, 2.3); v = c * rng.uniform(0.01, 0.97); s1, s2 = c - v, c + v
        lam, K, M, above = bracket(n, p, s1, s2, 70)
        dl = np.gradient(lam)
        R = ((lam[:, None] - lam[None, :]) * np.exp(-s2 * lam[None, :]) * dl[None, :] * M).sum(axis=1)
        a = (M[above] < -1e-9 * np.abs(M).max()).any()
        b = (R < -1e-9 * np.abs(R).max()).any()
        half += p == 0.5; point += a; point_half += a and p == 0.5; row += b; row_half += b and p == 0.5
        neg += np.sum(R * np.exp(-s1 * lam) * dl) < 0
        w = np.where(above, (lam[:, None] - lam[None, :]) * np.exp(-s1 * lam[:, None] - s2 * lam[None, :])
                     * dl[:, None] * dl[None, :] * M, 0.0)
        tol = 1e-9 * np.abs(w).sum()
        down += lower_min(w) < -tol; up += w.sum() + lower_min(-w) < -tol
        share = max(share, -w[w < 0].sum() / np.abs(w).sum())
        if b and first is None:
            first = (n, round(p, 4), round(s1, 2), round(s2, 2), round(float(lam[np.argmin(R)]), 2))
    print(f"{count} priors, n 3-20, {half} at p = 1/2, 70 levels:")
    print(f"  bracket K - rho K' < 0 at some lam1 > lam2: {point} priors ({point_half} at p = 1/2)")
    print(f"  row version, average over lam2 < lam1 for each lam1, < 0 somewhere: {row} ({row_half} at p = 1/2)")
    print(f"  Phi from the grid < 0: {neg}")
    print(f"  first row failure (n, p, s1, s2, lam1): {first}")
    print(f"  least Phi over regions closed downward in both levels < 0: {down}; over regions closed upward < 0: {up}")
    print(f"  largest negative part of the weighted bracket, as a share of its total size: {share:.3f}")


if __name__ == "__main__":
    identity(np.random.default_rng(1), 200)
    staircase_check(np.random.default_rng(3), 300)
    test(np.random.default_rng(2), 3000)
