"""Gaussian Lemma S: for delta >= 0, max(D_n(delta; t1, t2), 0) nondecreasing in t2.
Also conjecture G: D_n(delta >= 0; t1, t2 >= t1) >= 0."""
import sys
import numpy as np
from gauss import solve

rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
falls = conj = 0
for k in range(N):
    n = int(rng.integers(3, 13)); t1 = 0.3 + rng.exponential(2)
    t2s = t1 * np.exp(np.linspace(-1.0, 1.5, 11))
    L = 10 / np.sqrt(min(t2s[0], t1))
    h = np.sqrt(1 / (max(t2s[-1], t1) + n) - 1 / (max(t2s[-1], t1) + n + 1)) / 6
    curves = []
    for t2 in t2s:
        g, d = solve(n, t1, t2, delta0=None, L=L, h=h)
        curves.append(d)
    C = np.array(curves)  # rows t2
    pos = g >= 0
    M = np.maximum(C[:, pos], 0)
    drop = (M[:-1] - M[1:]).max()
    tol = 2e-4 * np.abs(C).max()
    if drop > tol:
        falls += 1
        r, c = np.unravel_index(np.argmax(M[:-1] - M[1:]), M[:-1].shape)
        print(f"S fall n={n} t1={t1:.3f} t2 {t2s[r]:.3f}->{t2s[r+1]:.3f} delta={g[pos][c]:.3f} drop={drop:.2e} tol={tol:.1e}")
    ge = t2s >= t1
    if (C[ge][:, pos].min()) < -tol:
        conj += 1
        print(f"G fail n={n} t1={t1:.3f} min={C[ge][:, pos].min():.2e}")
print(f"Lemma S falls {falls} of {N}; conjecture G fails {conj} of {N}")
