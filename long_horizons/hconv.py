"""H(y) = r_pi2(y) - r_pi1(y), pi_i optimal in Pi_i at (A, B_s); r(y) = E_{x~A} R(x, y).
Lemma S at s follows (locally) if H is convex on [0,1] where D > 0."""
import sys
import numpy as np
from functools import lru_cache
from swap import evaluate


def policies(n, a1, b1, a2, b2):
    @lru_cache(maxsize=None)
    def V(m, i1, j1, i2, j2):
        return 0.0 if m == 0 else max(Q(m, i1, j1, i2, j2, 1), Q(m, i1, j1, i2, j2, 2))
    @lru_cache(maxsize=None)
    def Q(m, i1, j1, i2, j2, arm):
        if arm == 1:
            r = (a1+i1)/(a1+b1+i1+j1); return r*(1+V(m-1, i1+1, j1, i2, j2)) + (1-r)*V(m-1, i1, j1+1, i2, j2)
        r = (a2+i2)/(a2+b2+i2+j2); return r*(1+V(m-1, i1, j1, i2+1, j2)) + (1-r)*V(m-1, i1, j1, i2, j2+1)
    def mk(first):
        def act(m, i1, j1, i2, j2):
            if m == n and i1+j1+i2+j2 == 0: return first
            return 1 if Q(m, i1, j1, i2, j2, 1) > Q(m, i1, j1, i2, j2, 2) else 2
        return act
    return mk(1), mk(2), Q(n, 0, 0, 0, 0, 1) - Q(n, 0, 0, 0, 0, 2)


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
    ys = np.linspace(0, 1, 401); h = ys[1]-ys[0]
    cnt = bad = 0; worst = 0
    for k in range(N):
        n = int(rng.integers(3, 14)); p = rng.uniform(0.03, 0.97)
        q = p * np.exp(rng.normal(0, 0.25)); q = min(q, 0.98)
        s1 = 0.2 + rng.exponential(3); s = 0.2 + rng.exponential(5)
        A = (p*s1, (1-p)*s1)
        act1, act2, D = policies(n, *A, q*s, (1-q)*s)
        if D <= 1e-9: continue
        cnt += 1
        H = evaluate(n, act2, *A, ys, 1) - evaluate(n, act1, *A, ys, 1)
        sec = (H[2:]-2*H[1:-1]+H[:-2])/h**2
        mn = sec.min()
        if mn < -1e-7:
            bad += 1
            if bad <= 8: print(f"n={n} p={p:.3f} q={q:.3f} s1={s1:.3f} s={s:.3f} D={D:.2e} min H''={mn:.3e} at y={ys[1+sec.argmin()]:.3f} max H''={sec.max():.3e}")
        worst = min(worst, mn)
    print(f"D>0 cases {cnt}; H nonconvex {bad}; worst H'' {worst:.3e}")
