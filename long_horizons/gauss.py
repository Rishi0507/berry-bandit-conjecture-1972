"""Gaussian two-armed bandit, unit noise, priors N(m_i, 1/tau_i).
D_n depends on delta = m1 - m2, tau1, tau2. U_m(delta) = value minus m*m2.
U_m(d) = max(d + E U'(d + s1 Z), E U''(d + s2 Z)), s_i^2 = 1/tau_i - 1/(tau_i + 1).
Store R = U - m * d^+, which tends to 0 at both ends of the grid."""
import numpy as np
from math import sqrt
from scipy.special import ndtr

Z, W = np.polynomial.hermite_e.hermegauss(60)
W = W / W.sum()


def Epos(d, s):
    # E (d + s Z)^+
    x = d / s
    return d * ndtr(x) + s * np.exp(-x * x / 2) / sqrt(2 * np.pi)


def EU(R, grid, m, d, s):
    # E U_m(d + s Z) with U = R + m (.)^+
    pts = d[:, None] + s * Z[None, :]
    return np.interp(pts, grid, R, left=0.0, right=0.0) @ W + m * Epos(d, s)


def solve(n, t1, t2, delta0=0.0, L=None, h=None, all_h=False):
    """Returns D_n at delta0 (and D_h for h <= n if all_h, via separate roots)."""
    L = L or 10 / sqrt(min(t1, t2))
    sig = lambda t: sqrt(1 / t - 1 / (t + 1))
    h = h or sig(min(t1, t2) + n) / 6
    grid = np.arange(-L, L + h / 2, h)
    # layer at depth d: dict (k1) -> R array, k2 = d - k1; remaining m = n - d
    nxt = None
    for d in range(n - 1, -1, -1):
        m = n - d
        cur = {}
        for k1 in range(d + 1):
            k2 = d - k1
            s1, s2 = sig(t1 + k1), sig(t2 + k2)
            if m == 1:
                q1, q2 = grid.copy(), np.zeros_like(grid)
            else:
                q1 = grid + EU(nxt[k1 + 1], grid, m - 1, grid, s1)
                q2 = EU(nxt[k1], grid, m - 1, grid, s2)
            if d == 0:
                return (grid, q1 - q2) if delta0 is None else np.interp(delta0, grid, q1 - q2)
            cur[k1] = np.maximum(q1, q2) - m * np.maximum(grid, 0)
        nxt = cur


if __name__ == "__main__":
    import sys
    # sanity: n = 2, delta = 0: D_2 = E(th1 - m)^+ ... compare with closed form
    # D_2 = E[max(d + s1 Z, 0)] - E[max(-s2 Z, 0)] at d = 0 -> (s1 - s2)/sqrt(2 pi)
    t1, t2 = 1.0, 1.5
    s = lambda t: sqrt(1 / t - 1 / (t + 1))
    print("n=2", solve(2, t1, t2), (s(t1) - s(t2)) / sqrt(2 * np.pi))
    for n in [5, 10, 20]:
        print(n, solve(n, t1, t2), solve(n, t1, t2, h=s(t1 + n) / 12))
