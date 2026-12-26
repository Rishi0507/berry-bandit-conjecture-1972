"""PROOF.md Step 28: every rule of the one-index class at small n. The class: antisymmetric where the two records differ,
monotone in wins at fixed record size, SWW and C2 at every state with 1 <= t <= n - 2, free at equal records (the
implications of shared_index.clauses). The script lists all of them by depth-first search with propagation along the
implications, and counts per-x breaks and pathwise falls of G (per_stack.check). Then it draws random rules of the class
at n = 10 (random state order and values, first complete rule) and recounts the first per-x break directly. For every
rule it also checks the Bernstein coefficients of the lag, beta[a, b] = mean G over x with a wins and y with b wins, for a
fall in a or in b. About 40 s."""
import sys
import numpy as np
from numba import njit
from per_stack import check, walk
from shared_index import clauses


def every_rule(n):
    S, imp = clauses(n); nxt = {}
    for a, b in imp:
        nxt.setdefault(a, []).append(b)
    val = {}
    def assign(lit, trail):
        stack = [lit]
        while stack:
            s, b = stack.pop()
            if s in val:
                if val[s] != b:
                    return False
                continue
            val[s] = b; trail.append(s); stack.extend(nxt.get((s, b), []))
        return True
    def rec(i):
        while i < len(S) and S[i] in val:
            i += 1
        if i == len(S):
            F = np.ones((n + 1,) * 4, np.int8)
            for s, b in val.items():
                F[s] = 1 if b else 2
            yield F; return
        for b in (True, False):
            trail = []
            if assign((S[i], b), trail):
                yield from rec(i + 1)
            for s in trail:
                del val[s]
    yield from rec(0)


def random_rule(rng, n):
    S, imp = clauses(n); nxt = {}
    for a, b in imp:
        nxt.setdefault(a, []).append(b)
    val = {}; order = [S[i] for i in rng.permutation(len(S))]
    def assign(lit, trail):
        stack = [lit]
        while stack:
            s, b = stack.pop()
            if s in val:
                if val[s] != b:
                    return False
                continue
            val[s] = b; trail.append(s); stack.extend(nxt.get((s, b), []))
        return True
    def rec(i):
        while i < len(order) and order[i] in val:
            i += 1
        if i == len(order):
            return True
        first = bool(rng.integers(2))
        for b in (first, not first):
            trail = []
            if assign((order[i], b), trail) and rec(i + 1):
                return True
            for s in trail:
                del val[s]
        return False
    rec(0); F = np.ones((n + 1,) * 4, np.int8)
    for s, b in val.items():
        F[s] = 1 if b else 2
    return F


@njit(cache=True)
def bernstein(F, n):
    m = n - 1; N = 1 << m; S = np.zeros((m + 1, m + 1)); C = np.zeros((m + 1, m + 1))
    for X in range(N):
        for Y in range(N):
            a = 0; b = 0
            for i in range(m):
                a += (X >> i) & 1; b += (Y >> i) & 1
            S[a, b] += walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0]; C[a, b] += 1
    return S / C


def falls(F, n):
    B = bernstein(F, n)
    return min(np.diff(B, axis=0).min(), np.diff(B, axis=1).min()) < -1e-12


def least_step(F, n):
    """Least M(x, b + 1) - M(x, b) over x and b, counted directly from the two paths."""
    m = n - 1; N = 1 << m; nb = np.array([bin(Y).count("1") for Y in range(N)]); worst = 0.0
    for X in range(N):
        G = np.array([walk(F, n, X, Y, 1)[0] - walk(F, n, X, Y, 2)[0] for Y in range(N)])
        worst = min(worst, np.diff([G[nb == b].mean() for b in range(m + 1)]).min())
    return worst


if __name__ == "__main__":
    for n in range(3, 7):
        cnt = px = pw = first = bf = 0
        for F in every_rule(n):
            r = check(F, n); cnt += 1; px += r[2] > 0; pw += r[1] > 0; first += F[1, 0, 0, 0] == 1 and F[0, 1, 0, 0] == 2
            bf += falls(F, n)
        print(f"n = {n}: {cnt} rules in the class; per-x breaks at {px}, pathwise falls at {pw}; "
              f"stay after a first win and switch after a first loss at {first}; Bernstein falls at {bf}")
    sys.setrecursionlimit(10000); rng = np.random.default_rng(11); px = bf = 0; step = None
    for k in range(200):
        F = random_rule(rng, 10); bf += falls(F, 10)
        if check(F, 10)[2] > 0:
            px += 1; step = least_step(F, 10) if step is None else step
    print(f"n = 10: 200 random rules of the class, per-x breaks at {px}; first break, direct recount: least step of M(x, b) {step:.4f}; "
          f"Bernstein falls at {bf}")
