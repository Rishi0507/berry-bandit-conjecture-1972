"""D_n(A,B) at long horizons: tetrahedral layers, reused buffers. Usage: a1 b1 a2 b2 n..."""
import sys
import numpy as np
from numba import njit


@njit(cache=True, inline="always")
def base(i1, j1, d):
    # index of (i1, j1, 0) in layer d: states i1+j1+i2 <= d
    o = 0
    for k in range(i1):
        m = d - k
        o += (m + 1) * (m + 2) // 2
    m = d - i1
    return o + j1 * (m + 1) - j1 * (j1 - 1) // 2


@njit(cache=True)
def D(n, a1, b1, a2, b2):
    size = (n + 1) * (n + 2) * (n + 3) // 6 + 1
    nxt = np.zeros(size)
    cur = np.zeros(size)
    for d in range(n - 1, -1, -1):
        o1 = 0  # running base for i1 in layer d
        p1 = 0  # same in layer d+1
        for i1 in range(d + 1):
            r1n = a1 + i1
            for j1 in range(d + 1 - i1):
                c = o1 + j1 * (d - i1 + 1) - j1 * (j1 - 1) // 2
                # layer d+1 bases
                e = p1 + j1 * (d + 1 - i1 + 1) - j1 * (j1 - 1) // 2          # (i1, j1, .)
                ej = p1 + (j1 + 1) * (d + 1 - i1 + 1) - (j1 + 1) * j1 // 2   # (i1, j1+1, .)
                ei = base(i1 + 1, j1, d + 1)                                   # (i1+1, j1, .)
                r1 = r1n / (a1 + b1 + i1 + j1)
                for i2 in range(d + 1 - i1 - j1):
                    j2 = d - i1 - j1 - i2
                    r2 = (a2 + i2) / (a2 + b2 + i2 + j2)
                    q1 = r1 * (1 + nxt[ei + i2]) + (1 - r1) * nxt[ej + i2]
                    q2 = r2 * (1 + nxt[e + i2 + 1]) + (1 - r2) * nxt[e + i2]
                    if d == 0:
                        return q1 - q2
                    cur[c + i2] = q1 if q1 > q2 else q2
            m = d - i1
            o1 += (m + 1) * (m + 2) // 2
            m2 = d + 1 - i1
            p1 += (m2 + 1) * (m2 + 2) // 2
        nxt, cur = cur, nxt
    return 0.0


if __name__ == "__main__":
    a1, b1, a2, b2 = map(float, sys.argv[1:5])
    for n in map(int, sys.argv[5:]):
        print(n, repr(D(n, a1, b1, a2, b2)), flush=True)
