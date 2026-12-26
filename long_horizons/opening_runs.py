"""PROOF.md Step 28, opening runs: G >= (r1 + r2 - n)^+, with r1 the pulls P1 makes on machine 1 before it first switches
and r2 the pulls P2 makes on machine 2. For the one-index class it counts, at every rule up to n = 6 and at random rules
for n = 7 to 9: stack pairs with G below that main term, rules with a positive excess G - (r1 + r2 - n)^+, falls of the
main term's Bernstein coefficients and of the excess's, and the excess's share of the total of beta. Then it prints one
case at n = 7: the stack pair with the fewest wins and a positive excess at one random rule, and both paths. Last, the
cycle lemma: at every stack pair with a positive excess, the comparisons the two paths make between different records
contain a cycle. Then the fresh-arm lemma: class rules without a break of fresh-arm transitivity have no excess, and a
map of the breaks for the optimal rule just past identical priors. About 35 s."""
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
