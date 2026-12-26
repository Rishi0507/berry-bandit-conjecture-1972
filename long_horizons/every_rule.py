"""PROOF.md Step 28: every rule of the one-index class at small n. The class: antisymmetric where the two records differ,
monotone in wins at fixed record size, SWW and C2 at every state with 1 <= t <= n - 2, free at equal records (the
implications of shared_index.clauses). The script lists all of them by depth-first search with propagation along the
implications, and counts per-x breaks and pathwise falls of G (per_stack.check). About 10 s."""
import numpy as np
from per_stack import check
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


if __name__ == "__main__":
    for n in range(3, 7):
        cnt = px = pw = first = 0
        for F in every_rule(n):
            r = check(F, n); cnt += 1; px += r[2] > 0; pw += r[1] > 0; first += F[1, 0, 0, 0] == 1 and F[0, 1, 0, 0] == 2
        print(f"n = {n}: {cnt} rules in the class; per-x breaks at {px}, pathwise falls at {pw}; "
              f"stay after a first win and switch after a first loss at {first}")
