"""PROOF.md Step 28: the spreading claim Phi(v) >= 0 at long horizons. Phi = E[(th1 - th2) g_v(th) (l(th2) - l(th1))]
with g_v(th) = sum_{a,b} beta_v[a, b] B_a(th1) B_b(th2) in Bernstein form, so Phi = sum_{a,b} beta_v[a, b] K[a, b], where
K[a, b] is the mean of (th1 - th2)(l(th2) - l(th1)) B_a(th1) B_b(th2) under the two priors, in closed form from Beta
functions and digammas. beta_v comes from the layered programs of long_kb.py, for the optimal rule at s1 = c - v,
s2 = c + v. Checked against the record form of spread.py, then tested at random (p, c, v) for n = 48, 64, 96, 128.
It also splits Phi into Phi_main, the same sum with the Bernstein coefficients of the opening runs' main term
(r1 + r2 - n)^+ (main_term of long_kb.py), and the excess Phi - Phi_main, also at 400 random priors with n from 4 to 16.
About 50 s."""
from math import comb, log
import numpy as np
from scipy.special import betaln, digamma
from long_kb import beta_layers, layered_rule, main_term, tables


def moments(m, p, s):
    """For theta ~ Beta(ps, (1-p)s) and each a: the means of B_a, theta B_a, l B_a and theta l B_a."""
    al, be = p * s, (1 - p) * s; a = np.arange(m + 1); lc = np.array([log(comb(m, k)) for k in a])
    e0 = np.exp(lc + betaln(al + a, be + m - a) - betaln(al, be))
    e1 = np.exp(lc + betaln(al + a + 1, be + m - a) - betaln(al, be))
    l0 = e0 * (p * (digamma(al + a) - digamma(al + be + m)) + (1 - p) * (digamma(be + m - a) - digamma(al + be + m)))
    l1 = e1 * (p * (digamma(al + a + 1) - digamma(al + be + m + 1)) + (1 - p) * (digamma(be + m - a) - digamma(al + be + m + 1)))
    return e0, e1, l0, l1


def phi(n, p, c, v, H, binom):
    """Phi, the sum of the absolute values of its terms beta_v[a, b] K[a, b], and Phi_main."""
    s1, s2 = c - v, c + v
    F = layered_rule(n, p * s1, (1 - p) * s1, p * s2, (1 - p) * s2); B = beta_layers(F, n, H, binom)
    e01, e11, l01, l11 = moments(n - 1, p, s1); e02, e12, l02, l12 = moments(n - 1, p, s2)
    K = np.outer(e11, l02) - np.outer(l11, e02) - np.outer(e01, l12) + np.outer(l01, e12)
    return (B * K).sum(), np.abs(B * K).sum(), (main_term(F, n) * K).sum()


def draw(rng):
    c = float(10 ** rng.uniform(-1.5, 2.3))
    return float(rng.uniform(0.02, 0.98)), c, c * float(rng.uniform(0.005, 0.98))


if __name__ == "__main__":
    import spread
    rng = np.random.default_rng(3); worst = 0.0
    for _ in range(12):
        n = int(rng.integers(4, 15)); p, c, v = draw(rng)
        _, near, far, total = spread.phi(n, p, c, v)
        worst = max(worst, abs(phi(n, p, c, v, *tables(n))[0] - (near + far)) / total)
    print(f"Bernstein form against the record form of spread.py, 12 random priors with n from 4 to 14: largest difference "
          f"over the sum of |terms| {worst:.0e}")
    rng = np.random.default_rng(41)
    for n, count in ((48, 300), (64, 60), (96, 15), (128, 8)):
        H, binom = tables(n); negative = main = excess = 0; least = (np.inf, None); ratio = 0.0
        for _ in range(count):
            p, c, v = draw(rng); f, total, fm = phi(n, p, c, v, H, binom); negative += f < 0
            main += fm < -1e-12 * total; excess += f - fm < -1e-12 * total; ratio = max(ratio, (fm - f) / fm if fm > 0 else 0)
            if f / total < least[0]:
                least = (f / total, (p, c, v / c))
        print(f"n = {n}, {count} random (p, c, v): Phi < 0 at {negative}; least Phi over the sum of |terms| {least[0]:.2e} at "
              f"p = {least[1][0]:.3f}, c = {least[1][1]:.3f}, v / c = {least[1][2]:.3f}. Phi_main < 0 at {main}, excess < 0 at "
              f"{excess}, largest -excess / Phi_main {ratio:.3f}")
    rng = np.random.default_rng(59); main = excess = negative = 0; ratio = (0.0, None)
    for _ in range(400):
        n = int(rng.integers(4, 17)); p, c, v = draw(rng); f, total, fm = phi(n, p, c, v, *tables(n))
        negative += f < 0; main += fm < -1e-12 * total; excess += f - fm < -1e-12 * total
        if fm > 0 and (fm - f) / fm > ratio[0]:
            ratio = ((fm - f) / fm, (n, p, c, v / c))
    print(f"400 random priors with n from 4 to 16: Phi < 0 at {negative}, Phi_main < 0 at {main}, excess < 0 at {excess}; "
          f"largest -excess / Phi_main {ratio[0]:.3f} at n = {ratio[1][0]}, p = {ratio[1][1]:.3f}, c = {ratio[1][2]:.3f}, "
          f"v / c = {ratio[1][3]:.3f}")
