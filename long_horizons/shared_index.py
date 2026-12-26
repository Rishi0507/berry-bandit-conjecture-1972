"""PROOF.md Step 28: the per-x form for rules with one index for both machines. Every rule here is antisymmetric where
the two records differ and monotone in wins at fixed record size; each rule sends every pair of equal records to one
machine. stair draws a random staircase for each pair of record sizes {a, t - a} (more wins wins at a = t - a); bonus
compares posterior mean + beta_t * bonus(size). SWW: a win keeps the machine. C2: a loss on the machine not chosen
keeps the choice. The script counts per-x breaks (per_stack.check) by class, then checks SWW and C2 on optimal
identical-prior rules (decisions of v = 1e-7 c), at every state and at reachable pairs of states. Where C2 fails, a
2-SAT solve asks whether the decisions at unreachable states can be changed so that the rule is antisymmetric where the
records differ, monotone in wins, SWW and C2 at every state; the paths, and so G, see only reachable states. About 80 s."""
import numpy as np
from per_stack import check, rule


def stair(rng, n, fill):
    F = np.ones((n + 1,) * 4, np.int8)
    for t in range(1, n):
        for a in range(t + 1):
            b = t - a
            if a < b:
                tau = np.sort(rng.integers(0, a + 2, b + 1))
                for w2 in range(b + 1):
                    for w1 in range(a + 1):
                        one = w1 >= tau[w2]
                        F[w1, a - w1, w2, b - w2] = 1 if one else 2
                        F[w2, b - w2, w1, a - w1] = 2 if one else 1
            elif a == b:
                for w1 in range(a + 1):
                    for w2 in range(a + 1):
                        F[w1, a - w1, w2, a - w2] = 1 if w1 > w2 else 2 if w1 < w2 else fill
    return F


def bonus(rng, n, fill):
    p = rng.uniform(0.05, 0.95); c = 10 ** rng.uniform(-0.5, 2); beta = rng.uniform(0, 0.5, n) * rng.random()
    bon = np.sort(rng.random(n + 1))[::-1] if rng.random() < 0.5 else rng.random(n + 1)
    F = np.ones((n + 1,) * 4, np.int8)
    for t in range(1, n):
        for a in range(t + 1):
            b = t - a
            for w1 in range(a + 1):
                for w2 in range(b + 1):
                    i1 = (p * c + w1) / (c + a) + beta[t] * bon[a]; i2 = (p * c + w2) / (c + b) + beta[t] * bon[b]
                    F[w1, a - w1, w2, b - w2] = fill if (a == b and w1 == w2) else 1 if i1 > i2 else 2
    return F


def reachable(F, n):
    R = {(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)}; front = list(R)
    while front:
        s = front.pop()
        if sum(s) < n - 1:
            i = 0 if F[s] == 1 else 2
            for z in ((s[:i] + (s[i] + 1,) + s[i + 1:]), (s[:i + 1] + (s[i + 1] + 1,) + s[i + 2:])):
                if z not in R:
                    R.add(z); front.append(z)
    return R


def props(F, n, reach_only=False):
    """(SWW, C2), checked at every state with t <= n - 2, or at reachable states and pairs only."""
    R = reachable(F, n) if reach_only else None
    states = R if reach_only else [s for s in np.ndindex(*F.shape) if 1 <= sum(s) <= n - 2]
    sww = c2 = True
    for s in states:
        if sum(s) > n - 2:
            continue
        f = F[s]; i = 0 if f == 1 else 2; o = 3 if f == 1 else 1
        w = s[:i] + (s[i] + 1,) + s[i + 1:]; z = s[:o] + (s[o] + 1,) + s[o + 1:]
        sww &= F[w] == f
        c2 &= F[z] == f or (reach_only and z not in R)
    return bool(sww), bool(c2)


def classes(rng, count, reach_only, free=False):
    """free: a random machine at each pair of equal records."""
    res = {}
    while sum(v[0] for v in res.values()) < count:
        n = int(rng.integers(4, 10)); fill = int(rng.integers(1, 3))
        F = (stair if rng.random() < 0.3 else bonus)(rng, n, fill)
        if free:
            for z in np.ndindex(*F.shape):
                if z[:2] == z[2:] and 1 <= sum(z) <= n - 1:
                    F[z] = rng.integers(1, 3)
        sww, c2 = props(F, n, reach_only)
        if sww:
            tot, bad = res.get(c2, (0, 0)); res[c2] = (tot + 1, bad + (check(F, n)[2] > 0))
    return res


def clauses(n):
    """States, and implications between literals (s, True) = machine 1 at s, (s, False) = machine 2."""
    S = [s for s in np.ndindex(*(n + 1,) * 4) if 1 <= sum(s) <= n - 1]; imp = []
    up = lambda s, i: s[:i] + (s[i] + 1,) + s[i + 1:]
    def add(a, b):
        imp.append((a, b)); imp.append(((b[0], not b[1]), (a[0], not a[1])))
    for s in S:
        if sum(s) <= n - 2:
            add((s, True), (up(s, 0), True)); add((s, False), (up(s, 2), False))      # SWW
            add((s, True), (up(s, 3), True)); add((s, False), (up(s, 1), False))      # C2
        if s[1] >= 1:
            add((s, True), ((s[0] + 1, s[1] - 1, s[2], s[3]), True))                   # monotone in machine 1's wins
        if s[2] >= 1:
            add((s, True), ((s[0], s[1], s[2] - 1, s[3] + 1), True))                   # and in machine 2's
        if s[2:] + s[:2] != s:
            add((s, True), (s[2:] + s[:2], False)); add((s, False), (s[2:] + s[:2], True))  # antisymmetry
    return S, imp


def sat(S, imp, fixed):
    """2-SAT by strongly connected components (Kosaraju); each fixed literal l enters as the clause l or l."""
    lits = [(s, b) for s in S for b in (True, False)]; idx = {l: i for i, l in enumerate(lits)}
    g = [[] for _ in lits]; gr = [[] for _ in lits]
    for a, b in imp + [((l[0], not l[1]), l) for l in fixed]:
        g[idx[a]].append(idx[b]); gr[idx[b]].append(idx[a])
    order = []; seen = [False] * len(lits)
    for r in range(len(lits)):
        if not seen[r]:
            stack = [(r, 0)]; seen[r] = True
            while stack:
                v, k = stack.pop()
                if k < len(g[v]):
                    stack.append((v, k + 1)); w = g[v][k]
                    if not seen[w]:
                        seen[w] = True; stack.append((w, 0))
                else:
                    order.append(v)
    comp = [-1] * len(lits); c = 0
    for r in reversed(order):
        if comp[r] < 0:
            stack = [r]; comp[r] = c
            while stack:
                v = stack.pop()
                for w in gr[v]:
                    if comp[w] < 0:
                        comp[w] = c; stack.append(w)
            c += 1
    return all(comp[idx[(s, True)]] != comp[idx[(s, False)]] for s in S)


def optimal(rng, count):
    """Counts: SWW fails, C2 fails at some state, at a reachable pair; among the C2 failures, a tie between different
    records at a reachable pair (same machine at (r1, r2) and (r2, r1)), and repairs at unreachable states."""
    out = [0, 0, 0, 0, 0]; cache = {}
    for _ in range(count):
        n = int(rng.integers(4, 11)); p = 0.5 if rng.random() < 0.3 else float(rng.uniform(0.03, 0.97))
        c = 10 ** rng.uniform(-0.5, 2.3); F = rule(n, p, c * (1 - 1e-7), c * (1 + 1e-7), bool(rng.integers(2)))
        sww, c2 = props(F, n); _, c2r = props(F, n, True)
        out[0] += not sww; out[1] += not c2; out[2] += not c2r
        if not c2:
            R = reachable(F, n)
            if any(z[2:] + z[:2] != z and z[2:] + z[:2] in R and F[z[2:] + z[:2]] == F[z] for z in R):
                out[3] += 1
            else:
                S, imp = cache.setdefault(n, clauses(n))
                out[4] += sat(S, imp, [(z, bool(F[z] == 1)) for z in R])
    return out


if __name__ == "__main__":
    for reach_only in (False, True):
        res = classes(np.random.default_rng(1 + reach_only), 1500, reach_only)
        where = "at reachable states only" if reach_only else "at every state"
        print(f"shared-index rules with SWW {where}, n 4-9: with C2 {res.get(True, (0, 0))[0]} rules, per-x breaks at "
              f"{res.get(True, (0, 0))[1]}; without C2 {res.get(False, (0, 0))[0]} rules, per-x breaks at {res.get(False, (0, 0))[1]}")
    res = classes(np.random.default_rng(4), 400, False, True)
    print(f"the same with a random machine at each pair of equal records: with C2 {res.get(True, (0, 0))[0]} rules, per-x "
          f"breaks at {res.get(True, (0, 0))[1]}; without C2 {res.get(False, (0, 0))[0]} rules, per-x breaks at {res.get(False, (0, 0))[1]}")
    sww, c2, c2r, tie, fixed = optimal(np.random.default_rng(3), 5000)
    print(f"optimal identical-prior rules, 5000, n 4-10, both tie rules: SWW fails at {sww}; C2 fails at some state at {c2}, "
          f"at a reachable pair at {c2r}; of the {c2}, {tie} tie two different records at a reachable pair, and {fixed} of the "
          f"other {c2 - tie} can be changed at unreachable states into rules with one index, SWW and C2")
