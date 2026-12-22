# Proof attempt

**Status: not a proof.** Berry's conjecture follows from two claims, H2\* and strict dominance, that hold in every numerical test. Every other step below is proven. An earlier version of this file rested on Lemma M, which turned out to be false. The section [What failed](#what-failed) gives the counterexample.

## Setup

Machine 1 has prior $A = \mathrm{Beta}(a_1, b_1)$ with mean $p$. Machine 2 has prior $B = \mathrm{Beta}(a_2, b_2)$ with mean $q$. With $n$ pulls left, $Q_1$ and $Q_2$ are the best expected number of wins if you pull machine 1 or machine 2 first, and $V_n = \max(Q_1, Q_2)$. The advantage of machine 1 is

$$D_n(A, B) = Q_1 - Q_2, \qquad D_1 = p - q.$$

$A^+$ and $A^-$ are machine 1's beliefs after a win and after a loss. $A'$ is the random belief after one pull: $A^+$ with probability $p$, $A^-$ otherwise. $B^+$, $B^-$ and $B'$ work the same way. To vary how much you know about machine 2 at a fixed mean, write $B_s = \mathrm{Beta}(qs, (1-q)s)$, where $s = a_2 + b_2$ is its concentration.

Berry's conjecture says $D_n(A, B) \ge 0$ for every $n$ whenever $p \ge q$ and $a_1 + b_1 \le a_2 + b_2$.

## Map of the argument

An arrow points from a result to the result it helps prove.

```mermaid
flowchart TD
    ID["Interchange identity<br/>Berry 1972"]
    H2["H2*<br/>T2 never rises where D > 0"]
    H1["H1<br/>once D > 0<br/>it stays positive<br/>as s grows"]
    LS["Lemma S<br/>H1 when p ≥ q"]
    SD["Strict dominance<br/>D > 0 when p > q<br/>at equal concentration"]
    C["Berry's conjecture"]
    ID --> H1
    H2 --> H1
    H1 --> LS
    LS --> C
    SD --> C
    classDef proven fill:#e3f2e6,stroke:#0aac23,color:#191919
    classDef tested fill:#fff4d6,stroke:#f2a600,color:#191919
    classDef goal fill:#e6f0fc,stroke:#257de0,color:#191919
    class ID,H1,LS proven
    class H2,SD tested
    class C goal
```

Green boxes are proven, H1 and Lemma S given H2\*. Yellow boxes hold in every test but have no proof. Blue is the goal.

## Step 1. Reduce the conjecture to Lemma S and strict dominance

> **Lemma S.** If $p \ge q$, then $\max\big(D_n(A, B_s), 0\big)$ is nondecreasing in $s$, for every $n$.
>
> **Strict dominance.** If $p > q$ and machine 2 has machine 1's concentration $s_1 = a_1 + b_1$, then $D_n(A, B_{s_1}) > 0$ for every $n$.

Berry's dominance theorem (Berry 1972, Theorem 6.4, quoted as Theorem 2 in Zhang and Wu 2023) gives $D_n(A, B_{s_1}) \ge 0$. At equal concentration, $p > q$ means $a_1 > q s_1$ and $b_1 < (1-q) s_1$, which is the theorem's hypothesis. Zhang and Wu state the theorem for real parameters and apply it with a real shift in their proof of Theorem 3. Strict dominance asks for the strict inequality.

**The two claims imply the conjecture.** Take $A$ and $B$ with $p \ge q$ and $s_1 \le s_2 = a_2 + b_2$.

- If $p > q$, strict dominance gives $D_n(A, B_{s_1}) > 0$. Lemma S, applied from $s_1$ up to $s_2$, gives $\max\big(D_n(A, B), 0\big) \ge D_n(A, B_{s_1}) > 0$, so $D_n(A, B) > 0$.
- If $p = q$, apply the first case to $\mathrm{Beta}(q' s_2, (1-q') s_2)$ with $q' < q$. $D_n$ is a finite composition of sums, products and maxima of continuous functions of the parameters, so it is continuous, and letting $q' \to q$ gives $D_n(A, B) \ge 0$. $\square$

## Step 2. The interchange identity

> **Identity** (Berry 1972). For $n \ge 2$,
> $$D_n(A, B) = \mathrm{E}\left[\max\big(D_{n-1}(A', B), 0\big)\right] - \mathrm{E}\left[\max\big(-D_{n-1}(A, B'), 0\big)\right] = T_1 - T_2.$$

Yu (2011b, equations 7 to 9) states this for general discount sequences and credits Berry (1972). Zhang and Wu (2023, equation 12) state it for the Bernoulli case. A short proof follows.

**Proof.** Pulling machine 1 first gives $Q_1(A, B) = p + \mathrm{E}\left[V_{n-1}(A', B)\right]$. For any $x$ and $y$, $\max(x, y) = y + \max(x - y, 0)$, so

$$V_{n-1}(A', B) = Q_2(A', B) + \max\big(D_{n-1}(A', B), 0\big), \qquad Q_2(A', B) = q + \mathrm{E}\left[V_{n-2}(A', B')\right],$$

with $V_0 = 0$. So $Q_1(A, B) = p + q + \mathrm{E}\left[V_{n-2}(A', B')\right] + T_1$. The same step after a pull of machine 2 gives $Q_2(A, B) = q + p + \mathrm{E}\left[V_{n-2}(A', B')\right] + T_2$. The two machines are independent, so the double expectation is the same in both orders. Subtract. $\square$

## Step 3. H2\* implies H1, by induction on n

> **H1.** $\max\big(D_n(A, B_s), 0\big)$ is nondecreasing in $s$, for every $A$, $q$ and $n$.
>
> **H2\*.** For every $A$, $q$ and $n \ge 2$, $T_2(s) = q \max\big(-D_{n-1}(A, B_s^+), 0\big) + (1-q) \max\big(-D_{n-1}(A, B_s^-), 0\big)$ is nonincreasing on every interval of $s$ where $D_n(A, B_s) > 0$.

Lemma S is H1 restricted to $p \ge q$. The induction needs H1 for any means, because machine 1's belief after a loss, $A^-$, can have a lower mean than $q$.

**H2\* implies H1.** At $n = 1$, $D_1 = p - q$ does not depend on $s$. Assume H1 at $n - 1$.

- $T_1(s) = p \max\big(D_{n-1}(A^+, B_s), 0\big) + (1-p) \max\big(D_{n-1}(A^-, B_s), 0\big)$. The weights and the beliefs $A^\pm$ do not depend on $s$, so H1 at $n - 1$ makes $T_1$ nondecreasing.
- On an interval where $D_n > 0$, H2\* makes $T_2$ nonincreasing, so $D_n = T_1 - T_2$ is nondecreasing there.
- $D_n$ is continuous in $s$, so the set where $D_n > 0$ is open. Take one of its component intervals $(\alpha, \beta)$. If $\beta$ were finite, $D_n(\beta) = 0$, yet $D_n$ is positive and nondecreasing on $(\alpha, \beta)$, so $D_n(\beta) \ge D_n(s) > 0$ for any $s$ in the interval. So $\beta = \infty$.

So $D_n \le 0$ up to some $\alpha$ and $D_n$ is positive and nondecreasing after it. That is H1 at $n$. $\square$

```mermaid
flowchart LR
    A["H1 at n − 1<br/>any means"] --> T1["T1 never falls"]
    B["H2* at n"] --> T2["T2 never rises<br/>where D > 0"]
    T1 --> D["D never falls<br/>where D > 0"]
    T2 --> D
    D -->|continuity| H["H1 at n"]
```

## What failed

**Lemma M** asked for more than Lemma S: that $D_n(A, B_s)$ itself never falls as $s$ grows when $p \ge q$. It is false. Take $n = 7$, $A = \mathrm{Beta}(0.9288, 11.7944)$ with $p \approx 0.0730$, and $q = 0.0715$. Exact rational arithmetic gives $D_7 = -0.040592$ at $s = 0.65$ and $D_7 = -0.041678$ at $s = 0.70$. Lemma M failed in 117 of 3,000 random sequences with $q$ just below $p$. Every drop started where $D_n \le 0$ and $s < a_1 + b_1$, a region where the conjecture says nothing. The coarse grid missed all of them: it never put $q$ this close to $p$ at small $s$.

**H2** was Lemma M's companion: $T_2$ never rises when $p \ge q$. Take $n = 5$, $A = \mathrm{Beta}(0.3164, 7.1336)$ with $p \approx 0.0425$, and $q = 0.0419$. Exact arithmetic gives $T_2 = 0.0182236$ at $s = 1.20$ and $0.0182904$ at $s = 1.30$. $D_5$ is negative at both points, so H2\* is untouched.

**Splitting $T_2$.** Write $T_2 = q\,W + (1-q)\,L$, where $W = \max(-D_{n-1}(A, B_s^+), 0)$ follows a win of machine 2 and $L = \max(-D_{n-1}(A, B_s^-), 0)$ a loss. With $p \ge q$, $L$ rose with $s$ in every test sequence where it was nonzero (commit 9e8a03a). So the two terms cannot be bounded one at a time in general.

## Evidence

From `python invariants.py`, saved in [`results/lemma-test.txt`](results/lemma-test.txt). Each sequence fixes $A$, $q$ and $n$ and runs $s$ over a grid. A step smaller than $10^{-12}$ counts as rounding.

| Claim | Test | Sequences | Failures |
|---|---|---|---|
| H1 | $q$ just below $p$, $s$ step 0.05 up to 16 | 3,000 | 0 |
| H1 | means within 25%, either order, $D > 0$ somewhere | 1,719 | 0 |
| H2\* | the same 1,719 sequences | 1,719 | 0 |
| Win term $W$ alone never rises where $D > 0$ | the same 1,719 sequences | 1,719 | 0 |
| Strict dominance | equal concentration, $p > q$, $n < 30$ | 3,000 cases | 0, smallest $D_n / (p - q) = 0.144$ |
| Lemma M (false) | $q$ just below $p$ | 3,000 | 117 |
| Lemma M (false) | coarse grid, $p \ge q$ | 395 | 0 |
| $V_n$ never rises in $s$ (Yu 2011a, a theorem) | coarse grid | 760 | 0 |

The identity matched the solver at 300 random states, with a largest error of $4.7 \times 10^{-15}$. Horizons stay below 30 and concentrations below 16. A claim that holds there could still fail elsewhere, as Lemma M did.

## What is open

1. **H2\*.** You need machine 1's lead to cap how fast $T_2$ can grow. Three facts may help.
   - Where $D_n > 0$, the loss term is almost always zero: it was positive at 364 of 105,486 such test points. The win term $W$ alone never rose there. So H2\* comes close to a claim about $W$ alone, and the rare points with $L > 0$ need their own argument.
   - $B_s^+$ and $B_s^-$ have the same concentration and differ by one pseudo-loss turned into a pseudo-win, so Zhang and Wu's Lemma 1 gives $D_{n-1}(A, B_s^+) \le D_{n-1}(A, B_s^-)$. Whenever $L > 0$, $W \ge L > 0$.
   - As $s$ grows, $B_s^+$ drifts toward lower means and $B_s^-$ toward higher means, and the drifts cancel on average: $q \, \frac{d m^+}{ds} + (1-q) \frac{d m^-}{ds} = 0$, where $m^\pm$ are their means. This is the martingale property of the posterior mean.
2. **Strict dominance.** Berry's proof gives $\ge 0$. A strict version may follow from the same argument, since $D_1 = p - q > 0$.

## References

- D. A. Berry (1972). A Bernoulli two-armed bandit. *Annals of Mathematical Statistics* 43, 871 to 897. https://projecteuclid.org/euclid.aoms/1177692553
- J. Zhang and P. Wu (2023). On the conjecture of Berry regarding a Bernoulli two-armed bandit. *Mathematics* 11(3), 733. https://www.mdpi.com/2227-7390/11/3/733
- Y. Yu (2011a). Prior ordering and monotonicity in Dirichlet bandits. https://arxiv.org/abs/1101.4903
- Y. Yu (2011b). Structural properties of Bayesian bandits with exponential family distributions. https://arxiv.org/abs/1103.3089
- R. Weber. Unsolved problems in OR. https://www.dpmms.cam.ac.uk/~rrw1/research/unsolved.html
