"""PROOF.md Step 28, "Two martingales": the one-armed advantage D and the (OA) sum O without the early losses.
f_x = d_x c_x (names as in one_armed.gap_terms) and d_x = m_x - p are martingales with mean 0 under the prior. Let sigma be
the record where the horizon-(n-1) rule stops or the last pull, and call x parted if the horizon-n rule goes on there. Then
  D = sum_sigma P_x (p - m_x)^+ + sum_parted P_x U(x),   O = sum_{sigma, not parted} P_x f_x^- + sum_parted P_x m_x G(x + win),
U and G the sums of d and f over the pulls that the horizon-n rule still makes. The script compares both sides with gap_terms
at random priors, checks that the horizon-n rule stops after a loss at a parted x and that G >= 0 at every mean >= p, and
counts the priors where the theorem gives (OA): each parted x has mean >= p after one win, or no x is parted (the case that
the agreement result covers already). About 40 s."""
import numpy as np
from one_armed import ell, gap_terms, stay
from scipy.special import digamma


def split(n, p, s):
    """Both right sides, the least G at a mean >= p, the parted records with a mean < p after a win, those with G < 0 there,
    and the number of parted records where the horizon-n rule also goes on after a loss."""
    a0, b0 = p * s, (1 - p) * s; S = stay(n, a0, b0, p); U = np.zeros((n + 1, n + 1)); G = np.zeros((n + 1, n + 1)); f = {}; low_G = np.inf
    for t in range(n - 1, -1, -1):
        for w in range(t + 1):
            a, b = a0 + w, b0 + t - w; T = a + b; m = a / T
            f[t, w] = (m - p) * (ell(p) - p * (digamma(a) - digamma(T)) - (1 - p) * (digamma(b) - digamma(T)) + 1 / T)
            if t == 0 or S[n - t, w, t - w]:
                U[t, w] = m - p + m * U[t + 1, w + 1] + (1 - m) * U[t + 1, w]
                G[t, w] = f[t, w] + m * G[t + 1, w + 1] + (1 - m) * G[t + 1, w]
            if m >= p: low_G = min(low_G, G[t, w])
    D = O = 0.0; low = neg = loss = 0; P = {(0, 0): 1.0}
    for t in range(n):
        for w in range(t + 1):
            q = P.get((t, w), 0.0); m = (a0 + w) / (s + t)
            if not q: continue
            if t < n - 1 and (t == 0 or S[n - 1 - t, w, t - w]):
                P[t + 1, w + 1] = P.get((t + 1, w + 1), 0.0) + q * m; P[t + 1, w] = P.get((t + 1, w), 0.0) + q * (1 - m)
                continue
            D += q * max(p - m, 0.0)
            if t < n - 1 and S[n - t, w, t - w]:
                D += q * U[t, w]; O += q * m * G[t + 1, w + 1]
                low += (a0 + w + 1) / (s + t + 1) < p; neg += G[t + 1, w + 1] < 0; loss += S[n - t - 1, w, t - w + 1]
            else: O += q * max(-f[t, w], 0.0)
    return D, O, low_G, low, neg, loss


if __name__ == "__main__":
    rng = np.random.default_rng(28); gap_D = gap_O = 0.0; low_G = np.inf; loss = covered = early = negative = 0; N = 2500
    for _ in range(N):
        n = int(rng.integers(3, 50)); p = rng.uniform(0.01, 0.99); s = 10 ** rng.uniform(-1.5, 3)
        P, d, c, t = gap_terms(n, p, s); D, O, g, low, neg, l = split(n, p, s)
        gap_D = max(gap_D, abs(D / (P * d).sum() - 1)); gap_O = max(gap_O, abs(O / (P * d * c).sum() - 1))
        low_G = min(low_G, g); loss += l; covered += low == 0; negative += neg > 0; early += t.min() < n - 1
    print(f"{N} random priors, 3 <= n < 50: largest relative gap {gap_D:.1e} for D and {gap_O:.1e} for O against gap_terms")
    print(f"least G at a mean >= p: {low_G:.1e}; parted records where the horizon-n rule goes on after a loss: {loss}")
    print(f"the rules part before the last pull at {early} priors; the theorem gives (OA) at {covered} of {N}; G < 0 after a win at some parted record: {negative}")
    for n, p, s in ((32, 0.0222, 1.0), (64, 0.02261, 1.0), (128, 0.0163, 1.0), (64, 0.07344871618, 0.03844649402)):
        P, d, c, t = gap_terms(n, p, s); D, O, g, low, neg, l = split(n, p, s)
        print(f"window n = {n}, p = {p:.5f}, s = {s:.5f}: rules part early {t.min() < n - 1}, theorem applies {low == 0}, O = {O:.4e} (gap_terms {(P * d * c).sum():.4e})")
