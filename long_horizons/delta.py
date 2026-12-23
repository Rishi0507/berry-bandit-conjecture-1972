"""Delta(u) = Q^pi(A, B_u) - Q^{swap pi}(A, B_u), pi fixed from (A, B_t). Need Delta(t) <= 0."""
import sys
import numpy as np
from swap import make_policy


def ev(n, act, P1, P2):
    layer = {(0, 0, 0, 0): 1.0}
    tot = 0.0
    for m in range(n, 0, -1):
        nxt = {}
        for (i1, j1, i2, j2), w in layer.items():
            if act(m, i1, j1, i2, j2) == 1:
                r = (P1[0] + i1) / (P1[0] + P1[1] + i1 + j1); win, lose = (i1+1, j1, i2, j2), (i1, j1+1, i2, j2)
            else:
                r = (P2[0] + i2) / (P2[0] + P2[1] + i2 + j2); win, lose = (i1, j1, i2+1, j2), (i1, j1, i2, j2+1)
            tot += w * r
            nxt[win] = nxt.get(win, 0) + w * r
            nxt[lose] = nxt.get(lose, 0) + w * (1 - r)
        layer = nxt
    return tot


rng = np.random.default_rng(int(sys.argv[1]))
N = int(sys.argv[2])
bad = mono_bad = 0
worst = 1.0
for k in range(N):
    n = int(rng.integers(3, 14)); p = rng.uniform(0.03, 0.97)
    s1 = 0.2 + rng.exponential(3); t = s1 + rng.exponential(2)
    A = (p*s1, (1-p)*s1)
    act, D = make_policy(n, *A, p*t, (1-p)*t)
    us = np.linspace(s1, t, 6)
    dl = [ev(n, act, A, (p*u, (1-p)*u)) - ev(n, act, (p*u, (1-p)*u), A) for u in us]
    dl = np.array(dl)
    if dl[-1] > 1e-12:
        bad += 1
        if bad <= 10: print(f"Delta>0 n={n} p={p:.3f} s1={s1:.3f} t={t:.3f} D={D:.3e} Delta={dl[-1]:.3e}")
    if np.any(np.diff(dl) > 1e-12): mono_bad += 1
    worst = min(worst, -dl[-1] / max(D, 1e-300)) if D > 0 else worst
print(f"{bad} of {N} with Delta(t) > 0; {mono_bad} not monotone on [s1,t]; min (-Delta/D) {worst:.3f}")
