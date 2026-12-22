# Proof attempt

**Status: not a proof.** The notes below give one reduction and one identity, both proven, and two claims that hold in every numerical test. If those two claims are proven, Berry's conjecture follows.

## Setup

Machine 1 has prior $A = \mathrm{Beta}(a_1, b_1)$ with mean $p$. Machine 2 has prior $B = \mathrm{Beta}(a_2, b_2)$ with mean $q$. With $n$ pulls left, $Q_1$ and $Q_2$ are the best expected number of wins if you pull machine 1 or machine 2 first, and $V_n = \max(Q_1, Q_2)$. The advantage of machine 1 is

$$D_n(A, B) = Q_1 - Q_2, \qquad D_1 = p - q.$$

$A^+$ and $A^-$ are machine 1's beliefs after a win and after a loss. $A'$ is the random belief after one pull: $A^+$ with probability $p$, $A^-$ otherwise. $B^+$, $B^-$ and $B'$ work the same way. To vary how much you know about machine 2 at a fixed mean, write $B_s = \mathrm{Beta}(qs, (1-q)s)$, where $s = a_2 + b_2$ is its concentration.

Berry's conjecture says $D_n(A, B) \ge 0$ for every $n$ whenever $p \ge q$ and $a_1 + b_1 \le a_2 + b_2$.

## Map of the argument

An arrow points from a result to the result it helps prove.

```mermaid
flowchart TD
    DOM["Dominance<br/>Berry 1972"]
    ID["Interchange identity<br/>D = T1 − T2"]
    H1["H1<br/>positive part of D never falls"]
    H2["H2<br/>T2 never rises when p ≥ q"]
    M["Lemma M<br/>D never falls as machine 2<br/>gets more data, when p ≥ q"]
    C["Berry's conjecture"]
    ID --> M
    H1 --> M
    H2 --> M
    M --> C
    DOM --> C
    classDef proven fill:#e3f2e6,stroke:#0aac23,color:#191919
    classDef tested fill:#fff4d6,stroke:#f2a600,color:#191919
    classDef goal fill:#e6f0fc,stroke:#257de0,color:#191919
    class DOM,ID proven
    class H1,H2,M tested
    class C goal
```

Green boxes are proven. Yellow boxes hold in every test but have no proof. Blue is the goal.

## Step 1. Reduce the conjecture to Lemma M

> **Lemma M.** If $p \ge q$, then $D_n(A, B_s)$ is nondecreasing in $s$, for every $n$.

**Lemma M implies the conjecture.** Take $A$ and $B$ that meet Berry's conditions, with $s_1 = a_1 + b_1 \le s_2 = a_2 + b_2$. Compare $B$ with $B_{s_1}$, the prior with machine 2's mean and machine 1's concentration. Because $p \ge q$, machine 1 has at least as many pseudo-wins and at most as many pseudo-losses:

$$a_1 = p s_1 \ge q s_1, \qquad b_1 = (1-p) s_1 \le (1-q) s_1.$$

Berry's dominance theorem (Berry 1972, Theorem 6.4, quoted as Theorem 2 in Zhang and Wu 2023) then gives $D_n(A, B_{s_1}) \ge 0$. Lemma M, applied from $s_1$ up to $s_2$, gives $D_n(A, B) = D_n(A, B_{s_2}) \ge D_n(A, B_{s_1}) \ge 0$. $\square$

Lemma M asks for more than the conjecture, and its condition $p \ge q$ is needed: with $p < q$, $D_n$ fell as $s$ grew in 184 of 365 test sequences.

## Step 2. An interchange identity

> **Identity.** For $n \ge 2$,
> $$D_n(A, B) = \mathrm{E}\left[\max\big(D_{n-1}(A', B), 0\big)\right] - \mathrm{E}\left[\max\big(-D_{n-1}(A, B'), 0\big)\right] = T_1 - T_2.$$

**Proof.** For any $x$, $\max(x, y) = y + \max(x - y, 0)$. Apply it after a pull of machine 1:

$$V_{n-1}(A', B) = Q_2(A', B) + \max\big(D_{n-1}(A', B), 0\big), \qquad Q_2(A', B) = q + \mathrm{E}\left[V_{n-2}(A', B')\right].$$

So $Q_1(A, B) = p + q + \mathrm{E}\left[V_{n-2}(A', B')\right] + T_1$. The same step after a pull of machine 2 gives $Q_2(A, B) = q + p + \mathrm{E}\left[V_{n-2}(A', B')\right] + T_2$. The two machines are independent, so the double expectation is the same in both orders. Subtract. $\square$

Zhang and Wu also work with positive and negative parts of the advantage. The identity may be standard, but I have not found it stated in this form.

## Step 3. Split Lemma M into H1 and H2

> **H1.** $\max\big(D_n(A, B_s), 0\big)$ is nondecreasing in $s$, for every $A$ and $q$.
>
> **H2.** If $p \ge q$, then $T_2(s) = q \max\big(-D_{n-1}(A, B_s^+), 0\big) + (1-q) \max\big(-D_{n-1}(A, B_s^-), 0\big)$ is nonincreasing in $s$.

Machine 1's beliefs $A^+$ and $A^-$ do not depend on $s$, so H1 at $n - 1$ makes $T_1(s)$ nondecreasing. H1 must hold for any means here, because $A^-$ can have a lower mean than $q$. H2 makes $T_2(s)$ nonincreasing. The identity then gives Lemma M at $n$.

```mermaid
flowchart LR
    A["H1 at n − 1<br/>for any means"] --> T1["T1 never falls"]
    B["H2 at n"] --> T2["T2 never rises"]
    T1 --> M["Lemma M at n"]
    T2 --> M
    M --> P["H1 at n<br/>when p ≥ q"]
    M -.->|open| Q["H1 at n<br/>when p < q"]
```

Lemma M at $n$ gives H1 at $n$ whenever $p \ge q$. The case $p < q$ needs its own argument, and so does H2. A joint induction on $n$ that proves both would finish the proof.

## Evidence

From `python invariants.py`, saved in [`results/lemma-test.txt`](results/lemma-test.txt). Each sequence fixes $A$, $q$ and $n$ and runs $s$ over a grid. A step smaller than $10^{-12}$ counts as rounding.

| Claim | Sequences | Failures |
|---|---|---|
| Lemma M ($p \ge q$) | 395 | 0 |
| Same monotonicity with $p < q$ (not claimed) | 365 | 184 |
| $V_n$ never rises in $s$ (Yu 2011, a theorem) | 760 | 0 |
| H1 (any means) | 270 | 0 |
| H2 ($p \ge q$) | 140 | 0 |

The identity matched the solver at 300 random states, with a largest error of $4.7 \times 10^{-15}$.

The grids cover $n \le 25$ and $s \le 12$. A claim that holds there could still fail elsewhere.

## What is open

1. **H2.** As $s$ grows, $B_s^+ = \mathrm{Beta}(qs + 1, (1-q)s)$ gains data and moves its mean toward $q$ at the same time. Yu's result holds the mean fixed and dominance holds the concentration fixed, so neither applies directly. H2 needs a new idea.
2. **H1 when $p < q$.** Machine 2 looks better here, yet the positive part of $D_n$ never fell in testing.
3. **The joint induction.** One induction on $n$ has to carry H1 and H2 together.

## References

- D. A. Berry (1972). A Bernoulli two-armed bandit. *Annals of Mathematical Statistics* 43, 871 to 897. https://projecteuclid.org/euclid.aoms/1177692553
- J. Zhang and P. Wu (2023). On the conjecture of Berry regarding a Bernoulli two-armed bandit. *Mathematics* 11(3), 733. https://www.mdpi.com/2227-7390/11/3/733
- Y. Yu (2011). Prior ordering and monotonicity in Dirichlet bandits. https://arxiv.org/abs/1101.4903
- R. Weber. Unsolved problems in OR. https://www.dpmms.cam.ac.uk/~rrw1/research/unsolved.html
