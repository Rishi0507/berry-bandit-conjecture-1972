"""The inequalities behind PROOF.md Step 22, in floating point at random priors, and the bound it gives.
Lemma Z: E(m_h - c)^+ >= P v^2 exp(-S kl(c + 2v)). Lemma Y: P(theta2 >= c) <= exp(-s2 kl(c)). Then both conditions
of the proposition for the two choices of c, at n >= max(S^4, P^-32) and s2 = 400 S / (P (1 - p)^2). Here
P = p (1 - p) and S = max(s1, 1). A comparison only. Run: python data_ratio.py (5 s)"""
import numpy as np
from scipy.special import betainc, betaln, gammaln


def gap(x):
    """x - log(1 + x) without cancellation."""
    return np.where(abs(x) < 1e-3, x**2 / 2 - x**3 / 3 + x**4 / 4 - x**5 / 5, x - np.log1p(x))


def entropy(p, r_minus_p):
    """kl(r), the relative entropy between win rates p and r."""
    return p * gap(r_minus_p / p) + (1 - p) * gap(-r_minus_p / (1 - p))


def lemma_z(count, rng):
    ratios = []
    while len(ratios) < count:
        p, s = rng.uniform(0.02, 0.98), 10 ** rng.uniform(-3, 2.3)
        size, spread = max(s, 1), p * (1 - p)
        c = p + (1 - p) * 10 ** rng.uniform(-1.7, -0.02)
        v = (1 - c) / 2 * 10 ** rng.uniform(-1.2, -0.01)
        h = int(np.ceil(2 * size / v))
        low = spread * v * v * np.exp(-size * entropy(p, c + 2 * v - p))
        if h > 200000 or low < 1e-250:
            continue
        w = np.arange(h + 1)
        chance = np.exp(gammaln(h + 1) - gammaln(w + 1) - gammaln(h - w + 1)
                        + betaln(p * s + w, (1 - p) * s + h - w) - betaln(p * s, (1 - p) * s))
        ratios.append(np.sum(chance * np.maximum((p * s + w) / (s + h) - c, 0)) / low)
    return min(ratios)


def lemma_y(count, rng):
    p, s = rng.uniform(0.01, 0.99, count), 10 ** rng.uniform(-3, 4, count)
    c = p + (1 - p) * rng.uniform(0, 1, count)
    bound = np.exp(-s * entropy(p, c - p))
    return np.max(betainc((1 - p) * s, p * s, 1 - c)[bound > 1e-280] / bound[bound > 1e-280])


def conditions(count, rng):
    """Smallest log(n P v^3 / (12 S)) - S kl(c + 2v) and s2 kl(c) / log n in each range of n."""
    p = rng.uniform(0.0005, 0.9995, count)
    spread, size = p * (1 - p), 10 ** rng.uniform(-3, 12, count).clip(0)
    log_n = np.maximum(4 * np.log(size), -32 * np.log(spread)) * 10 ** rng.uniform(-1, 3, count).clip(0)
    moderate = log_n <= 25 * size / (1 - p)
    u, delta = np.sqrt(spread * (1 - p) ** 2 * log_n / (400 * size)), (2 * np.exp(-log_n / (12 * size))).clip(1e-12)
    shift, v = np.where(moderate, u, 1 - delta - p), np.where(moderate, u / 2, delta / 4)
    for name, chosen in (("moderate n", moderate), ("very long n", ~moderate & (delta > 1e-9))):
        first = log_n + np.log(spread * v ** 3 / (12 * size)) - size * entropy(p, shift + 2 * v)
        second = 400 * size / (spread * (1 - p) ** 2) * entropy(p, shift) / log_n
        print(f"{name:12s} {chosen.sum():8d} cases, first condition: least margin {first[chosen].min():.2f} (needs 0), "
              f"second: least s2 kl(c) / log n {second[chosen].min():.6f} (needs 2)")


if __name__ == "__main__":
    rng = np.random.default_rng(22)
    print(f"Lemma Z, 5000 cases: least ratio of the two sides {lemma_z(5000, rng):.1f} (needs 1)")
    print(f"Lemma Y, 400000 cases: largest ratio of the two sides {lemma_y(400000, rng):.4f} (needs at most 1)")
    conditions(3000000, rng)
    print("Bound on s2 / (s1 + 1) for every horizon, 1440 log((s1 + 2) / P) / (P^2 (1 - p)):")
    for p in (0.5, 0.2, 0.8):
        print(f"  p = {p}: " + ", ".join(f"s1 = {s}: {1440 * np.log((s + 2) / (p * (1 - p))) / (p * (1 - p)) ** 2 / (1 - p):.3g}" for s in (0.1, 1, 10, 100, 1000)))
