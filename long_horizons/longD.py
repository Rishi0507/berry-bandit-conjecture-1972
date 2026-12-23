"""D_n(A,B) for long horizons, numba, layered DP. Usage: a1 b1 a2 b2 n1 n2 ..."""
import sys
import numpy as np
from numba import njit


@njit(cache=True)
def D(n, a1, b1, a2, b2):
    # V at depth d, states (i1, j1, i2), j2 = d - i1 - j1 - i2; remaining m = n - d
    nxt = np.zeros((n + 2, n + 2, n + 2))
    for d in range(n - 1, -1, -1):
        cur = np.zeros((n + 2, n + 2, n + 2))
        for i1 in range(d + 1):
            for j1 in range(d + 1 - i1):
                r1 = (a1 + i1) / (a1 + b1 + i1 + j1)
                for i2 in range(d + 1 - i1 - j1):
                    j2 = d - i1 - j1 - i2
                    r2 = (a2 + i2) / (a2 + b2 + i2 + j2)
                    q1 = r1 * (1 + nxt[i1 + 1, j1, i2]) + (1 - r1) * nxt[i1, j1 + 1, i2]
                    q2 = r2 * (1 + nxt[i1, j1, i2 + 1]) + (1 - r2) * nxt[i1, j1, i2]
                    cur[i1, j1, i2] = q1 if q1 > q2 else q2
                    if d == 0:
                        return q1 - q2
        nxt = cur
    return 0.0


if __name__ == "__main__":
    a1, b1, a2, b2 = map(float, sys.argv[1:5])
    for n in map(int, sys.argv[5:]):
        print(n, D(n, a1, b1, a2, b2), flush=True)
