"""Computer proof of the bad-branch conditions of PROOF.md Step 7 at horizon n. Run: python boxes.py [n ...]

Lemma F, unrolled from K_n, needs D_h(A + d, B + e) >= 0 for 2 <= h <= n - 2, good offsets c and d,
e = c- bad, and |c| + |d| <= n - 1 - h. Equal means p, A = Beta(pa, (1 - p) a), B = Beta(pb, (1 - p) b),
b = a + t with t >= 0. A shape (h, c, d) needs p in (k_c / |e|, min(k_c / |c|, k_d / |d|)], k / 0 read as 1.
  conjecture: if t >= |d| - |e|, A + d has no more data than B + e, and the conjecture at horizon h < n
              covers it. So t runs over [0, |d| - |e|], and shapes with |d| <= |e| need nothing more.
  h = 2 lemma: D_2(Z, B-) >= 2p / ((b + 1)(b + 2)) for every Z with mean >= p (PROOF.md Step 9), which
              settles every shape with h = 2 and c = 0.
  Lemma 4:    for the n = 11 shape D_3(A + (1, 6), B-), which is 0 at p = 1/7, a = 14/3, t = 0, a box inside the region
              1/7 - 1/50 <= p <= 1/7, 0 <= t <= 1, a > 0, -2 <= a - (14/3 - 3t) <= 3 passes (PROOF.md Step 9).
              lemma4_holds checks the lemma's certificate in exact rationals: Bernstein coefficients, and six
              comparisons of means on a box that contains the part of the region with a >= 0.
  Berry:      machine 1's posterior mean is at least machine 2's after any common data of size <= h - 1
              (Berry and Fristedt 1985, Corollary 4.3.7). Each comparison, cross-multiplied, is a
              polynomial g in (p, a, t) that is affine in each variable, so if g >= 0 at a box's 8 corners
              it holds on the box. Past a_max, g > 0 for every p and t in range. g is evaluated in doubles
              and trusted beyond 1e-12 (1 + a + t + |d| + |e| + 2h)^2, 250 times its error bound; closer
              values are recomputed in exact rationals.
  corner:     D_h at the box's worst corner is >= 0. D_h rises with machine 1's alpha and machine 2's beta,
              and falls with the other two (Berry and Fristedt 1985, Theorem 4.3.6), so the corner value is
              a lower bound on the box. Each corner parameter is rounded to a double in the direction that
              lowers D_h, and float_advantage computes D_h there with an error below 1e-12 for h <= 12
              (PROOF.md Step 9). A value of at least TAU proves the box; a value within TAU of 0 is
              recomputed in exact rationals.
A box that neither rule proves is split in 8, down to a depth limit. A box still unproven there is open.
The script then asserts six checks: a known false condition stays open, berry_gap and the range of data match
the criterion, the worst corner and the direction of D_h match Theorem 4.3.6, the rounding and float_advantage
match exact rationals, the h = 2 lemma holds at random priors, and Lemma 4 holds as coded.
"""
import math
import random
import sys
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

import numpy as np
from numba import njit

TAU = 1e-10  # a float corner value of at least TAU proves the box; the float error is below 1e-12
LOWERS = (-1, 1, 1, -1)  # rounding that lowers D_h: machine 1's alpha down, its beta up, machine 2's alpha up, beta down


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


@njit(cache=True)
def float_advantage(h, a1, b1, a2, b2):
    """D_h as exact_advantage computes it, in doubles, one layer of states at a time."""
    nxt = np.zeros((h + 1, h + 1, h + 1))  # layer t + 1, indexed by (k1, j1, k2); j2 = t + 1 - k1 - j1 - k2
    cur = np.zeros((h + 1, h + 1, h + 1))
    q1 = q2 = 0.0
    for t in range(h - 1, -1, -1):
        for k1 in range(t + 1):
            for j1 in range(t + 1 - k1):
                for k2 in range(t + 1 - k1 - j1):
                    j2 = t - k1 - j1 - k2
                    x = (a1 + k1) / (a1 + b1 + k1 + j1)
                    y = (a2 + k2) / (a2 + b2 + k2 + j2)
                    q1 = x * (1 + nxt[k1 + 1, j1, k2]) + (1 - x) * nxt[k1, j1 + 1, k2]
                    q2 = y * (1 + nxt[k1, j1, k2 + 1]) + (1 - y) * nxt[k1, j1, k2]
                    cur[k1, j1, k2] = max(q1, q2)
        nxt, cur = cur, nxt
    return q1 - q2  # the last state solved is the base, at t = 0


def rounded(v, direction):
    """The double nearest the rational v that is at most v (direction -1) or at least v (direction 1)."""
    x = float(v)
    if (F(x) - v) * direction < 0:
        x = math.nextafter(x, direction * math.inf)
    return x


def corner_value(h, w):
    """A value that is at least 0 only if D_h is at the corner w = (alpha1, beta1, alpha2, beta2): the float value at
    the corner rounded with LOWERS (Lemma R: error below 3e-13 for h <= 12), unless it lies within TAU of 0, where the
    exact value is used."""
    assert h <= 12  # the range of Lemma R
    v = float_advantage(h, *[rounded(x, sign) for x, sign in zip(w, LOWERS)])
    return v if abs(v) >= TAU else exact_advantage(h, *w)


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


def common_data(h):
    """Every (wins, losses) with s + f <= h - 1: the common data that Corollary 4.3.7 compares at horizon h."""
    return [(s, f) for s in range(h) for f in range(h - s)]


def berry_gap(d, e, p, a, t, s, f):
    """x - y times both denominators, for the means x of A + d and y of B + e after s wins and f losses."""
    (kd, jd), (ke, je) = d, e
    nd, ne = kd + jd, ke + je
    return p * a * (ne - nd) - p * t * (nd + s + f) + (kd + s) * (a + t + ne + s + f) - (ke + s) * (a + nd + s + f)


def berry_holds(h, d, e, box, data):
    """Berry's criterion on the box: g >= 0 at its 8 corners for every (s, f) in data. A float value of g is trusted
    beyond 1e-12 X^2, X = 1 + a + t + |d| + |e| + 2h, 250 times its error bound; closer values are exact."""
    nd, ne = sum(d), sum(e)
    for p, a, t in product(*box):
        pf, af, tf = float(p), float(a), float(t)
        trust = 1e-12 * (1 + af + tf + nd + ne + 2 * h) ** 2
        for s, f in data:
            g = berry_gap(d, e, pf, af, tf, s, f)
            if abs(g) < trust:
                g = berry_gap(d, e, p, a, t, s, f)
            if g < 0:
                return False
    return True


def worst_corner(d, e, box):
    """Beta parameters of A + d and B + e at the worst corner of a box ((p0, p1), (a0, a1), (t0, t1))."""
    (p0, p1), (a0, a1), (t0, t1) = box
    return p0 * a0 + d[0], (1 - p0) * a1 + d[1], p1 * (a1 + t1) + e[0], (1 - p1) * (a0 + t0) + e[1]


class Poly(dict):
    """Polynomial in y0, y1, y2 with rational coefficients: {(i, j, k): coefficient of y0^i y1^j y2^k}."""

    def __add__(self, o):
        r = Poly(self)
        for m, c in (o if isinstance(o, Poly) else {(0, 0, 0): F(o)}).items():
            r[m] = r.get(m, 0) + c
        return r

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.items()})

    def __sub__(self, o):
        return self + -o

    def __rsub__(self, o):
        return -self + o

    def __mul__(self, o):
        r = Poly()
        for (m1, c1), (m2, c2) in product(self.items(), (o if isinstance(o, Poly) else {(0, 0, 0): F(o)}).items()):
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            r[m] = r.get(m, 0) + c1 * c2
        return r

    __rmul__ = __mul__


LEMMA4 = (3, (1, 6), (0, 1))  # the n = 11 condition D_3(A + (1, 6), B-) that reaches 0 at p = 1/7, a = 14/3, t = 0
COMPARISONS = ((1, 0, 1, 0, 1), (2, 0, 0, 0, 1), (1, 1, 0, 0, 1), (1, 0, 0, 1, 1), (0, 1, 0, 1, -1), (0, 1, 1, 0, -1))
# (W wins, W losses, Z wins, Z losses, sign): sign (mean of W - mean of Z) >= 0, that is w+ >= z+, w++ >= z, w+- >= z,
# w+ >= z-, w- <= z- and w- <= z+, for Z = A + (1, 6) and W = B-
COMPARISON_BOX = ((F(1, 7) - F(1, 50), F(1, 7)), (F(0), F(14, 3) + 3), (F(0), F(1)))  # holds the region where a >= 0


def lemma4_numerators(p, a, t):
    """P1 and P2 of Lemma 4 (PROOF.md Step 9): L1 and L2 times (a + 7)(a + 8)(a + t + 1)(a + t + 2)."""
    b = a + t
    nz, nzp, dz, dz1 = p * a + 1, p * a + 2, a + 7, a + 8  # z = nz / dz, z+ = nzp / dz1, z- = nz / dz1
    nw, nwp, dw, dw1 = p * b, p * b + 1, b + 1, b + 2  # w = nw / dw, w+ = nwp / dw1
    nl = nz * (nzp * dw - nw * dz1) * dw1 - nz * nw * (nwp * dz1 - nzp * dw1) + nw * (nz * dw1 - nwp * dz) * dz1
    return nl, nl + (dz - nz) * ((nz * dw - nw * dz1) * dw1 - nw * (nwp * dz1 - nz * dw1))


def lemma4_polys(sides=((1, 3, 0), (-1, 2, 1))):
    """For each (sign, r_max, i): numerator i (0 for P1, 1 for P2) at p = 1/7 - y0/50, a = 14/3 - 3t + sign r_max y1,
    t = y2, a polynomial on the unit cube without zero terms."""
    y = [Poly({m: F(1)}) for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    return [Poly({m: c for m, c in lemma4_numerators(F(1, 7) - F(1, 50) * y[0], F(14, 3) - 3 * y[2] + sign * r * y[1], y[2])[i].items()
                  if c}) for sign, r, i in sides]


def bernstein(q):
    """Bernstein coefficients of a polynomial on the unit cube, in exact rationals."""
    deg = [max(m[v] for m in q) for v in range(3)]
    return {k: sum(c * math.prod(F(math.comb(k[v], m[v]), math.comb(deg[v], m[v])) for v in range(3))
                   for m, c in q.items() if all(m[v] <= k[v] for v in range(3)))
            for k in product(*[range(n + 1) for n in deg])}


@lru_cache(maxsize=None)
def lemma4_holds(sides=((1, 3, 0), (-1, 2, 1))):
    """Lemma 4's certificate: the Bernstein coefficients are >= 0 on both sides, and the six comparisons hold at the
    8 corners of COMPARISON_BOX, [1/7 - 1/50, 1/7] x [0, 14/3 + 3] x [0, 1], which contains the part of the region
    with a >= 0."""
    if any(min(bernstein(q).values()) < 0 for q in lemma4_polys(sides)):
        return False
    return all(sign * ((p * (a + t) + k) * (a + 7 + i + j) - (p * a + 1 + i) * (a + t + 1 + k + l)) >= 0
               for p, a, t in product(*COMPARISON_BOX)
               for k, l, i, j, sign in COMPARISONS)


def in_lemma4(box):
    """True if the box lies in Lemma 4's region: 1/7 - 1/50 <= p <= 1/7, 0 <= t <= 1, -2 <= a - (14/3 - 3t) <= 3.
    The caller keeps a >= 0."""
    (p0, p1), (a0, a1), (t0, t1) = box
    return (p0 >= F(1, 7) - F(1, 50) and p1 <= F(1, 7) and t0 >= 0 and t1 <= 1
            and all(-2 <= a - F(14, 3) + 3 * t <= 3 for a, t in product((a0, a1), (t0, t1))))


def prove_shape(h, d, e, lo, hi, depth_limit=12):
    """Box counts for D_h(A + d, B + e) >= 0 over p in [lo, hi], a > 0 and t >= 0, with the open boxes."""
    nd, ne = sum(d), sum(e)
    result = {"boxes": 0, "Berry": 0, "corner": 0, "open": [], "smallest": None, "lemma": h == 2 and e == (0, 1),
              "Lemma 4": 0}
    local = (h, d, e) == LEMMA4
    assert not local or lemma4_holds()
    if nd <= ne or result["lemma"]:
        return result
    t_max = F(nd - ne)
    data = sorted(common_data(h), reverse=True)  # all wins first: it fails most often, which ends the check early
    slope = min(d[0] - e[0] - p * (nd - ne) for p in (lo, hi))  # berry_gap = slope(p) a + its value at a = 0
    assert slope > 0
    a_max = max([-berry_gap(d, e, p, 0, t, s, f) for p in (lo, hi) for t in (0, t_max) for s, f in data] + [0]) / slope + 1

    def check(box, depth):
        result["boxes"] += 1
        if local and in_lemma4(box):
            result["Lemma 4"] += 1
            return
        if berry_holds(h, d, e, box, data):
            result["Berry"] += 1
            return
        v = corner_value(h, worst_corner(d, e, box))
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
    total = lemma = boxes = still_open = 0
    for h, c, d, e, lo, hi in shapes(n):
        r = prove_shape(h, d, e, lo, hi)
        total, boxes, still_open = total + 1, boxes + r["boxes"], still_open + len(r["open"])
        lemma += r["lemma"] and sum(d) > sum(e)
        if r["corner"] or r["open"]:
            print(f"  h {h}  c {c}  d {d}  p in ({lo}, {hi}]  a_max {float(r['a_max']):4.1f}  boxes {r['boxes']:5d}  "
                  f"Berry {r['Berry']:5d}  corner {r['corner']:5d}  open {len(r['open'])}  "
                  f"smallest corner value {float(r['smallest'] or 0):.2e}" + (f"  Lemma 4 {r['Lemma 4']}" if r["Lemma 4"] else ""))
    print(f"n = {n}: {total} shapes, {lemma} settled by the h = 2 lemma, {boxes} boxes, {still_open} open")
    assert still_open == 0


def control():
    """The condition that fails at n = 12 (PROOF.md Step 7): the boxes around its exact negative value stay open."""
    from invariants import route_limit

    p, a, b = F(1249, 10000), F(3256, 1000), F(4188, 1000)
    assert exact_advantage(3, p * a + 1, (1 - p) * a + 7, p * b, (1 - p) * b + 1) == route_limit() < 0
    r = prove_shape(3, (1, 7), (0, 1), F(0), F(1, 8), depth_limit=5)
    assert any(p0 <= p <= p1 and a0 <= a <= a1 and t0 <= b - a <= t1 for (p0, p1), (a0, a1), (t0, t1) in r["open"])
    return r["boxes"], len(r["open"])


def berry_check(count, seed):
    """Mismatches of berry_gap with the posterior means at random points of n = 9 shapes. Also asserts that the
    data must reach h - 1: Beta(5, 5) and Beta(0.49, 0.51) have ordered means, yet D_2 < 0, and that berry_holds
    decides a value of g near 0 exactly: at the point below g = 0, but its float value is negative."""
    rng = random.Random(seed)
    cases = [s for s in shapes(9) if sum(s[2]) > sum(s[3])]
    wrong = 0
    for _ in range(count):
        h, c, d, e, lo, hi = rng.choice(cases)
        p, a, t = lo + (hi - lo) * F(rng.randint(1, 64), 64), F(rng.randint(1, 640), 64), F(rng.randint(0, 640), 64)
        for s, f in common_data(h):
            nx, ny = a + sum(d) + s + f, a + t + sum(e) + s + f
            x, y = (p * a + d[0] + s) / nx, (p * (a + t) + e[0] + s) / ny
            wrong += berry_gap(d, e, p, a, t, s, f) != (x - y) * nx * ny
    a1, b1, a2, b2 = F(5), F(5), F(49, 100), F(51, 100)
    assert exact_advantage(2, a1, b1, a2, b2) < 0 and a1 / (a1 + b1) > a2 / (a2 + b2)
    assert any((a1 + s) * (a2 + b2 + s + f) < (a2 + s) * (a1 + b1 + s + f) for s, f in common_data(2))
    zero = ((F(361, 1500),) * 2, (F(305, 1556),) * 2, (F(1, 2),) * 2)  # a box of one point
    assert berry_gap((1, 2), (0, 1), *(v[0] for v in zero), 2, 0) == 0 > berry_gap((1, 2), (0, 1), 361 / 1500, 305 / 1556, 0.5, 2, 0)
    assert berry_holds(3, (1, 2), (0, 1), zero, common_data(3))
    return wrong


def corner_check(count, seed):
    """Failures in random boxes of n = 8 shapes: the worst corner must have machine 1's alpha and machine 2's beta
    at most, and the other two at least, their values at all 8 vertices, and D_h must move the right way when
    each corner parameter grows."""
    rng = random.Random(seed)
    cases = [s for s in shapes(8) if sum(s[2]) > sum(s[3])]
    wrong = 0
    for _ in range(count):
        h, c, d, e, lo, hi = rng.choice(cases)
        box = [sorted(lo + (hi - lo) * F(rng.randint(1, 63), 64) for _ in range(2)),
               sorted(F(rng.randint(1, 640), 64) for _ in range(2)),
               sorted(F(rng.randint(0, 64 * (sum(d) - sum(e))), 64) for _ in range(2))]
        w = worst_corner(d, e, box)
        for p, a, t in product(*box):
            v = (p * a + d[0], (1 - p) * a + d[1], p * (a + t) + e[0], (1 - p) * (a + t) + e[1])
            wrong += not (w[0] <= v[0] and w[1] >= v[1] and w[2] >= v[2] and w[3] <= v[3])
        base, step = exact_advantage(h, *w), F(rng.randint(1, 64), 64)
        for i, sign in enumerate((1, -1, -1, 1)):
            moved = list(w)
            moved[i] += step
            wrong += sign * (exact_advantage(h, *moved) - base) < 0
    return wrong


def float_check(count, seed):
    """Failures in random boxes of n = 11 shapes: rounding the worst corner with LOWERS must not raise D_h, and
    float_advantage must match exact_advantage at the rounded corner within 1e-12. At a tie corner_value must be
    exact."""
    rng = random.Random(seed)
    cases = [s for s in shapes(11) if sum(s[2]) > sum(s[3])]
    wrong = 0
    for _ in range(count):
        h, c, d, e, lo, hi = rng.choice(cases)
        box = [sorted(lo + (hi - lo) * F(rng.randint(1, 999), 1000) for _ in range(2)),
               sorted(F(rng.randint(1, 9999), 300) for _ in range(2)),
               sorted(F(rng.randint(0, 300 * (sum(d) - sum(e))), 300) for _ in range(2))]
        w = worst_corner(d, e, box)
        r = [rounded(x, sign) for x, sign in zip(w, LOWERS)]
        exact = exact_advantage(h, *map(F, r))
        wrong += exact > exact_advantage(h, *w)
        wrong += abs(float_advantage(h, *r) - exact) > 1e-12
    tie = (F(3), F(5), F(3), F(5))  # two equal machines: D_h = 0, so corner_value must take the exact path
    wrong += sum(corner_value(h, tie) != 0 or not isinstance(corner_value(h, tie), F) for h in (2, 5, 9))
    return wrong


def lemma_check(count, seed):
    """Failures of the h = 2 lemma, D_2(Z, B-) >= 2p / ((b + 1)(b + 2)), at random priors with mean(Z) >= p."""
    rng = random.Random(seed)
    wrong = 0
    for _ in range(count):
        p, b, s = F(rng.randint(1, 99), 100), F(rng.randint(1, 4000), 100), F(rng.randint(1, 6000), 100)
        z = p + (1 - p) * F(rng.randint(0, 100), 100) ** 3
        wrong += exact_advantage(2, z * s, (1 - z) * s, p * b, (1 - p) * b + 1) < 2 * p / ((b + 1) * (b + 2))
    return wrong


def lemma4_check(count, seed):
    """Failures of Lemma 4 as coded. The certificate must hold, and fail with L1 and L2 swapped, since L1 < 0 just
    below the line a = 14/3 - 3t and L2 < 0 just above it, and fail with L1 on both sides. Another shape must not use it
    on boxes in its region. P1 and P2 must equal L1 and L2 built from the posterior means on a 6 x 6 x 6 grid; both
    sides have degree at most 4 in each variable, so they agree everywhere. The Bernstein coefficients must reproduce
    both polynomials at random points. At random points of the region with a > 0, D_3 >= max(L1, L2), the six
    comparisons must hold, the point must lie in COMPARISON_BOX, and the polynomial of the side that holds the point
    must equal P1 or P2 there. in_lemma4 must agree with the region at the 8 vertices of random boxes."""
    rng = random.Random(seed)
    wrong = (not lemma4_holds()) + lemma4_holds(((-1, 2, 0),)) + lemma4_holds(((1, 3, 1),))
    wrong += lemma4_holds(((1, 3, 0), (-1, 2, 0)))
    wrong += prove_shape(3, (1, 6), (0, 2), F(1, 7) - F(1, 50), F(1, 7), depth_limit=3)["Lemma 4"]  # another shape

    def pieces(p, a, t):
        z = lambda i, j: (p * a + 1 + i) / (a + 7 + i + j)
        w = lambda k, l: (p * (a + t) + k) / (a + t + 1 + k + l)
        L1 = z(0, 0) * (z(1, 0) - w(0, 0) - w(0, 0) * (w(1, 0) - z(1, 0))) + w(0, 0) * (z(0, 0) - w(1, 0))
        return z, w, L1, L1 + (1 - z(0, 0)) * (z(0, 1) - w(0, 0) - w(0, 0) * (w(1, 0) - z(0, 1)))

    for p, a, t in product([F(k, 3) for k in range(1, 7)], repeat=3):
        _, _, L1, L2 = pieces(p, a, t)
        den = (a + 7) * (a + 8) * (a + t + 1) * (a + t + 2)
        wrong += lemma4_numerators(p, a, t) != (L1 * den, L2 * den)
    polys = lemma4_polys()
    for q in polys:
        b, deg = bernstein(q), [max(m[v] for m in q) for v in range(3)]
        for _ in range(count // 20):
            y = [F(rng.randint(0, 99), 99) for _ in range(3)]
            form = sum(c * math.prod(math.comb(deg[v], k[v]) * y[v] ** k[v] * (1 - y[v]) ** (deg[v] - k[v]) for v in range(3))
                       for k, c in b.items())
            wrong += form != sum(c * math.prod(y[v] ** m[v] for v in range(3)) for m, c in q.items())
    for _ in range(count):
        p, t = F(1, 7) - F(rng.randint(0, 100), 5000), F(rng.randint(0, 100), 100)
        a = F(14, 3) - 3 * t + F(rng.randint(-200, 300), 100)
        if a > 0:
            z, w, L1, L2 = pieces(p, a, t)
            wrong += exact_advantage(3, p * a + 1, (1 - p) * a + 6, p * (a + t), (1 - p) * (a + t) + 1) < max(L1, L2)
            wrong += any(sign * (w(k, l) - z(i, j)) < 0 for k, l, i, j, sign in COMPARISONS)
            wrong += not all(lo <= x <= hi for x, (lo, hi) in zip((p, a, t), COMPARISON_BOX))
            r = a - F(14, 3) + 3 * t  # the polynomial of the side that holds the point must be P1 or P2 there
            q = polys[r < 0]
            y = (50 * (F(1, 7) - p), r / 3 if r >= 0 else -r / 2, t)
            wrong += sum(c * math.prod(y[v] ** m[v] for v in range(3)) for m, c in q.items()) != lemma4_numerators(p, a, t)[r < 0]
        box = [sorted(F(1, 7) - F(rng.randint(-5, 60), 2500) for _ in range(2)),
               sorted(F(rng.randint(0, 900), 100) for _ in range(2)), sorted(F(rng.randint(-20, 120), 100) for _ in range(2))]
        inside = all(F(1, 7) - F(1, 50) <= p <= F(1, 7) and 0 <= t <= 1 and -2 <= a - F(14, 3) + 3 * t <= 3
                     for p, a, t in product(*box))
        wrong += in_lemma4(box) != inside
    return wrong


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or ["8"]):
        prove(n)
    boxes, still_open = control()
    print(f"control, D_3(A + (1, 7), B-) at n = 12, depth 5: {boxes} boxes, {still_open} open, "
          f"including those around the exact negative value")
    assert berry_check(300, 18) == 0
    print("Berry check: berry_gap matches the posterior means at 300 random points, the data reach h - 1, and a zero of g is decided exactly")
    assert corner_check(300, 17) == 0
    print("corner check: in 300 random boxes the worst corner bounds all 8 vertices, and D_h moves the right way")
    assert float_check(300, 19) == 0
    print("float check: in 300 random boxes the rounding lowers D_h, and float_advantage is within 1e-12 of exact")
    assert lemma_check(400, 3) == 0
    print("lemma check: D_2(Z, B-) >= 2p / ((b + 1)(b + 2)) at 400 random priors with mean(Z) >= p")
    assert lemma4_check(200, 23) == 0
    print("Lemma 4 check: the certificate holds and fails with L1 and L2 swapped or with L1 twice, the numerators match the "
          "posterior means, the Bernstein form matches, and D_3 >= max(L1, L2), the comparisons, the comparison box and the "
          "region test hold at 200 random points")
