"""PROOF.md Step 28: Lemma KB for the optimal rule just past identical priors at long horizons. Layered programs: the rule
(decisions of v = 1e-7 c; values within 1e-12 count as a tie, which goes to machine 1) keeps one layer of values at a time and stores its choices as int8; beta comes
from the exact formula with the reach counts found layer by layer and the sum done in two stages; the main term
(r1 + r2 - n)^+ comes from the law of the opening runs. Checked against per_stack.rule and against listing every pair of
stacks at small n. Then the least step of beta and the largest fall of the excess beta - M at one Bernstein step over the
main term's rise there, at n = 64, 96 and 128. About 35 s."""
from math import comb
import numpy as np
from numba import njit
from per_stack import rule, walk


@njit(cache=True)
def layered_rule(n, a1, b1, a2, b2):
    F = np.zeros((n + 1, n + 1, n + 1, n + 1), np.int8); after = np.zeros((n + 2, n + 2, n + 2))
    for d in range(n - 1, -1, -1):
        V = np.zeros((n + 2, n + 2, n + 2))
        for i in range(d + 1):
            for j in range(d - i + 1):
                for k in range(d - i - j + 1):
                    l = d - i - j - k
                    x = (a1 + i) / (a1 + b1 + i + j); y = (a2 + k) / (a2 + b2 + k + l)
                    q1 = x * (1 + after[i + 1, j, k]) + (1 - x) * after[i, j + 1, k]
                    q2 = y * (1 + after[i, j, k + 1]) + (1 - y) * after[i, j, k]
                    V[i, j, k] = max(q1, q2); F[i, j, k, l] = 1 if q1 - q2 >= -1e-12 else 2
        after = V
    return F


@njit(cache=True)
def beta_layers(F, n, H, binom):
    m = n - 1; T = np.zeros((m + 1, m + 1, m + 1))
    for start in (1, 2):
        sign = 1.0 if start == 1 else -1.0; N = np.zeros((n + 1, n + 1, n + 1))   # N[w1, l1, w2] at time t
        if start == 1:
            N[1, 0, 0] = 1.0; N[0, 1, 0] = 1.0
        else:
            N[0, 0, 1] = 1.0; N[0, 0, 0] = 1.0
        for t in range(1, n):
            nxt = np.zeros((n + 1, n + 1, n + 1))
            for w1 in range(t + 1):
                for l1 in range(t - w1 + 1):
                    for w2 in range(t - w1 - l1 + 1):
                        k = N[w1, l1, w2]
                        if k == 0.0:
                            continue
                        l2 = t - w1 - l1 - w2; i = w1 + l1; j = w2 + l2
                        if F[w1, l1, w2, l2] == 1:
                            f = sign * k / (binom[i, w1] * binom[j, w2])
                            for b in range(m + 1):
                                T[i, w1, b] += f * H[j, w2, b]
                            if t <= n - 2:
                                nxt[w1 + 1, l1, w2] += k; nxt[w1, l1 + 1, w2] += k
                        elif t <= n - 2:
                            nxt[w1, l1, w2 + 1] += k; nxt[w1, l1, w2] += k
            N = nxt
    B = np.ones((m + 1, m + 1))
    for i in range(m + 1):
        for w1 in range(i + 1):
            for a in range(m + 1):
                h = H[i, w1, a]
                if h != 0.0:
                    for b in range(m + 1):
                        B[a, b] += h * T[i, w1, b]
    return B


def tables(n):
    m = n - 1; H = np.zeros((m + 1, m + 1, m + 1))
    for i in range(m + 1):
        for w in range(i + 1):
            for a in range(w, m - i + w + 1):
                H[i, w, a] = comb(i, w) * comb(m - i, a - w) / comb(m, a)
    return H, np.array([[comb(j, w) for w in range(n + 1)] for j in range(n + 1)], float)


def main_term(F, n):
    """M[a, b]: mean of (r1 + r2 - n)^+ over stacks with a and b wins, from the law of each opening run."""
    m = n - 1; laws = []
    for machine in (1, 2):
        d = np.zeros((m + 1, n + 1)); count = {0: 1, 1: 1}
        for i in range(1, n):
            nxt = {}
            for w, k in count.items():
                if not (F[w, i - w, 0, 0] == 1 if machine == 1 else F[0, 0, w, i - w] == 2):
                    for a in range(w, m - i + w + 1):
                        d[a, i] += k * comb(m - i, a - w) / comb(m, a)
                elif i == n - 1:
                    d[w, n] += k / comb(m, w)
                else:
                    for e in (0, 1):
                        nxt[w + e] = nxt.get(w + e, 0) + k
            count = nxt
        laws.append(d)
    r = np.arange(n + 1)
    return laws[0] @ np.maximum(0, r[:, None] + r[None, :] - n) @ laws[1].T


def near(n, p, c):
    s1, s2 = c * (1 - 1e-7), c * (1 + 1e-7)
    return layered_rule(n, p * s1, (1 - p) * s1, p * s2, (1 - p) * s2)


def measure(n, p, c, H, binom):
    F = near(n, p, c); B = beta_layers(F, n, H, binom); M = main_term(F, n); E = B - M; least = np.inf; ratio = 0.0
    for ax in (0, 1):
        dB, dM, dE = np.diff(B, axis=ax), np.diff(M, axis=ax), np.diff(E, axis=ax)
        least = min(least, dB.min()); fall = dE < -1e-12
        if fall.any():
            ratio = max(ratio, (-dE[fall] / np.maximum(dM[fall], 1e-300)).max())
    return least, ratio, E.sum() / B.sum()


def listed(F, n):
    """beta and M by listing every pair of stacks."""
    m = n - 1; N = 1 << m; wins = np.array([bin(S).count("1") for S in range(N)])
    def opening(S, machine):
        r = 1; w = S & 1
        while r < n and (F[w, r - w, 0, 0] == 1 if machine == 1 else F[0, 0, w, r - w] == 2):
            w += (S >> r) & 1 if r < n - 1 else 0; r += 1
        return r
    r1 = np.array([opening(S, 1) for S in range(N)]); r2 = np.array([opening(S, 2) for S in range(N)])
    G = np.array([[walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0] for Y in range(N)] for X in range(N)])
    K = np.maximum(0, r1[:, None] + r2[None, :] - n); B = np.zeros((m + 1, m + 1)); M = np.zeros((m + 1, m + 1))
    for a in range(m + 1):
        for b in range(m + 1):
            sel = np.ix_(wins == a, wins == b); B[a, b] = G[sel].mean(); M[a, b] = K[sel].mean()
    return B, M


if __name__ == "__main__":
    same = True
    for n, p, c in ((12, 0.2994, 0.6726), (12, 0.12, 0.26)):
        A, F = rule(n, p, c * (1 - 1e-7), c * (1 + 1e-7), False), near(n, p, c)
        same &= all(A[w1, l1, w2, t - w1 - l1 - w2] == F[w1, l1, w2, t - w1 - l1 - w2]
                    for t in range(n) for w1 in range(t + 1) for l1 in range(t - w1 + 1) for w2 in range(t - w1 - l1 + 1))
    err = 0.0
    for p, c in ((0.2994, 0.6726), (0.12, 0.26)):
        F = near(10, p, c); H, binom = tables(10); B, M = listed(F, 10)
        err = max(err, abs(beta_layers(F, 10, H, binom) - B).max(), abs(main_term(F, 10) - M).max())
    print(f"layered rule equals per_stack.rule at every state, n = 12, two priors: {same}; beta and M against listing every "
          f"pair of stacks, n = 10, two priors: largest difference {err:.0e}")
    rng = np.random.default_rng(31)
    for n in (64, 96, 128):
        H, binom = tables(n)
        priors = [(0.08, 0.1), (0.08, 0.2), (0.029, 0.045)] + [(float(10 ** rng.uniform(-1.6, -0.3)), float(10 ** rng.uniform(-1.7, 0.3))) for _ in range(5)]
        res = [measure(n, p, c, H, binom) + (p, c) for p, c in priors]
        worst = max(res, key=lambda r: r[1])
        print(f"n = {n}, {len(res)} priors: least step of beta {min(r[0] for r in res):.0e}; largest excess fall over the main "
              f"term's rise {worst[1]:.3f} at p = {worst[3]:.3f}, c = {worst[4]:.3f} (excess share {worst[2]:.4f})")
