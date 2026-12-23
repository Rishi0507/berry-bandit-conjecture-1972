"""Gaussian tie deltas: delta_h where D_h(Y, X) = 0, Y = arm 1 with precision t1 < t2.
Conjecture G: delta_h <= 0. Gaussian HM: delta_h nonincreasing in h."""
import sys
import numpy as np
from gauss import solve

t1, t2, H = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
fine = len(sys.argv) > 4
prev = None
for h in range(1, H + 1):
    kw = {}
    if fine:
        from math import sqrt
        kw["h"] = sqrt(1 / (t1 + h) - 1 / (t1 + h + 1)) / 15
    g, d = solve(h, t1, t2, delta0=None, **kw)
    i = np.where((d[:-1] < 0) & (d[1:] >= 0))[0]
    j = i[np.argmin(np.abs(g[i]))]
    root = g[j] - d[j] * (g[j + 1] - g[j]) / (d[j + 1] - d[j])
    flag = "" if prev is None or root <= prev + 1e-9 else "  RISE"
    print(f"h={h:3d} delta_h={root:+.6e} D_h(0)={np.interp(0, g, d):.4e}{flag}", flush=True)
    prev = root
