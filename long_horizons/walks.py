"""The lead of machine 1 when it has far more data than there are pulls left (PROOF.md, Step 24). Prints, for equal
means, D_n / (1/s1 - 1/s2) at s1 = 10^5 and s2 = s1 + 1, and the limit formula kappa_n = E[rho (T + T' - n)^+] of the
proof in exact arithmetic. T is the first time a walk with steps 1 - p and -p is at or below 0 (below 0 at time n - 1),
or n, and rho is the walk at min(T, n - 1). A comparison only. Run: python walks.py (1 min)"""
from fractions import Fraction as F

from transitive import advantages


def kappa(p, n):
    walk, stopped = {F(0): F(1)}, {}
    for k in range(1, n):
        ahead = {}
        for z, chance in walk.items():
            for step, weight in ((1 - p, p), (-p, 1 - p)):
                y = z + step
                here, key = (stopped, (k, y)) if y < 0 or (y == 0 and k <= n - 2) else (ahead, y)
                here[key] = here.get(key, 0) + chance * weight
        walk = ahead
    stopped.update({(n, z): chance for z, chance in walk.items()})
    return sum(c1 * rho * c2 * max(t1 + t2 - n, 0) for (t1, rho), c1 in stopped.items() for (t2, _), c2 in stopped.items())


if __name__ == "__main__":
    s1, s2 = 1e5, 1e5 + 1
    print("   p    n   D_n / (1/s1 - 1/s2)    kappa_n")
    for p in (F(1, 10), F(3, 10), F(1, 2), F(7, 10), F(9, 10)):
        for n in (2, 5, 10, 20):
            lead = advantages(n, float(p) * s1, float(1 - p) * s1, float(p) * s2, float(1 - p) * s2)[0, 0, 0, 0]
            print(f"{float(p):4.1f} {n:4d} {lead / (1 / s1 - 1 / s2):21.4f} {float(kappa(p, n)):10.4f}", flush=True)
