"""Two sizes that PROOF.md, Step 19 uses, at a small mean p and T = n a1. Equal means, s2 = k s1.
Lead: D_n / (a1 T^-r min(1, (k - 1) log T)) with r = b1/(1 + b1). Step 19 says it stays above a positive constant.
Held: over records y of machine 2 with D_h(A, B + y) <= 0 and h >= n/4 pulls left, the smallest
P(loss rate < 2 d) / (a1 d^b1) with d = (h a1)^(-1/(1 + b1)). Lemma H says it stays above a positive constant.
Return: the smallest D_(h-1)(A + y, B + one loss) over the same records with a win. Lemma Q says it is >= 0.
Run: python held_records.py (50 s)"""
from math import lgamma, log
from sys import argv

import numpy as np
from numba import njit


@njit(cache=True)
def table(n, a1, b1, a2, b2):
    """D_h(A, B + y) in fresh[j, w] for a record y of j results with w wins, h = n - j."""
    value, fresh = np.zeros((n + 1, n + 1, n + 1)), np.zeros((n, n))
    for i in range(n - 1, -1, -1):
        for w1 in range(i + 1):
            for l1 in range(i - w1 + 1):
                p = (a1 + w1) / (a1 + b1 + w1 + l1)
                for w2 in range(i - w1 - l1 + 1):
                    j = i - w1 - l1
                    q = (a2 + w2) / (a2 + b2 + j)
                    q1 = p * (1 + value[w1 + 1, l1, w2]) + (1 - p) * value[w1, l1 + 1, w2]
                    q2 = q * (1 + value[w1, l1, w2 + 1]) + (1 - q) * value[w1, l1, w2]
                    value[w1, l1, w2] = max(q1, q2)
                    if w1 + l1 == 0:
                        fresh[j, w2] = q1 - q2
    return fresh


@njit(cache=True)
def after_loss(n, a1, b1, a2, b2):
    """D_(n-1-j)(A + y, B + one loss) in back[j, w] for a record y of j results with w wins."""
    value, back = np.zeros((n + 1, n + 1, n + 1)), np.zeros((n, n))
    for i in range(n - 2, -1, -1):
        for w1 in range(i + 1):
            for l1 in range(i - w1 + 1):
                p = (a1 + w1) / (a1 + b1 + w1 + l1)
                for w2 in range(i - w1 - l1 + 1):
                    j = i - w1 - l1
                    q = (a2 + w2) / (a2 + b2 + 1 + j)
                    q1 = p * (1 + value[w1 + 1, l1, w2]) + (1 - p) * value[w1, l1 + 1, w2]
                    q2 = q * (1 + value[w1, l1, w2 + 1]) + (1 - q) * value[w1, l1, w2]
                    value[w1, l1, w2] = max(q1, q2)
                    if j == 0:
                        back[w1 + l1, w1] = q1 - q2
    return back


def below(x, beta, alpha, grid=(np.arange(4000) + 0.5) / 4000):
    """P(v < x) for v ~ Beta(beta, alpha): v = x t^(1/beta) for beta < 1, and the plain integral if not."""
    x, power = min(x, 1 - 1e-9), min(beta, 1)
    v = x * grid ** (1 / power)
    size = lgamma(alpha + beta) - lgamma(alpha) - lgamma(beta) + power * log(x) - log(power)
    return np.mean(np.exp(size + (beta - power) * np.log(v) + (alpha - 1) * np.log1p(-v)))


if __name__ == "__main__":
    print("b1    p      n    T      lead at s2/s1 = 1.01, 1.5, 3    held   return")
    for b in map(float, argv[1:] or (0.5, 1, 2.5)):
        for p in (0.02, 0.05, 0.1):
            for n in (60, 120, 180):
                a = p * b / (1 - p)
                T, r = n * a, b / (1 + b)
                if T < 3:
                    continue
                lead, held, back = [], [], []
                for k in (1.01, 1.5, 3):
                    D = table(n, a, b, k * a, k * b)
                    lead.append(D[0, 0] / (a * T ** -r * min(1, (k - 1) * log(T))))
                    B = after_loss(n, a, b, k * a, k * b)
                    for j in range(1, 3 * n // 4):
                        d = ((n - j) * a) ** (-1 / (1 + b))
                        for w in range(j + 1):
                            if D[j, w] <= 0:
                                held.append(below(2 * d, k * b + j - w, k * a + w) / (a * d ** b))
                                back.append(B[j, w])
                print(f"{b:<5} {p:<6} {n:<4} {T:<6.1f}" + "".join(f" {x:9.3f}" for x in lead) + f"   {min(held):7.3f} {min(back):8.4f}", flush=True)
