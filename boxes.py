"""Exact proof of the bad-branch conditions of PROOF.md Step 7 at horizon n. Run: python boxes.py [n ...]

Lemma F, unrolled from K_n, needs D_h(A + d, B + e) >= 0 for 2 <= h <= n - 2, good offsets c and d,
e = c- bad, and |c| + |d| <= n - 1 - h. Equal means p, A = Beta(pa, (1 - p) a), B = Beta(pb, (1 - p) b),
b = a + t with t >= 0. A shape (h, c, d) needs p in (k_c / |e|, min(k_c / |c|, k_d / |d|)], k / 0 read as 1.
  conjecture: if t >= |d| - |e|, A + d has no more data than B + e, and the conjecture at horizon h < n
              covers it. So t runs over [0, |d| - |e|], and shapes with |d| <= |e| need nothing more.
  Berry:      machine 1's posterior mean is at least machine 2's after any common data of size <= h - 1
              (Berry and Fristedt 1985, Corollary 4.3.7). Each comparison, cross-multiplied, is a
              polynomial g in (p, a, t) that is affine in each variable, so if g >= 0 at a box's 8 corners
              it holds on the box. Past a_max, g > 0 for every p and t in range.
  corner:     D_h at the box's worst corner is >= 0, in exact rationals. D_h rises with machine 1's alpha
              and machine 2's beta, and falls with the other two (Berry and Fristedt 1985, Theorem 4.3.6),
              so the corner value is a lower bound on the box.
A box that neither rule proves is split in 8, down to a depth limit. A box still unproven there is open.
"""
import random
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def exact_advantage(h, a1, b1, a2, b2):
    """D_h = Q1 - Q2 for Beta(a1, b1) against Beta(a2, b2), in exact rationals."""

    @lru_cache(maxsize=None)
    def values(n, k1, j1, k2, j2):
        x, y = (a1 + k1) / (a1 + b1 + k1 + j1), (a2 + k2) / (a2 + b2 + k2 + j2)
        v = lambda *state: max(values(n - 1, *state)) if n > 1 else 0
        return (x * (1 + v(k1 + 1, j1, k2, j2)) + (1 - x) * v(k1, j1 + 1, k2, j2),
                y * (1 + v(k1, j1, k2 + 1, j2)) + (1 - y) * v(k1, j1, k2, j2 + 1))

    q1, q2 = values(h, 0, 0, 0, 0)
    return q1 - q2


def shapes(n):
    """(h, c, d, e, lo, hi) for each bad-branch condition at horizon n with h >= 2 (D_1 is the mean gap)."""
    offsets = [(k, j) for k in range(n - 2) for j in range(n - 2 - k)]
    for h in range(2, n - 1):
        for c, d in product(offsets, repeat=2):
            if sum(c) + sum(d) <= n - 1 - h:
                e = (c[0], c[1] + 1)
                lo = F(c[0], sum(e))
                hi = min(F(k, k + j) if k + j else F(1) for k, j in (c, d))
                if hi > lo:
                    yield h, c, d, e, lo, hi


def corner(h, d, e, box):
    """D_h(A + d, B + e) at the worst corner of a box ((p0, p1), (a0, a1), (t0, t1))."""
    (p0, p1), (a0, a1), (t0, t1) = box
    return exact_advantage(h, p0 * a0 + d[0], (1 - p0) * a1 + d[1], p1 * (a1 + t1) + e[0], (1 - p1) * (a0 + t0) + e[1])


def prove_shape(h, d, e, lo, hi, depth_limit=12):
    """Box counts for D_h(A + d, B + e) >= 0 over p in [lo, hi], a > 0 and t >= 0, with the open boxes."""
    (kd, jd), (ke, je) = d, e
    nd, ne = kd + jd, ke + je
    result = {"boxes": 0, "Berry": 0, "corner": 0, "open": [], "smallest": None}
    if nd <= ne:
        return result
    t_max = F(nd - ne)
    data = [(s, f) for s in range(h) for f in range(h - s)]

    def g(p, a, t, s, f):
        return p * a * (ne - nd) - p * t * (nd + s + f) + (kd + s) * (a + t + ne + s + f) - (ke + s) * (a + nd + s + f)

    slope = min(kd - ke - p * (nd - ne) for p in (lo, hi))  # g = slope(p) a + g(p, 0, t, s, f)
    assert slope > 0
    a_max = max([-g(p, 0, t, s, f) for p in (lo, hi) for t in (0, t_max) for s, f in data] + [0]) / slope + 1

    def check(box, depth):
        result["boxes"] += 1
        if all(g(p, a, t, s, f) >= 0 for p, a, t in product(*box) for s, f in data):
            result["Berry"] += 1
            return
        v = corner(h, d, e, box)
        if v >= 0:
            result["corner"] += 1
            result["smallest"] = v if result["smallest"] is None else min(result["smallest"], v)
        elif depth == depth_limit:
            result["open"].append(box)
        else:
            for part in product(*[((u, (u + w) / 2), ((u + w) / 2, w)) for u, w in box]):
                check(part, depth + 1)

    check(((lo, hi), (F(0), a_max), (F(0), t_max)), 0)
    result["a_max"] = a_max
    return result


def prove(n):
    """Prove every bad-branch condition at horizon n. Prints the shapes that needed corner values."""
    print(f"n = {n}, shapes that needed corner values:")
    total = boxes = still_open = 0
    for h, c, d, e, lo, hi in shapes(n):
        r = prove_shape(h, d, e, lo, hi)
        total, boxes, still_open = total + 1, boxes + r["boxes"], still_open + len(r["open"])
        if r["corner"] or r["open"]:
            print(f"  h {h}  c {c}  d {d}  p in ({lo}, {hi}]  a_max {float(r['a_max']):4.1f}  boxes {r['boxes']:5d}  "
                  f"Berry {r['Berry']:5d}  corner {r['corner']:5d}  open {len(r['open'])}  "
                  f"smallest corner value {float(r['smallest'] or 0):.2e}")
    print(f"n = {n}: {total} shapes, {boxes} boxes, {still_open} open")


def control():
    """The condition that fails at n = 12 (PROOF.md Step 7) must leave open the boxes around its negative value."""
    from invariants import route_limit

    p, a, b = F(1249, 10000), F(3256, 1000), F(4188, 1000)
    assert exact_advantage(3, p * a + 1, (1 - p) * a + 7, p * b, (1 - p) * b + 1) == route_limit() < 0
    r = prove_shape(3, (1, 7), (0, 1), F(0), F(1, 8), depth_limit=5)
    hit = any(p0 <= p <= p1 and a0 <= a <= a1 and t0 <= b - a <= t1 for (p0, p1), (a0, a1), (t0, t1) in r["open"])
    print(f"control, D_3(A + (1, 7), B-) at n = 12, depth 5: {r['boxes']} boxes, {len(r['open'])} open, "
          f"open around the exact negative value: {hit}")


def corner_test(count, seed):
    """Random boxes inside n = 8 shapes: how often D_h at a random point of the box is below its corner value."""
    rng = random.Random(seed)
    cases = [s for s in shapes(8) if sum(s[2]) > sum(s[3])]
    below = 0
    for _ in range(count):
        h, c, d, e, lo, hi = rng.choice(cases)
        box = [sorted(lo + (hi - lo) * F(rng.randint(1, 63), 64) for _ in range(2)),
               sorted(F(rng.randint(1, 640), 64) for _ in range(2)),
               sorted(F(rng.randint(0, 64 * (sum(d) - sum(e))), 64) for _ in range(2))]
        p, a, t = (u + (w - u) * F(rng.randint(0, 16), 16) for u, w in box)
        value = exact_advantage(h, p * a + d[0], (1 - p) * a + d[1], p * (a + t) + e[0], (1 - p) * (a + t) + e[1])
        below += value < corner(h, d, e, box)
    return below


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or ["8"]):
        prove(n)
    control()
    print(f"corner test, 300 random boxes in n = 8 shapes: point below its corner value {corner_test(300, 17)} times")
