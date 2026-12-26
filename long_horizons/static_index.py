"""PROOF.md Step 28, static index rules: machine 1 at (w1, l1, w2, l2) iff I1(w1, l1) >= I2(w2, l2), with indices that do
not depend on the time. Checks the two closed forms for the lag G against the walks, exactly, over every pair of stacks:
G = #{a <= min(alpha - 1, m) : a + c1(U_a) >= m} when I1(0, 0) >= I2(0, 0), and G = (alpha + beta - m)^+ when the two
starting indices are equal. Then it counts falls of G, result by result, for random rules: none with equal starting
indices and swap-monotone indices; falls in machine 1 when machine 1 starts higher; falls when both indices get the same
time-dependent term T(t) |r|, t the number of pulls and |r| the record size. About 30 s."""
import numpy as np
from per_stack import check, walk


def index(rng, n, ties):
    """Random index on records, rising with a win in place of a loss (swap-monotone)."""
    I = np.zeros((n, n))
    for j in range(n):
        v = np.sort(rng.integers(0, 4, j + 1) + (0 if ties else rng.random(j + 1)))
        for w in range(j + 1):
            I[w, j - w] = v[w]
    return I


def rule(I1, I2, n, T=None):
    F = np.full((n + 1,) * 4, 2, np.int8)
    for s in np.ndindex(*(n + 1,) * 4):
        t = sum(s)
        if 1 <= t <= n - 1 and s[0] + s[1] < n and s[2] + s[3] < n:
            bonus = 0 if T is None else T[t] * (s[0] + s[1] - s[2] - s[3])
            if I1[s[0], s[1]] + bonus >= I2[s[2], s[3]]:
                F[s] = 1
    return F


def indices(I, n, S):
    """Index after a = 0..m results of the stack S."""
    out = []; w = 0
    for a in range(n):
        out.append(I[w, a - w])
        if a < n - 1:
            w += (S >> a) & 1
    return np.array(out)


def closed_forms(rng):
    pairs = pairs2 = bad1 = bad2 = 0
    for n in range(3, 9):
        m = n - 1
        for _ in range(20):
            ties = bool(rng.integers(2)); equal = bool(rng.integers(2))
            I1 = rng.integers(0, 4, (n, n)) + (0 if ties else rng.random((n, n))); I2 = index(rng, n, ties)
            if equal:
                I1 = index(rng, n, ties); I1[0, 0] = I2[0, 0]
            else:
                I1[0, 0] = max(I1[0, 0], I2[0, 0])
            F = rule(I1, I2, n)
            for X in range(1 << m):
                U = np.minimum.accumulate(indices(I1, n, X))
                for Y in range(1 << m):
                    v = indices(I2, n, Y); V1 = np.minimum.accumulate(v[1:])
                    G = walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0]
                    alpha = int((U >= v[0]).sum()); pairs += 1
                    bad1 += G != sum(1 for a in range(min(alpha - 1, m) + 1) if a + int((V1 > U[a]).sum()) >= m)
                    if equal:
                        beta = int(np.cumprod(V1 > v[0]).sum()); pairs2 += 1
                        bad2 += G != max(0, alpha + beta - m)
    print(f"closed forms, 120 random rules with n = 3 to 8: general form at {pairs} stack pairs, mismatches {bad1}; "
          f"equal-start form at the {pairs2} pairs of the rules with equal starting indices, mismatches {bad2}")


def falls(rng):
    swap = lambda F: (3 - F.transpose(2, 3, 0, 1)).astype(np.int8)
    for name in ("equal start", "machine 1 starts higher", "time-dependent term"):
        for n, count in ((6, 600), (8, 100)):
            k = fx = fy = 0
            for _ in range(count):
                ties = bool(rng.integers(2)); I1 = index(rng, n, ties); I2 = index(rng, n, ties); I1[0, 0] = I2[0, 0]
                if name == "machine 1 starts higher":
                    I1[0, 0] += 1
                F = rule(I1, I2, n, rng.random(n) * 3 if name == "time-dependent term" else None)
                k += 1; fy += check(F, n)[1] > 0; fx += check(swap(F), n)[1] > 0
            print(f"{name}, n = {n}: {k} random rules; rules where G falls in machine 1: {fx}, in machine 2: {fy}")


rng = np.random.default_rng(53)
closed_forms(rng)
falls(rng)
