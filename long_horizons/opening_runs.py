"""PROOF.md Step 28, opening runs: G >= (r1 + r2 - n)^+, with r1 the pulls P1 makes on machine 1 before it first switches
and r2 the pulls P2 makes on machine 2. For the one-index class it counts, at every rule up to n = 6 and at random rules
for n = 7 to 9: stack pairs with G below that main term, rules with a positive excess G - (r1 + r2 - n)^+, falls of the
main term's Bernstein coefficients and of the excess's, and the excess's share of the total of beta. Then it prints one
case at n = 7: the stack pair with the fewest wins and a positive excess at one random rule, and both paths. Last, the
cycle lemma: at every stack pair with a positive excess, the comparisons the two paths make between different records
contain a cycle. Then the fresh-arm lemma: class rules without a break of fresh-arm transitivity have no excess, and a
map of the breaks for the optimal rule just past identical priors. Last, exact Bernstein coefficients of the lag and of
its main term by dynamic programs over states, checked against the enumeration at n = 8, and the size of the excess for
the optimal rule up to n = 28. About 50 s."""
from math import comb
import numpy as np
from numba import njit
from every_rule import every_rule, random_rule
from per_stack import rule, walk


@njit(cache=True)
def run(F, n, S, machine):
    r = 1; w = S & 1
    while r < n and ((F[w, r - w, 0, 0] == 1) if machine == 1 else (F[0, 0, w, r - w] == 2)):
        if r < n - 1:
            w += (S >> r) & 1
        r += 1
    return r


@njit(cache=True)
def parts(F, n):
    m = n - 1; N = 1 << m; S = np.zeros((m + 1, m + 1)); M = np.zeros((m + 1, m + 1)); C = np.zeros((m + 1, m + 1))
    below = 0; positive = 0
    for X in range(N):
        r1 = run(F, n, X, 1); a = 0
        for i in range(m):
            a += (X >> i) & 1
        for Y in range(N):
            r2 = run(F, n, Y, 2); b = 0
            for i in range(m):
                b += (Y >> i) & 1
            G = walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0]; main = max(0, r1 + r2 - n)
            below += G < main; positive += G > main
            S[a, b] += G; M[a, b] += main; C[a, b] += 1
    return S / C, M / C, below, positive


def least_step(B):
    return min(np.diff(B, axis=0).min(), np.diff(B, axis=1).min())


def tally(rules, n):
    k = below = positive = main_falls = excess_falls = 0; share = 0.0
    for F in rules:
        B, M, bl, ps = parts(F, n); k += 1; below += bl > 0; positive += ps > 0
        main_falls += least_step(M) < -1e-12; excess_falls += least_step(B - M) < -1e-12
        share = max(share, (B - M).sum() / B.sum())
    print(f"n = {n}: {k} rules; G below the main term at {below}; positive excess at {positive}; Bernstein falls of the "
          f"main term at {main_falls}, of the excess at {excess_falls}; largest excess share of beta {share:.3f}")


def trace(F, n, X, Y, start):
    m = n - 1; i = j = wx = wy = 0; out = []
    for t in range(n):
        c = start if t == 0 else F[wx, i - wx, wy, j - wy]
        S, k = (X, i) if c == 1 else (Y, j)
        out.append(f"{c}{'-' if k >= m else 'W' if (S >> k) & 1 else 'L'}")
        if c == 1:
            wx += (X >> i) & 1 if i < m else 0; i += 1
        else:
            wy += (Y >> j) & 1 if j < m else 0; j += 1
    return " ".join(out)


def example(rng, n):
    m = n - 1
    while True:
        F = random_rule(rng, n); best = None
        for X in range(1 << m):
            for Y in range(1 << m):
                G = walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0]; main = max(0, run(F, n, X, 1) + run(F, n, Y, 2) - n)
                key = bin(X).count("1") + bin(Y).count("1")
                if G > main and (best is None or key < best[0]):
                    best = (key, X, Y, G, main)
        if best:
            _, X, Y, G, main = best
            print(f"n = {n}: x = {format(X, f'0{m}b')[::-1]}, y = {format(Y, f'0{m}b')[::-1]}, G = {G}, main term = {main}")
            for start in (1, 2):
                print(f"   P{start}: {trace(F, n, X, Y, start)}")
            return


def comparisons(F, n, X, Y, start, E):
    """Add (r, s) to E for each node of the path with different records where it picks the machine holding r."""
    m = n - 1; i = j = wx = wy = 0
    for t in range(n):
        c = start if t == 0 else F[wx, i - wx, wy, j - wy]
        if t > 0 and (wx, i - wx) != (wy, j - wy):
            E.add(((wx, i - wx), (wy, j - wy)) if c == 1 else ((wy, j - wy), (wx, i - wx)))
        if c == 1:
            wx += (X >> i) & 1 if i < m else 0; i += 1
        else:
            wy += (Y >> j) & 1 if j < m else 0; j += 1


def has_cycle(E):
    g = {}
    for a, b in E:
        g.setdefault(a, []).append(b)
    state = {}
    def visit(u):
        state[u] = 1
        for w in g.get(u, []):
            if state.get(w) == 1 or (w not in state and visit(w)):
                return True
        state[u] = 2
        return False
    return any(u not in state and visit(u) for u in list(g))


def cycles(rules, n, label):
    m = n - 1; positive = with_cycle = 0
    for F in rules:
        for X in range(1 << m):
            for Y in range(1 << m):
                G = walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0]
                if G > max(0, run(F, n, X, 1) + run(F, n, Y, 2) - n):
                    E = set(); comparisons(F, n, X, Y, 1, E); comparisons(F, n, X, Y, 2, E)
                    positive += 1; with_cycle += has_cycle(E)
    print(f"cycle lemma, {label}: stack pairs with a positive excess {positive}, with a cycle of comparisons {with_cycle}")


for n in (3, 4, 5, 6):
    tally(every_rule(n), n)
rng = np.random.default_rng(59)
for n, count in ((7, 600), (8, 300), (9, 120)):
    tally((random_rule(rng, n) for _ in range(count)), n)
example(rng, 7)
cycles((random_rule(rng, 7) for _ in range(80)), 7, "80 random class rules at n = 7")
cycles((random_rule(rng, 8) for _ in range(25)), 8, "25 random class rules at n = 8")
c = 0.6726
cycles([rule(8, 0.2994, c - 1e-7 * c, c + 1e-7 * c, False)], 8, "the rule just past identical priors at n = 8, p = 0.2994, c = 0.6726")


def fresh_breaks(F, n):
    """Pairs of records (Y, R), |Y| + |R| <= n - 1, where Y beats the untried record at time |Y|, the untried record
    beats R at time |R|, and Y does not beat R at time |Y| + |R|: the breaks of fresh-arm transitivity (FT)."""
    recs = [(w, s - w) for s in range(1, n) for w in range(s + 1)]
    return [(Y, R) for Y in recs if F[Y + (0, 0)] == 1 for R in recs
            if sum(Y) + sum(R) <= n - 1 and F[R + (0, 0)] == 2 and F[Y + R] != 1]


def near(n, p, c, strict=False):
    return rule(n, p, c * (1 - 1e-7), c * (1 + 1e-7), strict)


k = clean = 0
for n, count in ((7, 400), (8, 150)):
    for _ in range(count):
        F = random_rule(rng, n)
        if not fresh_breaks(F, n):
            k += 1; clean += parts(F, n)[3] == 0
print(f"fresh-arm lemma, random class rules at n = 7 and 8: {k} with FT, of which {clean} have no excess")
for n in range(4, 15):
    hit = [p for p in np.linspace(0.02, 0.98, 49) for c in np.geomspace(0.02, 200, 14 if n <= 11 else 5) for strict in (False, True)
           if fresh_breaks(near(n, float(p), float(c), strict), n)]
    print(f"optimal rule, n = {n}, p from 0.02 to 0.98, c from 0.02 to 200: FT breaks at " +
          (f"{len(hit)} rules, p from {min(hit):.2f} to {max(hit):.2f}" if hit else "no rule"))
for n in (16, 20, 24, 28):
    top = max([p for p in np.linspace(0.30, 0.80, 26) for c in np.geomspace(0.02, 40, 9) if fresh_breaks(near(n, float(p), float(c)), n)], default=0)
    half = sum(bool(fresh_breaks(near(n, 0.5, float(c)), n)) for c in np.geomspace(0.02, 60, 25))
    print(f"optimal rule, n = {n}: largest p with an FT break {top:.2f} (p from 0.3 to 0.8, c from 0.02 to 40); at p = 1/2, {half} of 25 values of c")
Y, R = min(fresh_breaks(near(18, 0.6, 0.894), 18), key=lambda yr: sum(yr[0]) + sum(yr[1]))
mean = lambda r: (0.6 * 0.894 + r[0]) / (0.894 + sum(r))
print(f"n = 18, p = 0.6, c = 0.894: shortest break Y = {Y}, R = {R} (wins, losses), means {mean(Y):.4f} and {mean(R):.4f}")


def hyper(m):
    """H[i, w, a]: chance that the first i of m results hold w wins, given a wins in all."""
    H = np.zeros((m + 1, m + 1, m + 1))
    for i in range(m + 1):
        for w in range(i + 1):
            for a in range(w, m - i + w + 1):
                H[i, w, a] = comb(i, w) * comb(m - i, a - w) / comb(m, a)
    return H


def beta_dp(F, n, H):
    """The exact formula for beta: 1 + sum over states of H_a H_b (rho_P1 - rho_P2) [F = 1], with the reach counts
    of each path's prefix pairs found state by state."""
    m = n - 1; C = np.zeros((m + 1, m + 1, m + 1, m + 1))
    for start, sign in ((1, 1), (2, -1)):
        N = {((r, 1 - r, 0, 0) if start == 1 else (0, 0, r, 1 - r)): 1.0 for r in (0, 1)}
        for t in range(1, n):
            for (w1, l1, w2, l2), k in [kv for kv in N.items() if sum(kv[0]) == t]:
                c = F[w1, l1, w2, l2]
                if c == 1:
                    C[w1 + l1, w1, w2 + l2, w2] += sign * k / (comb(w1 + l1, w1) * comb(w2 + l2, w2))
                if t <= n - 2:
                    for d in (0, 1):
                        s = (w1 + d, l1 + 1 - d, w2, l2) if c == 1 else (w1, l1, w2 + d, l2 + 1 - d)
                        N[s] = N.get(s, 0.0) + k
    return 1 + np.einsum("iwjv,iwa,jvb->ab", C, H, H)


def runs_dp(F, n, machine):
    """d[a, r]: chance that the opening run on the machine is r, given a wins in its stack."""
    m = n - 1; d = np.zeros((m + 1, n + 1)); cnt = {0: 1, 1: 1}
    for i in range(1, n):
        nxt = {}
        for w, k in cnt.items():
            stay = F[w, i - w, 0, 0] == 1 if machine == 1 else F[0, 0, w, i - w] == 2
            if not stay:
                for a in range(w, m - i + w + 1):
                    d[a, i] += k * comb(m - i, a - w) / comb(m, a)
            elif i == n - 1:
                d[w, n] += k / comb(m, w)
            else:
                for b in (0, 1):
                    nxt[w + b] = nxt.get(w + b, 0) + k
        cnt = nxt
    return d


def main_dp(F, n):
    r = np.arange(n + 1)
    return runs_dp(F, n, 1) @ np.maximum(0, r[:, None] + r[None, :] - n) @ runs_dp(F, n, 2).T


H = hyper(7); err = 0.0
for p, c in ((0.2994, 0.6726), (0.5, 1.3), (0.25, 0.3)):
    F = near(8, p, c); B, M, _, _ = parts(F, 8)
    err = max(err, abs(beta_dp(F, 8, H) - B).max(), abs(main_dp(F, 8) - M).max())
print(f"dynamic programs against the enumeration at n = 8, three priors: largest difference {err:.0e}")
for n in (12, 20, 28):
    H = hyper(n - 1)
    for p in (0.12, 0.2, 0.5, 0.7):
        ratio = share = 0.0; least = np.inf
        for c in np.geomspace(0.05, 20, 5) if p != 0.12 or n < 28 else (0.112, ):
            F = near(n, p, float(c)); B = beta_dp(F, n, H); M = main_dp(F, n); E = B - M
            for ax in (0, 1):
                dB, dM, dE = np.diff(B, axis=ax), np.diff(M, axis=ax), np.diff(E, axis=ax)
                least = min(least, dB.min(), dM.min()); fall = dE < -1e-12
                if fall.any():
                    ratio = max(ratio, (-dE[fall] / np.maximum(dM[fall], 1e-300)).max())
            share = max(share, E.sum() / B.sum())
        cs = "c = 0.112" if p == 0.12 and n == 28 else "five c from 0.05 to 20"
        print(f"optimal rule (ties to machine 1), n = {n}, p = {p}, {cs}: least step of beta and of the main term {least:.0e}; "
              f"largest fall of the excess over the main term's rise at that step {ratio:.3f}; largest excess share {share:.3f}")
