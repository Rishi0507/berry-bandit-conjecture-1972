"""PROOF.md Step 28, "Two coupled strategies": the two-armed martingale split of Phi.
pi1 starts on machine 1 and pi2 on machine 2; both then follow the optimal rule (ties to machine 1), and both read the
same stacks of results, one per machine. The union record U_t holds the results that either strategy has seen after t
pulls, and f(U) = H(U) is the posterior mean of phi = (th1 - th2)(l(th2) - l(th1)) (H as in spread.py). With sigma the
first pull t >= 1 where the two choose different machines,
  Phi = sum over closes (pi1 on 2, pi2 on 1) of P (-f(U_sigma)) + sum over spreads (pi1 on 1, pi2 on 2) of P G,
G the conditional mean of the sum of c_t f(U_t) from sigma on, c_t = 1[pi1 on 1] - 1[pi2 on 1]. The script compares the
split with spread.phi (the record form) at random priors, counts closes with f > 0 and spreads with G < 0, and checks
that at each close the machine 1 result that pi2 lacks is a loss. About 40 s."""
import numpy as np
from functools import lru_cache
from scipy.special import digamma
from spread import phi, table


def split(n, p, s1, s2):
    """Close sums (f <= 0 and f > 0), spread sums (G >= 0 and G < 0), closes with f > 0, spreads with G < 0, closes on a win."""
    D = table(n, p, s1, s2)
    a1, b1, a2, b2 = p * s1, (1 - p) * s1, p * s2, (1 - p) * s2

    def mean(a, b, w, x):
        A, B = a + w, b + x
        return A / (A + B), p * (digamma(A) - digamma(A + B)) + (1 - p) * (digamma(B) - digamma(A + B)), A + B

    def f(U):
        m1, L1, S1 = mean(a1, b1, U[0], U[1])
        m2, L2, S2 = mean(a2, b2, U[2], U[3])
        return (m1 - m2) * (L2 - L1) + (m1 - p) / S1 + (m2 - p) / S2

    def choices(U, e1, e2):
        """Pulls so far, and each strategy's machine. e1: machine 1 results pi2 lacks; e2: machine 2 results pi1 lacks."""
        W1, X1, W2, X2 = U
        t = sum(U) - len(e1)
        r1 = D[W1, X1, W2 - sum(e2), X2 - len(e2) + sum(e2)]
        r2 = D[W1 - sum(e1), X1 - len(e1) + sum(e1), W2, X2]
        return t, 1 if r1 >= 0 else 2, 1 if r2 >= 0 else 2

    def moves(U, e1, e2, c1, c2):
        W1, X1, W2, X2 = U
        m1, m2 = (a1 + W1) / (s1 + W1 + X1), (a2 + W2) / (s2 + W2 + X2)
        if c1 == c2 == 1:   # pi2 reads the first result it lacks, pi1 a new one
            return [(m1, (W1 + 1, X1, W2, X2), e1[1:] + (1,), e2), (1 - m1, (W1, X1 + 1, W2, X2), e1[1:] + (0,), e2)]
        if c1 == c2 == 2:
            return [(m2, (W1, X1, W2 + 1, X2), e1, e2[1:] + (1,)), (1 - m2, (W1, X1, W2, X2 + 1), e1, e2[1:] + (0,))]
        if c1 == 2:         # both read results already in U
            return [(1.0, U, e1[1:], e2[1:])]
        return [(q1 * q2, (W1 + o1, X1 + 1 - o1, W2 + o2, X2 + 1 - o2), e1 + (o1,), e2 + (o2,))
                for o1, q1 in ((1, m1), (0, 1 - m1)) for o2, q2 in ((1, m2), (0, 1 - m2))]

    @lru_cache(maxsize=None)
    def rest(U, e1, e2):
        """Conditional mean of the sum of c_t f(U_t) from this pull on; 0 once the records agree."""
        if not e1:
            return 0.0
        t, c1, c2 = choices(U, e1, e2)
        v = ((c1 == 1) - (c2 == 1)) * f(U) if c1 != c2 else 0.0
        return v if t == n - 1 else v + sum(q * rest(*z) for q, *z in moves(U, e1, e2, c1, c2))

    m1, m2 = a1 / s1, a2 / s2
    front = [(q1 * q2, (o1, 1 - o1, o2, 1 - o2), (o1,), (o2,)) for o1, q1 in ((1, m1), (0, 1 - m1)) for o2, q2 in ((1, m2), (0, 1 - m2))]
    close = hot_sum = pos = neg = 0.0
    hot = low = on_win = 0
    while front:
        nxt = {}
        for q, U, e1, e2 in front:
            t, c1, c2 = choices(U, e1, e2)
            if c1 != c2:
                if c1 == 2:
                    x = -f(U); on_win += e1 != (0,); hot += x < 0
                    close, hot_sum = (close + q * x, hot_sum) if x >= 0 else (close, hot_sum + q * x)
                else:
                    G = rest(U, e1, e2)
                    pos, neg = (pos + q * G, neg) if G >= 0 else (pos, neg + q * G)
                    low += G < 0
            elif t < n - 1:
                for q2, *z in moves(U, e1, e2, c1, c2):
                    nxt[tuple(z)] = nxt.get(tuple(z), 0.0) + q * q2
        front = [(q, *z) for z, q in nxt.items()]
    return close, hot_sum, pos, neg, hot, low, on_win


if __name__ == "__main__":
    rng = np.random.default_rng(28)
    count, gap, worst, priors_hot, priors_low, wins, closes_hot, spreads_low = 1500, 0.0, 0.0, 0, 0, 0, 0, 0
    for _ in range(count):
        n, p = int(rng.integers(3, 11)), float(rng.uniform(0.02, 0.98))
        s1, s2 = np.sort(10 ** rng.uniform(np.log10(0.05), np.log10(200), 2))
        _, near, far, tot = phi(n, p, (s1 + s2) / 2, (s2 - s1) / 2)
        close, hot_sum, pos, neg, hot, low, on_win = split(n, p, s1, s2)
        gap = max(gap, abs(close + hot_sum + pos + neg - near - far) / tot)
        worst = max(worst, -(hot_sum + neg) / max(close + pos, 1e-300))
        priors_hot += hot > 0; priors_low += low > 0; closes_hot += hot; spreads_low += low; wins += on_win
    print(f"two-armed split: {count} priors, n 3-10, p 0.02-0.98, 0.05 <= s1 <= s2 <= 200")
    print(f"  largest |split - record form| / sum|terms|: {gap:.1e}")
    print(f"  closes with f > 0: {closes_hot} at {priors_hot} priors; spreads with G < 0: {spreads_low} at {priors_low} priors")
    print(f"  largest |closes with f > 0 and spreads with G < 0| / the other terms: {worst:.3f}")
    print(f"  closes where the machine 1 result pi2 lacks is a win: {wins}")
