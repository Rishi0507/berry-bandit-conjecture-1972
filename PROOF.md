# Proof attempt

**Status: not a proof of the conjecture.** Steps 5 to 7 prove it for horizons $n \le 7$ and all priors, and Step 9 extends that to $n \le 11$ with a computer proof. Step 10 proves it for every $n$ when $s_2 - s_1 \ge \max(0, n - 6)$. Steps 11, 12 and 14 prove it, for each fixed machine 1 prior, at every large enough $n$ and for every machine 2 prior, with no usable bound on how large $n$ has to be. Step 15 proves it for every $n \le 3/(1 - p)$ and every machine 2 prior. Steps 16 and 17 prove it at every $n$ and for every machine 2 prior when $p$ is at least a fixed $p_0$ and $b_1$ is small enough, with no usable bound on how small. Steps 18 to 20 prove it at every $n$ and for every machine 2 prior when $s_1 \le S$ and $p$ is small enough for $S$, and for every mean when $s_1$ is small enough, again with no usable bounds. So one $N(S)$ serves every machine 1 prior with $s_1 \le S$ and every machine 2 prior. Steps 21 and 22 prove it with explicit constants when machine 2 has enough data: at horizon $n$ if $s_2 \ge 45(s_1 + 1)\log n/P^2$ with $P = p(1 - p)$, and at every horizon beyond an explicit $s_2$ that depends on machine 1's prior only. Step 23 turns one computation into a result for every larger $s_2$. Step 24 proves it for every machine 2 prior at each $n \le 2 + 3\left(\frac{s_1}{4(1 - p)}\right)^{1/3}$, and further for rational $p$: for $p = \frac{1}{2}$ up to $5 + 2\sqrt{s_1 + 2}$. Step 25 gives the size of the lead when $s_1$ is far larger than $n$. Steps 26 and 27 raise the horizons of Step 24, without explicit constants. For each mean in $[\kappa, 1 - \kappa]$ and every machine 2, Step 27 proves the conjecture up to a horizon of order $s_1^{2/3}/(\log s_1)^{5/3}$, with a factor that depends on $\kappa$ only. For $n \ge 3$, the published proofs we found cover horizon $n$ only when $p \ge (n-1)/n$, unless $a_1 \ge a_2$. We found no published proof for the remaining priors. Berry (1972) states the conjecture as his Conjecture B and supports it only by searches for counterexamples. Berry and Fristedt (1985, p. 236) still call it unresolved, after finding an error in a claimed proof by Joshi (1975). The $n = 2$ case is known: it follows from a criterion of Bradt, Johnson and Karlin (1956). For every horizon, the conjecture follows from any one of four claims that hold in every numerical test: Lemma S (Step 1), K_n (Step 5), claim P (Step 13) or the spreading claim (Step 28). Step 13 gives an exact formula for $D_n$ at equal means: two terms proven nonnegative, plus a sum that claim P says is nonnegative pair by pair. Step 28 moves data from machine 1 to machine 2 at a fixed total and writes the derivative of the advantage, with unnormalized priors, as an integral that is linear in the lag between the two optimal strategies; the spreading claim says that integral is nonnegative. The other steps are proven, including a strict form of Berry's dominance theorem (Step 4). Earlier versions of this file derived Lemma S from Lemma M and then from H2\*, and both turned out to be false. The section [What failed](#what-failed) gives the counterexamples.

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
    H1["H1<br/>max(D, 0)<br/>never falls<br/>as s grows"]
    LS["Lemma S<br/>H1 when p ≥ q"]
    SD["Strict dominance<br/>D > 0 when p > q<br/>at equal concentration"]
    MON["Monotonicity<br/>Berry 1972"]
    HM["HM<br/>at gaps above 1"]
    CO["Corner conditions"]
    LN["Lemma N<br/>needed triples"]
    KN["K_n, all priors<br/>proven for n ≤ 11"]
    LG["Every n when<br/>s2 − s1 ≥ n − 6"]
    EX["Exchange lemma"]
    LN2["Every n ≥ N<br/>unless B is<br/>close to A"]
    MB["Mirror bound<br/>and path lemmas"]
    LN3["Every B,<br/>every n ≥ N(A)"]
    FL["Every B,<br/>n ≤ 3/(1 − p)"]
    FP["Every B, every n,<br/>if b1 is small"]
    FQ["Every B, every n,<br/>if s1 is small"]
    FM["Every B, every n,<br/>if p is small"]
    BD["Every n,<br/>if s2 is large<br/>(explicit)"]
    SQ["Every B,<br/>if s1 is large<br/>for n"]
    LT["Main term L0 ≥ 0"]
    CP["Claim P<br/>pairs of histories"]
    SP["Spreading claim<br/>Φ ≥ 0"]
    C["Berry's conjecture"]
    ID -.-> H1
    ID --> SD
    MON --> SD
    H1 --> LS
    LS --> C
    SD --> C
    HM --> KN
    CO --> KN
    LN --> KN
    KN --> C
    LG --> C
    EX --> LN2
    EX --> MB
    MON --> MB
    LN2 --> LN3
    MB --> LN3
    LN3 --> C
    MON --> LT
    LT --> C
    LT --> FL
    FL --> C
    FL --> FP
    MB --> FP
    EX --> FP
    FQ --> FP
    MB --> FQ
    FP --> C
    MB --> FM
    EX --> FM
    FM --> C
    EX --> BD
    BD --> C
    MB --> SQ
    SQ --> C
    CP --> C
    SP --> C
    classDef proven fill:#e3f2e6,stroke:#0aac23,color:#191919
    classDef tested fill:#fff4d6,stroke:#f2a600,color:#191919
    classDef goal fill:#e6f0fc,stroke:#257de0,color:#191919
    class ID,SD,MON,LN,LG,EX,LN2,LT,MB,LN3,FL,FP,FQ,FM,BD,SQ proven
    class H1,LS,KN,HM,CO,CP,SP tested
    class C goal
```

Green boxes are proven. Yellow boxes hold in every test but have no proof, except that K_n has one for all priors when $n \le 11$. Step 3 derived H1 from a stronger claim, H2\*, which is false (see [What failed](#what-failed)), so H1 and Lemma S have no proof. The dashed arrow marks that broken step. Step 8 derives K_n for every $n$ from HM, the corner conditions and the conjecture at lower horizons. Step 10 proves the conjecture at every $n \ge 6$ when machine 2 has at least $n - 6$ more data than machine 1. Steps 11 and 12 prove it at every large enough $n$ when machine 2 stays a fixed distance from machine 1, and Step 14 removes that condition. Step 13 needs both of its boxes: the main term, which is proven, and claim P, which is not. Step 15 shows that no pair has $v > 0$ when $n \le 3/(1 - p)$, so claim P is settled there. Step 16 combines Step 15 with the mirror bound to cover every horizon when machine 1 has few pseudo-losses, and Step 17 extends that to a machine 1 with almost no data. Steps 18 and 19 cover a machine 1 that rarely wins, while $s_1$ stays in a fixed range. Step 20 lets $s_1$ go to 0 as well, which frees Step 17's case of its condition on $p$. Steps 21 and 22 use the exchange lemma, the reduction of Step 5, Step 9 for $n \le 10$ and, in Step 22, part (ii) of the proof of Lemma T. They give explicit constants when machine 2 has far more data. Step 24 takes the K_n route with Berry's criterion and covers every machine 2 once $s_1$ is of order $n^3$, or of order $n^2$ for a fixed rational $p$, with explicit constants. Step 27 needs only an order of $n^{3/2}$, up to a logarithm, and uses the mirror bound and a margin lemma. Blue is the goal.

## Step 1. Reduce the conjecture to Lemma S and strict dominance

> **Lemma S.** If $p \ge q$, then $\max\big(D_n(A, B_s), 0\big)$ is nondecreasing in $s$, for every $n$.
>
> **Strict dominance.** If $p > q$ and machine 2 has machine 1's concentration $s_1 = a_1 + b_1$, then $D_n(A, B_{s_1}) > 0$ for every $n$.

Berry's dominance theorem (Berry 1972, Theorem 6.4, quoted as Theorem 2 in Zhang and Wu 2023) gives $D_n(A, B_{s_1}) \ge 0$: at equal concentration, $p > q$ means $a_1 > q s_1$ and $b_1 < (1-q) s_1$. Step 4 proves the strict inequality.

**The two claims imply the conjecture.** Take $A$ and $B$ with $p \ge q$ and $s_1 \le s_2 = a_2 + b_2$.

- If $p > q$, strict dominance gives $D_n(A, B_{s_1}) > 0$. Lemma S, applied from $s_1$ up to $s_2$, gives $\max\big(D_n(A, B), 0\big) \ge D_n(A, B_{s_1}) > 0$, so $D_n(A, B) > 0$.
- If $p = q$, apply the first case to $\mathrm{Beta}(q' s_2, (1-q') s_2)$ with $q' < q$. $D_n$ is a finite composition of sums, products and maxima of continuous functions of the parameters, so it is continuous, and letting $q' \to q$ gives $D_n(A, B) \ge 0$. $\square$

## Step 2. The interchange identity

> **Identity** (Berry 1972). For $n \ge 2$,
> $$D_n(A, B) = \mathrm{E}\left[\max\big(D_{n-1}(A', B), 0\big)\right] - \mathrm{E}\left[\max\big(-D_{n-1}(A, B'), 0\big)\right] = T_1 - T_2.$$

Yu (2011b, equations 7 to 9) states this for general discount sequences and credits Berry (1972). Berry and Fristedt (1985, Lemma 4.2.1) and Zhang and Wu (2023, equation 12) state it for the Bernoulli case. A short proof follows.

**Proof.** Pulling machine 1 first gives $Q_1(A, B) = p + \mathrm{E}\left[V_{n-1}(A', B)\right]$. For any $x$ and $y$, $\max(x, y) = y + \max(x - y, 0)$, so

$$V_{n-1}(A', B) = Q_2(A', B) + \max\big(D_{n-1}(A', B), 0\big), \qquad Q_2(A', B) = q + \mathrm{E}\left[V_{n-2}(A', B')\right],$$

with $V_0 = 0$. So $Q_1(A, B) = p + q + \mathrm{E}\left[V_{n-2}(A', B')\right] + T_1$. The same step after a pull of machine 2 gives $Q_2(A, B) = q + p + \mathrm{E}\left[V_{n-2}(A', B')\right] + T_2$. The two machines are independent, so the double expectation is the same in both orders. Subtract. $\square$

## Step 3. H2\* implies H1, by induction on n

**H2\* is false** (see [What failed](#what-failed)), so this step proves nothing about H1 as it stands. The implication itself is correct, and H1 held in every test.

> **H1.** $\max\big(D_n(A, B_s), 0\big)$ is nondecreasing in $s$, for every $A$, $q$ and $n$.
>
> **H2\*.** For every $A$, $q$ and $n \ge 2$, $T_2(s) = q \max\big(-D_{n-1}(A, B_s^+), 0\big) + (1-q) \max\big(-D_{n-1}(A, B_s^-), 0\big)$ is nonincreasing on every interval of $s$ where $D_n(A, B_s) > 0$.

Lemma S is H1 restricted to $p \ge q$. The induction needs H1 for any means, because machine 1's belief after a loss, $A^-$, can have a lower mean than $q$.

**H2\* implies H1.** At $n = 1$, $D_1 = p - q$ does not depend on $s$. Assume H1 at $n - 1$.

- $T_1(s) = p \max\big(D_{n-1}(A^+, B_s), 0\big) + (1-p) \max\big(D_{n-1}(A^-, B_s), 0\big)$. The weights and the beliefs $A^\pm$ do not depend on $s$, so H1 at $n - 1$ makes $T_1$ nondecreasing.
- On an interval where $D_n > 0$, H2\* makes $T_2$ nonincreasing, so $D_n = T_1 - T_2$ is nondecreasing there.
- $D_n$ is continuous in $s$, so the set where $D_n > 0$ is open. Take one of its component intervals $(\alpha, \beta)$. If $\beta$ were finite, $D_n(\beta) = 0$, yet $D_n$ is positive and nondecreasing on $(\alpha, \beta)$, so $D_n(\beta) \ge D_n(s) > 0$ for any $s$ in the interval. So $\beta = \infty$.

Every component is unbounded above, and two disjoint intervals cannot both be, so the set where $D_n > 0$ is empty or a single interval $(\alpha, \infty)$. So $D_n \le 0$ up to $\alpha$, and $D_n$ is positive and nondecreasing after it. That is H1 at $n$. $\square$

```mermaid
flowchart LR
    A["H1 at n − 1<br/>any means"] --> T1["T1 never falls"]
    B["H2* at n"] --> T2["T2 never rises<br/>where D > 0"]
    T1 --> D["D never falls<br/>where D > 0"]
    T2 --> D
    D -->|continuity| H["H1 at n"]
```

## Step 4. Strict dominance

> **Lemma D.** If $a_1 \ge a_2$ and $b_1 \le b_2$, and the two priors differ, then $D_n(A, B) > 0$ for every $n$.

Strict dominance is the case of equal concentration: there $p > q$ means $a_1 > a_2$ and $b_1 < b_2$.

The proof uses Berry's monotonicity theorem (Berry 1972, Theorem 5.1, quoted as Theorem 1 in Zhang and Wu 2023; Berry's Section 2, p. 874, allows real parameters). The theorem's condition on posterior means holds automatically for a move that adds only pseudo-wins or only pseudo-losses, so such moves need no check. $D_n$ never falls when machine 1 gains pseudo-wins, and never rises when machine 1 gains pseudo-losses. Swapping the machines negates $D_n$, so $D_n$ never rises when machine 2 gains pseudo-wins and never falls when machine 2 gains pseudo-losses.

**Proof.** Induction on $n$, with the claim for every pair of priors that meets the conditions. At $n = 1$, $D_1 = p - q$. The mean $a/(a+b)$ rises with $a$ and falls with $b$, strictly, and the priors differ, so $p > q$. For $n \ge 2$, use the identity of Step 2.

- $A^+ = \mathrm{Beta}(a_1 + 1, b_1)$ and $B$ meet the conditions, so $D_{n-1}(A^+, B) > 0$ by induction, and $`T_1 \ge p \, D_{n-1}(A^+, B)`$.
- $A$ and $B^- = \mathrm{Beta}(a_2, b_2 + 1)$ meet them too, so $D_{n-1}(A, B^-) > 0$ and the loss term of $T_2$ is zero. With $D_{n-1}(A, B^+) = -D_{n-1}(B^+, A)$, this leaves $T_2 = q \max\big(D_{n-1}(B^+, A), 0\big)$.
- Turn machine 1 from $B^+$ into $A^+$ through $\mathrm{Beta}(a_1 + 1, b_2)$: first add $a_1 - a_2$ pseudo-wins, then remove $b_2 - b_1$ pseudo-losses. Then turn machine 2 from $A$ into $B$ through $\mathrm{Beta}(a_2, b_1)$: first remove $a_1 - a_2$ pseudo-wins, then add $b_2 - b_1$ pseudo-losses. Each move is one use of monotonicity, and none of them lowers machine 1's advantage, so $D_{n-1}(B^+, A) \le D_{n-1}(A^+, A) \le D_{n-1}(A^+, B)$.

Because $\max(x, 0)$ is nondecreasing in $x$ and $D_{n-1}(A^+, B) > 0$, $`T_2 \le q \max\big(D_{n-1}(A^+, B), 0\big) = q \, D_{n-1}(A^+, B)`$. So $`D_n = T_1 - T_2 \ge (p - q) \, D_{n-1}(A^+, B) > 0`$. $\square$

Lemma D strengthens Berry's dominance theorem (his Theorem 6.4) to a strict inequality. Berry's Theorem 5.2, a strict form of his monotonicity theorem, may give it directly. The proof above needs only Theorem 5.1.

## Step 5. The conjecture holds for n ≤ 3

> **Theorem.** Berry's conjecture holds for $n \le 3$ and all real Beta priors.

Zhang and Wu (2023, Theorems 6 and 7) prove the conjecture for $n \le a_1/b_1 + 1$, and Berry (1972) proves it for $a_1 \ge a_2$. Together they cover $n = 3$ only when $p \ge 2/3$ or $a_1 \ge a_2$. We found no published proof for the other priors at $n = 3$. Berry's (1972) result that depends on $n$, his Theorem 8.2, needs $a_1/(s_1 + n - 1) \ge a_2/(s_2 + n - 1)$, which at equal means holds only when $s_1 = s_2$. Berry and Fristedt (1985, Corollary 7.3.5) prove the same condition. The case $n = 2$ is older: Bradt, Johnson and Karlin (1956, Lemma 3.1) characterize the optimal first pull at $n = 2$ for any priors, as quoted in Berry and Fristedt (1985, Section 7.2).

For a prior with mean $m$ and concentration $t$, write $m^+ = \frac{mt + 1}{t + 1}$, $m^- = \frac{mt}{t + 1}$, $m^{++} = \frac{mt + 2}{t + 2}$ and $m^{+-} = \frac{mt + 1}{t + 2}$ for its mean after a win, a loss, two wins, and a win then a loss. $m^+$ and $m^{++}$ fall as $t$ grows with $m$ fixed, because $\frac{mt + k}{t + k}$ moves toward $m$. Also $`\mathrm{E}[\theta^2] = m \, m^+`$.

**n = 1.** $D_1 = p - q \ge 0$.

**n = 2.** The identity gives $D_2 = p(p^+ - q)^+ + (1-p)(p^- - q)^+ - q(q^+ - p)^+ - (1-q)(q^- - p)^+$. With $p \ge q$, $p^+ > q$ and $q^- < p$, so $D_2 \ge p(p^+ - q) - q(q^+ - p)^+$. If $q^+ \le p$, this is positive. Otherwise $D_2 \ge p p^+ - q q^+ = \mathrm{E}[\theta_1^2] - \mathrm{E}[\theta_2^2]$. $\mathrm{E}[\theta^2] = \frac{m(mt + 1)}{t + 1}$ rises with $m$ and falls with $t$, so $p \ge q$ and $s_1 \le s_2$ make it nonnegative. The criterion of Bradt, Johnson and Karlin gives the same result, since $p \ge q$ and $\mathrm{E}[\theta_1^2] \ge \mathrm{E}[\theta_2^2]$ are enough for it. $\square$

**n = 3.** Zhang and Wu's Theorem 3 reduces the conjecture to equal means. The reduction holds at each fixed $n$ through Berry's Theorem 5.1, used as in Step 4, with no induction on $n$. With $\theta = (p - q) s_2$, add $\theta$ pseudo-wins to machine 2, then remove $\theta$ pseudo-losses. Neither step raises $D_n$, and together they move $B$ to $\mathrm{Beta}(p s_2, (1 - p) s_2)$. So take $q = p$ and $s_1 \le s_2$.

- $B^-$ has a mean below $p$ and concentration $s_2 + 1 > s_1$, so the case $n = 2$ gives $D_2(A, B^-) \ge 0$, and the loss term of $T_2$ vanishes.
- With $q^+ \le p^+$ and $q^- < p$, the formula for $D_2$ gives $D_2(A^+, B) = p^+(p^{++} - p) + (1 - p^+)(p^{+-} - p)^+ > 0$.
- With $p^- < p < q^+ < q^{++}$, it gives $D_2(A, B^+) = p(p^+ - q^+) - q^+(q^{++} - p) - (1 - q^+)(q^{+-} - p)^+$.

So $`D_3 \ge p \, D_2(A^+, B) - p \max\big(-D_2(A, B^+), 0\big) \ge p \min\big(D_2(A^+, B), S\big)`$, where $S = D_2(A^+, B) + D_2(A, B^+)$. For any $t$, $\frac{mt + 1}{t + 2} > m$ exactly when $m < 1/2$, so $p^{+-} > p$ and $q^{+-} > p$ both hold when $p < 1/2$, and neither when $p \ge 1/2$.

- If $p \ge 1/2$, $S = p^+ p^{++} - q^+ q^{++} \ge 0$, since each factor falls with concentration.
- If $p < 1/2$, the martingale identity $m^+ m^{++} + (1 - m^+) m^{+-} = m^+$ collapses $S$ to $(1 + p)(p^+ - q^+) \ge 0$.

So $D_3 \ge 0$. $\square$

`python invariants.py` checks each closed form, the formula for $S$ and the sign of $D_3$ in exact rational arithmetic on 150 random equal-means cases, and the $n = 2$ step on 150 cases with general means.

### A second route: K_n

The reduction in the $n = 3$ argument works at every horizon. Only the proof that $S \ge 0$ needs the closed forms of $D_2$. Take equal means and $s_1 \le s_2$, and assume the conjecture at $n - 1$. Then $D_{n-1}(A, B^-) \ge 0$ as above. $D_{n-1}(A^+, B) \ge 0$ also holds: either $s_2 - s_1 \le 1/p$, and $A^+$ dominates $B$ (Lemma D), or $s_1 + 1 < s_2$, and the conjecture at $n - 1$ applies. The identity then gives $D_n \ge p \min\big(D_{n-1}(A^+, B), K\big)$ with

$$K = D_{n-1}(A^+, B) + D_{n-1}(A, B^+).$$

So the conjecture follows by induction from one inequality at each horizon:

> **K_n.** At equal means with $s_1 \le s_2$, $D_{n-1}(A^+, B) + D_{n-1}(A, B^+) \ge 0$ wherever $D_{n-1}(A, B^+) < 0$.

In words, a win helps the less known machine more than it helps the better known one.

```mermaid
flowchart LR
    P["Conjecture<br/>at n − 1"] --> E["Equal means<br/>at n"]
    K["K_n"] --> E
    E -->|"Theorem 3 of<br/>Zhang and Wu"| C["Conjecture<br/>at n"]
```
The $n = 3$ proof above proves $K_3$, and Step 6 proves $K_4$. K_n has the same shape as Zhang and Wu's inequality (43) with $m = 1$, which their induction carries only under a lower bound on $p/(1-p)$ that grows with $n$. It held in 20,000 random cases with $n \le 30$, and the condition $D_{n-1}(A, B^+) < 0$ was active in 14,164 of them.

## Step 6. The conjecture holds for n = 4

> **Theorem.** Berry's conjecture holds for $n = 4$ and all real Beta priors.

Published proofs cover $n = 4$ only when $p \ge 3/4$ or $a_1 \ge a_2$. We found no published proof for the other priors. By the K_n route of Step 5 and the case $n = 3$, you need only $K_4 \ge 0$ at equal means $p$ with $s_1 \le s_2$. Write $a = s_1$ and $b = s_2$. A string of signs on a mean lists outcomes in order, so $p^{+-}$ is machine 1's mean after a win and then a loss. Write $M(X, Y) = \max(D_2(X, Y), 0)$ and $N(X, Y) = \max(-D_2(X, Y), 0)$.

**Expansion.** The identity at $n = 3$, applied to both terms of $K_4 = D_3(A^+, B) + D_3(A, B^+)$, gives

```math
\begin{aligned} K_4 = {} & p^+ M(A^{++}, B) + (1 - p^+) M(A^{+-}, B) - p N(A^+, B^+) - (1 - p) N(A^+, B^-) \\ & + p M(A^+, B^+) + (1 - p) M(A^-, B^+) - q^+ N(A, B^{++}) - (1 - q^+) N(A, B^{+-}). \end{aligned}
```

$A^+$ has at least the mean and at most the concentration of both $B^+$ and $B^-$, so the case $n = 2$ removes both $N$ terms with $A^+$. Dropping $(1 - p) M(A^-, B^+) \ge 0$ leaves $K_4 \ge T_a + T_b + T_c$, with

```math
T_a = p^+ M(A^{++}, B) - q^+ N(A, B^{++}), \qquad T_b = (1 - p^+) M(A^{+-}, B) - (1 - q^+) N(A, B^{+-}), \qquad T_c = p \, D_2(A^+, B^+) \ge 0.
```

$T_a$ and $T_b$ each pair a state where machine 1 got some outcomes with the state where machine 2 got them: two wins in $T_a$, a win and then a loss in $T_b$. They are versions of K with a longer offset, at horizon 2, so the formula for $D_2$ settles them.

**The pair T_a.** Since $q^+ \le p^{++}$ (because $a \le 2b$), the formula gives $D_2(A^{++}, B) = p^{++}(p^{+++} - p) + (1 - p^{++})(p^{++-} - p)^+ > 0$ and $D_2(A, B^{++}) = p(p^+ - q^{++})^+ - q^{++}(q^{+++} - p) - (1 - q^{++})(q^{++-} - p)^+$. Let $G$ be their sum. $p^{++-} > p$ and $q^{++-} > p$ exactly when $p < 2/3$.

- If $p < 2/3$, the martingale identity collapses $G$ to $p^{++} - q^{++} + p(p^+ - q^{++})^+ \ge 0$.
- If $p \ge 2/3$, $G = f(a) - f(b) + p(p^+ - q^{++})^+$ with $f(t) = m^{++}(m^{+++} - p)$, a product of two positive functions that fall as $t$ grows. So $G \ge 0$.

Where $N(A, B^{++}) > 0$, $G \ge 0$ gives $M(A^{++}, B) \ge N(A, B^{++})$, and $p^+ \ge q^+$ then gives $T_a \ge 0$.

**Case p ≥ 1/2.** $B^{+-}$ has mean $q^{+-} \le p$ and concentration $b + 2 > a$, so the case $n = 2$ gives $N(A, B^{+-}) = 0$ and $T_b \ge 0$. So $K_4 \ge T_a + T_c \ge 0$.

**Case p < 1/2.** Now $p^{+-} > p$ and $q^{+-} > p$. Let $H = D_2(A^{+-}, B) + D_2(A, B^{+-})$. The formula for $D_2$ gives two forms.

- For $p < 1/3$, the martingale identity gives $H = (p^{+-} - q^{+-}) + p(p^+ - q^{+-}) - p(q^+ - p^{+-})^+$.
- For $1/3 \le p < 1/2$, $H = g(a) - g(b) + p(p^+ - q^{+-}) - p(q^+ - p^{+-})^+$ with $g(t) = m^{+-}(m^{+-+} - p)$, again a product of two positive functions that fall as $t$ grows, since $m < 1/2$.

Both forms are nonnegative. $m^{+-}$ falls as $t$ grows when $m < 1/2$, so $p^{+-} \ge q^{+-}$ and $g(a) \ge g(b)$. Also $p^+ > q^{+-}$. If $q^+ \le p^{+-}$, the last term vanishes. Otherwise the last two terms sum to $p\big((p^+ - q^+) + (p^{+-} - q^{+-})\big) \ge 0$. Where $N(A, B^{+-}) > 0$, $H \ge 0$ gives $M(A^{+-}, B) \ge N(A, B^{+-})$. The weights $1 - p^+ \le 1 - q^+$ point the wrong way, so all you get is $T_b \ge -(p^+ - q^+) N(A, B^{+-})$, and $T_a$ has to cover the rest.

Two upper bounds finish the case. First, $N(A, B^{++}) \le q^{++} - p$, and $D_2(A^{++}, B) = p^{++} - p$ when $p < 2/3$, so

$$T_a \ge p^+(p^{++} - p) - q^+(q^{++} - p) = 2(1 - p)\big(h(a) - h(b)\big), \qquad h(t) = \frac{pt + 1}{(t + 1)(t + 2)}.$$

Second, $N(A, B^{+-}) \le U$, the expected positive part of $q' - p$, where $q'$ is the mean of $B^{+-}$ after one more pull. $U = \frac{1 - 2p}{b + 2}$ for $p < 1/3$, and $U = \frac{(pb + 1)(2 - 3p)}{(b + 2)(b + 3)}$ for $1/3 \le p < 1/2$. With $p^+ - q^+ = \frac{(1 - p)(b - a)}{(a + 1)(b + 1)}$ and $h(a) - h(b) = \frac{(b - a)(pab + a + b + 3 - 2p)}{(a + 1)(a + 2)(b + 1)(b + 2)}$,

$$K_4 \ge T_a - (p^+ - q^+) U \ge \frac{(1 - p)(b - a)}{(a + 1)(b + 1)} \left[\frac{2(pab + a + b + 3 - 2p)}{(a + 2)(b + 2)} - U\right].$$

The bracket is positive.

- For $p < 1/3$, it equals $\frac{2pab + 2pa + a + 2b + 4}{(a + 2)(b + 2)}$.
- For $1/3 \le p < 1/2$, $2(pab + a + b + 3 - 2p) \ge 2(pb + 1)(a + 2)$ because $b \ge 2pb$ and $3 - 2p \ge 2$. Meanwhile $U (a + 2)(b + 2) \le (pb + 1)(a + 2)/3$ because $2 - 3p \le 1$ and $b + 3 \ge 3$.

So $K_4 \ge 0$, and the K_n route gives $D_4 \ge 0$. $\square$

`python invariants.py` checks this step in exact rational arithmetic on 300 equal-means cases, a fifth of them at $p = 1/3$, $1/2$ or $2/3$. It tests the eight-term expansion, each closed form, both forms of $G$ and $H$, $U$ against its definition, and each inequality. Breaking any one of ten checked formulas makes the check fail.

At $n = 5$ the same expansion needs $G$ and $H$ at horizon 3, where $D_3$ has no short closed form. Step 7 handles $n = 5$ to $7$ another way.

## Step 7. An offset family, and n ≤ 7

> **Theorem.** Berry's conjecture holds for $n \le 7$ and all real Beta priors.

Keep equal means $p$ and write $a = s_1 \le b = s_2$. An offset $c = (k, j)$ adds $k$ pseudo-wins and $j$ pseudo-losses, so $A + c = \mathrm{Beta}(pa + k, (1-p)a + j)$, and likewise for $B + c$. Write $|c| = k + j$, $c^+ = (k + 1, j)$ and $c^- = (k, j + 1)$. Call $c$ good when $k \ge p|c|$. The zero offset is good. The means of $A + c$ and $B + c$ are $x_c = \frac{pa + k}{a + |c|}$ and $y_c = \frac{pb + k}{b + |c|}$, and

$$x_c - y_c = \frac{(b - a)(k - p|c|)}{(a + |c|)(b + |c|)},$$

so $x_c \ge y_c$ when $c$ is good. Define

$$F_h(c, d) = D_h(A + c, B + d) + D_h(A + d, B + c).$$

Then $K_n = F_{n-1}((1, 0), 0)$, and $F_1(c, d) = (x_c - y_c) + (x_d - y_d) \ge 0$ for good $c$ and $d$.

> **Lemma F.** Let $h \ge 2$, let $A$ and $B$ have equal means with $a \le b$, and let $c$ and $d$ be good. Then $F_h(c, d) \ge 0$ if two things hold at horizon $h - 1$. First, $F_{h-1} \ge 0$ at $(c, d)$, $(c^+, d)$ and $(d^+, c)$. Second, $F_{h-1}(c^-, d) \ge 0$ if $c^-$ is good, and $D_{h-1}(A + d, B + c^-) \ge 0$ if $c^-$ is bad, with the same for $d^-$ and the roles of $c$ and $d$ swapped.

*Proof.* Write $M(u, v)$ and $N(u, v)$ for $\max(D_{h-1}(A + u, B + v), 0)$ and $\max(-D_{h-1}(A + u, B + v), 0)$. The identity, applied to both terms of $F_h(c, d)$ and grouped by the offset that moves, gives $F_h(c, d) = \Sigma_c + \Sigma_d$ with

$$\Sigma_c = x_c M(c^+, d) + (1 - x_c) M(c^-, d) - y_c N(d, c^+) - (1 - y_c) N(d, c^-),$$

and $\Sigma_d$ the same with $c$ and $d$ swapped. Regrouping,

$$\Sigma_c = y_c\big[M(c^+, d) - N(d, c^+)\big] + (x_c - y_c)\big[M(c^+, d) - N(d, c^-)\big] + (1 - x_c)\big[M(c^-, d) - N(d, c^-)\big].$$

The weights are nonnegative because $c$ is good. A bracket $M(u, v) - N(u', v')$ is nonnegative when $D_{h-1}(A + u, B + v) + D_{h-1}(A + u', B + v') \ge 0$, or when $N(u', v') = 0$.

- The first bracket uses $F_{h-1}(c^+, d) \ge 0$.
- The second uses Berry's Theorem 5.1: a pseudo-win for machine 1 or a pseudo-loss for machine 2 never lowers $D$. So $D_{h-1}(A + c^+, B + d) + D_{h-1}(A + d, B + c^-) \ge F_{h-1}(c, d) \ge 0$.
- The third uses $F_{h-1}(c^-, d) \ge 0$ if $c^-$ is good, and $N(d, c^-) = 0$ if $c^-$ is bad.

$\Sigma_d$ works the same way. $\square$

**Using Lemma F.** Apply Lemma F to $K_n = F_{n-1}((1, 0), 0)$, then to each pair it needs, down to horizon 1. A pair at horizon $h$ has $|c| + |d| \le n - h$. So the only input beyond Lemma F is the bad-branch condition

$$D_h(A + d, B + c^-) \ge 0 \quad \text{for good } c, d \text{ with } c^- \text{ bad}, \quad |c| + |d| \le n - 1 - h, \quad h \le n - 2.$$

$A + d$ has mean at least $p$ and $B + c^-$ has mean below $p$, so the condition holds in three cases:

- at $h = 1$, where $D_1$ is the difference of the means;
- by the conjecture at horizon $h$ when $a + |d| \le b + |c| + 1$, which covers $|d| \le |c| + 1$;
- by Berry's dominance theorem when $p(b - a) \le k_d - k_c$ and $(1 - p)(b - a) \ge j_d - j_c - 1$.

**n = 5.** With $2 \le h \le 3$, the sizes obey $|c| + |d| \le 2$, so the conjecture leaves only $c = 0$ with $|d| = 2$ and $b - a < 1$. Both good offsets of size 2, $(2, 0)$ and $(1, 1)$, meet the dominance test there, since $p(b - a) < 1 \le k_d$ and $j_d \le 1$. So $K_5 \ge 0$, and the K_n route gives the conjecture at $n = 5$.

**n = 6.** Now $h = 2$ also allows $c = 0$ with $|d| = 3$, which the conjecture covers unless $b - a < 2$. Dominance covers $(3, 0)$ and $(2, 1)$. That leaves $d = (1, 2)$, good only when $p \le 1/3$, with $(1 - p)(b - a) < 1$. Take $X = A + (1, 2)$ and $Y = B^-$, with means $x \ge p > y$. The formula for $D_2$ gives $D_2(X, Y) \ge x(x^+ - y) - y(y^+ - x)^+$. This is positive if $y^+ \le x$ and at least $x x^+ - y y^+$ otherwise. Since $y < p$, and $y^+ = \frac{pb + 1}{b + 2}$ falls as $b$ grows when $p < 1/2$, $`y y^+ < p \, \frac{pa + 1}{a + 2}`$. And

```math
x x^+ - p \, \frac{pa + 1}{a + 2} = \frac{(pa + 1)\big((2 - 5p)a + 4 - 12p\big)}{(a + 2)(a + 3)(a + 4)} \ge 0 \quad \text{for } p \le 1/3.
```

So $K_6 \ge 0$, and the conjecture holds at $n = 6$. $\square$

This argument also covers $n \le 4$ again, without the closed forms of Step 6. `python invariants.py` checks Lemma F at $h = 2$ and $3$ in exact rational arithmetic on 400 cases. The check covers the split into $\Sigma_c$ and $\Sigma_d$, the regrouping, the formula for $x_c - y_c$, both monotonicity steps, and the $n = 6$ inequality. Breaking any one of five checked formulas makes the check fail.

**n = 7.** Now $|c| + |d| \le 6 - h$, one more outcome at each horizon than at $n = 6$. The new conditions:

- $h = 4$: $|c| + |d| \le 2$, and $h = 5$: $|c| + |d| \le 1$. Both are covered as at $n = 5$.
- $h = 3$: $|c| + |d| \le 3$. As at $n = 6$ with $h = 2$, only $c = 0$ with $d = (1, 2)$ stays open, now at horizon 3.
- $h = 2$: $|c| + |d| \le 4$. With $c = (1, 0)$, $c^-$ is bad only when $p > 1/2$. The good $d$ of size 3 are then $(3, 0)$ and $(2, 1)$, and dominance covers both, since $b - a < 1$. With $c = 0$ and $|d| = 4$, the conjecture covers $b - a \ge 3$, and dominance covers $(4, 0)$ and $(3, 1)$. Every other split has $|d| \le |c| + 1$. That leaves $d = (2, 2)$ for $p \le 1/2$, and $d = (1, 3)$ for $p \le 1/4$ with $(1 - p)(b - a) < 2$, so $b - a < 8/3$.

So beyond $n = 6$ you need three inequalities. Take $X = A + d$ with mean $x$, and keep $Y = B^-$, with $y = \frac{pb}{b + 1} < p$ and $y^+ = \frac{pb + 1}{b + 2} \le \frac{pa + 1}{a + 2}$ for $p \le 1/2$, as in the case $n = 6$.

**$`D_2(A + (2, 2), B^-) \ge 0`$.** Here $x = \frac{pa + 2}{a + 4} \ge \frac{pa + 1}{a + 2} \ge y^+$, because the first inequality reduces to $a(1 - 2p) \ge 0$. So $D_2(X, Y) \ge x(x^+ - y) > 0$.

**$`D_2(A + (1, 3), B^-) \ge 0`$.** Now $x = \frac{pa + 1}{a + 4}$, and $y^+$ can pass it, so you need $x x^+ \ge y y^+$ and a sharper bound on $y$. $y$ rises with $b$, so $b - a < 8/3$ gives $y < \frac{p(3a + 8)}{3a + 11}$. Together with the bound on $y^+$, $x x^+ \ge y y^+$ follows from $x x^+ \ge \frac{p(3a + 8)}{3a + 11} \cdot \frac{pa + 1}{a + 2}$. The left side minus the right side is $`\frac{(pa + 1)\,\Phi(p)}{(a + 2)(a + 4)(a + 5)(3a + 11)}`$, where

$$\Phi(p) = (pa + 2)(3a + 11)(a + 2) - p(3a + 8)(a + 4)(a + 5).$$

$\Phi$ is linear in $p$ with slope $-(18a^2 + 110a + 160) < 0$, so $\Phi(p) \ge \Phi(1/4) = (6a^2 + 26a + 16)/4 > 0$.

**$`D_3(A + (1, 2), B^-) \ge 0`$ for $`p \le 1/3`$.** Write $X = A + (1, 2)$, with mean $x = \frac{pa + 1}{a + 3}$, and $x_2 = \frac{pa + 2}{a + 4}$ for the mean of $X^+ = A + (2, 2)$. With $M$ and $N$ as in Step 6, the identity at $n = 3$ gives

$$D_3(X, Y) \ge x M(X^+, Y) - y N(X, Y^+) - (1 - y) N(X, Y^-).$$

Three facts finish it.

- $N(X, Y^-) = 0$. $Y^-$ has mean below $p$, and its mean after a win, $\frac{pb + 1}{b + 3}$, is at most $x$, because $\frac{pt + 1}{t + 3}$ falls as $t$ grows when $p \le 1/3$. So the bound of the case $n = 6$ gives $D_2(X, Y^-) > 0$.
- $M(X^+, Y) = x_2 - y$. Here $y^+ \le x_2$, as for $d = (2, 2)$, and both outcomes of $X^+$ leave its mean above $y$, since $\frac{pa + 2}{a + 5} \ge p$ for $p \le 2/5$. The martingale identity collapses $D_2(X^+, Y)$ to $x_2 - y$.
- $N(X, Y^+) \le y^+ - p = \frac{1 - 2p}{b + 2}$. After one more pull $Y^+$ has mean $\frac{pb + 2}{b + 3}$ or $\frac{pb + 1}{b + 3}$, both at least $p$, so $N(X, Y^+) \le \mathrm{E}[(y' - x)^+] \le \mathrm{E}[y'] - p$.

With $x_2 - y \ge x_2 - p = \frac{2(1 - 2p)}{a + 4}$, and $\frac{b}{(b + 1)(b + 2)} < \frac{1}{b + 3} \le \frac{1}{a + 3}$,

```math
D_3(X, Y) \ge x(x_2 - y) - y \, \frac{1 - 2p}{b + 2} \ge (1 - 2p)\left[\frac{2x}{a + 4} - \frac{p}{a + 3}\right] = \frac{(1 - 2p)(pa + 2 - 4p)}{(a + 3)(a + 4)} > 0.
```

So $K_7 \ge 0$, and the conjecture holds at $n = 7$. $\square$

`python invariants.py` checks this case in exact rational arithmetic on 303 cases. Of the 300 random ones, a fifth sit at $p = 1/4$, $1/3$ or $1/2$. The other three have $p \le 1/50$ and $b - a = 21/8$, where $y^+ \le x$ for $d = (1, 3)$, which no random case reaches. For each case the check lists every bad-branch condition that $n = 7$ needs and confirms that $h = 1$, the conjecture, dominance or one of the four open cases covers it: the case of $n = 6$ and the three above. Then it checks each step of the three proofs above, including the identity behind $\Phi$, and $K_7 \ge 0$ and $D_7 \ge 0$. Breaking any one of 18 checked formulas makes the check fail.

**Beyond n = 7.** Step 9 settles $n = 8$ to $11$ with a computer proof. At $n = 11$ one condition reaches 0 at the prior $p = 1/7$, $a = b = 14/3$, and Lemma 4 of Step 9 settles it near that prior. The first one we found to fail is at $n = 12$, where the route needs $D_3(A + (1, 7), B^-) \ge 0$ for $p \le 1/8$. Exact arithmetic gives $D_3 = -2.87 \times 10^{-4}$ at $p = 0.1249$, $a = 3.256$ and $b = 4.188$. So Lemma F, unrolled this way, cannot prove the conjecture for all priors past $n = 11$. With $h < 13$ and offsets of up to 6 outcomes, `invariants.py` found one other case with $D_h(A + d, B + c^-) < 0$, and $F_h(c^-, d) \ge 0$ still held there. $F_h(c, d) \ge 0$ held for all 18,171 good pairs it drew. Taking this route to every $n$ would need a version of Lemma F that also covers pairs with one bad offset.

## Step 8. Needed triples, and a reduction for every n

Lemma F asks for its conditions at every pair it reaches, but most of those pairs never matter. In its proof, a bracket whose $N$ term is zero is nonnegative on its own, so a pair below a bracket matters only where that $N$ term is positive.

**Needed triples.** Fix $n$, $p$, $a$ and $b$. The triple $(n - 1, (1, 0), 0)$ is needed if $D_{n-1}(A, B^+) < 0$, the only case in which Step 5 uses $K_n$. If $(h, c, d)$ is needed and $h \ge 2$, then for $(u, v) = (c, d)$ and for $(u, v) = (d, c)$:

- $(h - 1, u^+, v)$ is needed if $D_{h-1}(A + v, B + u^+) < 0$;
- $(h - 1, u, v)$ is needed if $D_{h-1}(A + v, B + u^-) < 0$, and so is $(h - 1, u^-, v)$ if $u^-$ is good;
- $(h - 1, c, d)$ is needed if the HM step below is used at $(h, c, d)$.

Both offsets of a needed triple are good. Every needed triple also satisfies $D_h(A + d, B + c) \le 0$, those of the third rule given HM. The first triple and those of the first two rules satisfy it strictly. For the first triple and the first two rules, this is the rule's own condition or follows from it by Berry's Theorem 5.1, since $B + u^-$ has one more pseudo-loss than $B + u$. For the third rule it is what HM gives in the HM step.

> **Lemma N.** Let $h \ge 2$. Suppose $F_{h-1} \ge 0$ at every needed triple of horizon $h - 1$, and every needed $(h, c, d)$ satisfies, for both choices of $(u, v)$, $D_{h-1}(A + v, B + u^-) \ge 0$ whenever $u^-$ is bad. Then $F_h \ge 0$ at every needed triple of horizon $h$.

*Proof.* Take the three brackets of each $\Sigma$ in the proof of Lemma F. A bracket whose $N$ term is zero is at least zero. Otherwise the bracket is at least $F_{h-1}$ at a triple that the first two rules make needed, or else $u^-$ is bad, and then the assumption makes the $N$ term zero. $\square$

**Bad-branch conditions.** Each condition $D_{h-1}(A + v, B + u^-) \ge 0$ compares $A + v$, whose mean is at least $p$, with $B + u^-$, whose mean is below $p$. Four cases cover them.

1. If $a + |v| \le b + |u| + 1$, then $A + v$ has no more data than $B + u^-$, and the conjecture at horizon $h - 1 < n$ gives the condition.
2. If, after the same $i$ wins and $j$ losses are added to both $A + v$ and $B + u^-$, for every $i + j \le h - 2$, the posterior mean of $A + v$ is at least that of $B + u^-$, then Berry and Fristedt (1985, Corollary 4.3.7) give it.
3. Otherwise, if $u = d$ and $v = c$, the HM step gives it.
4. Otherwise $u = c$ and $v = d$. Call this a corner condition. It is open.

**HM.** Let machine $X$ carry more data than machine $Y$ by more than one observation: $s_X > s_Y + 1$. HM says that $D_h(Y, X) \le 0$ implies $D_{h-1}(Y, X) \le 0$. If the better-informed machine is at least as good a first pull at horizon $h$, it stays so at horizon $h - 1$. The tests below check the form with $D_h(Y, X) < 0$. The two forms are equivalent: $D_h$ is continuous and strictly monotone in the mean of $X$ (Berry and Fristedt 1985, Theorem 4.3.6), so a tie can be broken by a small change of that mean. The same statement is false at a gap of 1/10, and searches found it failing at gaps up to 0.3 (see [What failed](#what-failed)).

**The HM step.** In case 3, $a + |c| > b + |d| + 1$. So $B + c$ has more data than $A + d$ by $(b - a) + |c| - |d| > 2(b - a) + 1 \ge 1$. The triple satisfies $D_h(A + d, B + c) \le 0$, and HM gives $D_{h-1}(A + d, B + c) \le 0$. The third rule makes $(h - 1, c, d)$ needed, so $F_{h-1}(c, d) \ge 0$ at the level below. Hence $D_{h-1}(A + c, B + d) \ge 0$, and Theorem 5.1 gives $D_{h-1}(A + c, B + d^-) \ge D_{h-1}(A + c, B + d) \ge 0$.

> **Conditional theorem.** Assume HM. (i) Berry's conjecture holds whenever $s_2 > s_1 + 1$. (ii) If every corner condition also holds, the conjecture holds for every $n$ and all priors.

*Proof.* (i) Take $Y$ as machine 1 and $X$ as machine 2. If $D_h(Y, X) < 0$, HM applied $h - 1$ times gives $D_1(Y, X) = p - q \le 0$. So $p > q$ gives $D_h \ge 0$ at every $h$, and $p = q$ follows by continuity in $q$.

(ii) Induction on $n$. By Step 5, horizon $n$ needs $K_n \ge 0$ at equal means wherever $D_{n-1}(A, B^+) < 0$. Start from $F_1 \ge 0$ and go up one horizon at a time. At horizon $h$, the four cases settle the bad-branch conditions of the needed triples: case 1 by the induction on $n$, case 2 by Corollary 4.3.7, case 3 by HM and $F_{h-1} \ge 0$ one level down, and case 4 by assumption. Lemma N then gives $F_h \ge 0$ at horizon $h$. At $h = n - 1$ this is $K_n \ge 0$. $\square$

Part (i) is close to a restatement: HM for every mean of $X$ contains the conjecture for $s_2 > s_1 + 1$, so HM is at least as hard to prove there. The gain is in part (ii). It reaches gaps of 1 or less, where the statement of HM is false at a gap of 1/10, and it uses HM only at gaps above 1. By part (i), the corner conditions matter only when $s_2 - s_1 \le 1$.

**Evidence.** `python large_n.py` builds the needed triples for 3,250 random cases and sorts every bad-branch condition. It draws $p$ uniformly from 0.03 to 0.97, $a$ as 0.05 plus an exponential with mean 3, and $b - a$ as an exponential with mean 2. The output is in [`results/large-n.txt`](results/large-n.txt).

| | $n = 8$ to 16 | $n = 17$ to 20 |
|---|---|---|
| cases | 3,000 | 250 |
| needed triples | 726,979 | 304,943 |
| conditions settled by the conjecture | 34,816 | 4,010 |
| settled by Berry's criterion | 213,832 | 62,599 |
| settled by the HM step | 6,965 | 4,247 |
| corner conditions | 10 | 13 |
| conditions with a negative value | 0 | 0 |
| needed triples with $F_h(c, d) < 0$ | 0 | 0 |

$D_n \ge 0$ held in every case. At every HM step, the first two rules had already made $(h - 1, c, d)$ needed, so the third rule added nothing. The sign condition of that triple is the conclusion of HM, so the HM steps are not a separate test of HM. The tie-mean run below tests HM directly. Every corner condition had $c = (1, 0)$, so $c^- = (1, 1)$ is bad and $p > 1/2$, and every one had $b - a \le 1$. There $A + d$ had at least 2.7 more data than $B + c^-$, and $D_h(A + d, B + c^-) \ge 0$ held one horizon up. HM would turn that inequality into the corner condition, but the inequality has no proof either. In 250 more cases with gaps from 1 to 3, the tie mean $\mu_h$ of [What failed](#what-failed) never fell for $h \le 20$.

The case of Step 7 that fails at $n = 12$ does not reach a needed triple. With those values of $p$, $a$ and $b$, all 659 needed triples have their conditions settled, none of them negative, and $D_3(A + (1, 7), B^-) < 0$ is never asked for.

## Step 9. n ≤ 11 by a computer proof

> **Theorem.** Berry's conjecture holds for $n \le 11$ and all real Beta priors.

*Proof.* Induction on $n$, starting from Step 7. By Step 7, horizon $n$ needs only the bad-branch conditions

$$D_h(A + d, B + e) \ge 0, \quad e = c^- \text{ bad}, \quad c, d \text{ good}, \quad |c| + |d| \le n - 1 - h, \quad 2 \le h \le n - 2,$$

since $D_1$ is the difference of the means. `python boxes.py 8 9 10 11` proves each condition in about 8 minutes, and stops with an error if a box stays open. Fix a shape $(h, c, d)$ and write $b = a + t$ with $t \ge 0$. The shape applies for $p$ in $\big(k_c/|e|, \min(k_c/|c|, k_d/|d|)\big]$, with $k/0$ read as 1. Four rules settle it.

- **Conjecture.** If $|d| \le |e|$, or $t \ge |d| - |e|$, then $A + d$, with mean at least $p$, has no more data than $B + e$, with mean below $p$. The conjecture at horizon $h \le n - 2$ gives the condition. So $t$ runs over $[0, |d| - |e|]$.
- **Lemma 2.** If $h = 2$ and $c = 0$, Lemma 2 below gives the condition for every $a$ and $t$.
- **Berry's criterion.** Let $x_{sf}$ and $y_{sf}$ be the posterior means of $A + d$ and $B + e$ after $s$ wins and $f$ losses. If $x_{sf} \ge y_{sf}$ whenever $s + f \le h - 1$, Corollary 4.3.7 of Berry and Fristedt (1985) gives the condition. With denominators cleared, $x_{sf} - y_{sf}$ has the sign of a polynomial $g$ that is affine in each of $p$, $a$ and $t$, so $g \ge 0$ at the 8 corners of a box gives $g \ge 0$ on the whole box. The coefficient of $a$ in $g$ is $(k_d - p|d|) - (k_e - p|e|)$ for every $s$ and $f$. It is positive, because $d$ is good and $e$ is bad. The boxes also include the end $p = k_c/|e|$, where $e$ is balanced; there $d$ is strictly good, since $p < k_d/|d|$, so the coefficient is still positive. So past an explicit $a_{\max}$, $g > 0$ for every $p$ and $t$ in range, and the boxes need to cover only $0 \le a \le a_{\max}$.
- **Corner value.** Raising $\alpha$ or lowering $\beta$ raises every posterior mean of a Beta prior. So $D_h$ rises with machine 1's $\alpha$ and machine 2's $\beta$, and falls with the other two (Berry and Fristedt 1985, Theorem 4.3.6). On the box $p_0 \le p \le p_1$, $a_0 \le a \le a_1$, $t_0 \le t \le t_1$,

$$D_h(A + d, B + e) \ge D_h\Big(\mathrm{Beta}\big(p_0 a_0 + k_d,\ (1 - p_0) a_1 + j_d\big),\ \mathrm{Beta}\big(p_1 (a_1 + t_1) + k_e,\ (1 - p_1)(a_0 + t_0) + j_e\big)\Big).$$

The script rounds the four parameters on the right to doubles, each in the direction that lowers $D_h$, so the bound still holds, and computes $D_h$ there in floating point. By Lemma R below, a float value of at least $\tau = 10^{-10}$ proves the box and a value at most $-\tau$ fails it. A value in between is recomputed in exact rationals. The script evaluates $g$ the same way. Its float error is at most $9u/(1 - 9u)$ times the sum of the absolute values of its four terms, which is below $4X^2$ with $X = 1 + a + t + |d| + |e| + 2h$, so a float value beyond $10^{-12} X^2$ has the right sign, and closer values are recomputed exactly.

Each shape starts as one box. A box passes when $g \ge 0$ at its corners for every $s + f \le h - 1$, or when its corner value is at least 0. Otherwise it splits into 8 halves, down to a depth of 12. A box that still fails there stays open. No box stays open for $n \le 10$. At $n = 11$ one shape also uses Lemma 4 below, and no box stays open. $\square$

> **Lemma 2** (named for its horizon). If $Z$ has mean $z \ge p$, then $D_2(Z, B^-) \ge 2p/((b + 1)(b + 2)) > 0$, whatever $`Z`$'s concentration.

*Proof.* With $z'$ and $w'$ the posterior means after one pull, $D_2(Z, W) = E(z' - w)^+ - E(w' - z)^+$. Take $W = B^-$, with mean $w = pb/(b + 1)$. A loss gives $w^- < w < p \le z$, and a win gives $w^+ = (pb + 1)/(b + 2)$, so $E(w' - z)^+ = w(w^+ - z)^+$. Also $E(z' - w)^+ \ge z - w$. The bound $z - w - w(w^+ - z)^+$ rises with $z$, and at $z = p$ it equals

$$\frac{p}{b + 1} - \frac{pb}{b + 1} \cdot \frac{(1 - 2p)^+}{b + 2} \ge \frac{p}{b + 1}\Big(1 - \frac{b}{b + 2}\Big) = \frac{2p}{(b + 1)(b + 2)}. \qquad \square$$

> **Lemma R.** Let $u = 2^{-53}$. If $h \le 12$ and the four parameters are doubles, the floating-point value of $D_h$ in `float_advantage` is within $3 \times 10^{-13}$ of $D_h$.

*Proof.* Each operation on doubles is rounded to nearest, with relative error at most $u$, and Numba compiles the function without fast-math. Let $\varepsilon_r$ bound the error of every value with $r$ pulls left, so $\varepsilon_0 = 0$. A posterior mean takes five roundings, so its error is at most $5.1u$, and $1 - x$ then has error at most $6.2u$. Each $Q = x(1 + V^+) + (1 - x)V^-$ adds four roundings on terms of size at most $r$, and the errors of $x$ and $1 - x$ enter multiplied by values at most $r$, so $\varepsilon_r \le (1 + 6u)\varepsilon_{r-1} + 15.3ur$. Hence $`\varepsilon_h \le 7.7u\,h(h + 1) < 1.4 \times 10^{-13}`$, and the root values $Q_1$ and $Q_2$ each have error at most $\varepsilon_h$, so their difference is within $2\varepsilon_h + uh < 3 \times 10^{-13}$. $\square$

| | $n = 8$ | $n = 9$ | $n = 10$ | $n = 11$ |
|---|---|---|---|---|
| shapes | 117 | 210 | 353 | 566 |
| settled by Lemma 2 | 14 | 20 | 27 | 35 |
| shapes that needed corner values | 3 | 8 | 17 | 32 |
| boxes | 6,582 | 89,504 | 665,593 | 4,125,468 |
| open boxes | 0 | 0 | 0 | 0 |
| smallest corner value used | $1.4 \times 10^{-6}$ | $5.7 \times 10^{-7}$ | $1.3 \times 10^{-8}$ | $9.7 \times 10^{-10}$ |
| time for the proof alone | 1 s | 7 s | 57 s | 402 s |

Most of the shapes that needed corner values have $c = 0$, so they read $D_h(A + d, B^-) \ge 0$, the family of Step 7's three hand proofs. For $n \le 10$ the one exception is $D_3(A + (3, 2), B + (1, 1))$ at $n = 10$, for $1/2 < p \le 3/5$. At $n = 11$ there are four: $D_3$ and $D_4$ of $(A + (3, 2), B + (1, 1))$ in the same range of $p$, $D_2(A + (4, 3), B + (1, 1))$ for $1/2 < p \le 4/7$ and $D_3(A + (2, 3), B + (1, 2))$ for $1/3 < p \le 2/5$. At each $n$, $D_3(A + (1, n - 5), B^-)$ for $p \le 1/(n - 4)$ has the smallest corner value and needs the most boxes, 337,305 at $n = 10$. The output is in [`results/boxes.txt`](results/boxes.txt). In one-off runs a second search, written separately with another formula for $D_h$ and not in this repository, gave the same number of boxes at each $n$ from 8 to 11 and left none open.

Five checks guard the method, and the script stops if any fails. First, the condition that fails at $n = 12$, $D_3(A + (1, 7), B^-)$, must not pass. At depth 5 the script leaves 3,582 of its 5,857 boxes open, among them every box around the exact negative value of Step 7. Second, the polynomial $g$ must equal the cross-multiplied difference of the posterior means at 300 random points. The data must reach $s + f = h - 1$: $\mathrm{Beta}(5, 5)$ against $\mathrm{Beta}(0.49, 0.51)$ has ordered means and $D_2 < 0$, and the criterion must reject it. And at a point where $g = 0$ exactly but its float value is negative, the criterion must hold. Third, in 300 random boxes, the worst corner must have machine 1's $\alpha$ and machine 2's $\beta$ at most, and the other two parameters at least, their values at all 8 vertices, and $D_h$ must move the right way as each corner parameter grows. Fourth, in 300 random boxes of $n = 11$ shapes, the rounding must not raise $D_h$, `float_advantage` must agree with exact rationals within $10^{-12}$, and at a tie between two equal machines the corner value must come from exact rationals. Fifth, Lemma 2's bound must hold at 400 random priors, in exact rationals. Nineteen deliberate errors in the code each made a check fail: four in $g$ or the range of data, five in the worst corner, four in the rounding, three in `float_advantage`, one in the threshold $\tau$, and two in Lemma 2.

**n = 11 and the end of the route.** At $n = 11$ every condition but one passes. The exception, $D_3(A + (1, 6), B^-)$ for $p \le 1/7$, leaves 134,384 boxes open, because it equals 0 exactly at $p = 1/7$, $a = 14/3$, $t = 0$, where $A + (1, 6) = \mathrm{Beta}(5/3, 10)$ and $B^- = \mathrm{Beta}(2/3, 5)$. A box around that point has a negative worst corner, and Berry's criterion fails there: after two wins the means are $11/41$ and $8/23$. So no box around it can pass. The family $d = (1, m)$ at $p = 1/(m + 1)$ and $t = 0$ explains both this zero and the failure at $n = 12$. There $A + d$ has mean exactly $p$. Near the points discussed below, the four comparisons inside $D_3$ stay fixed, and the identity of Step 2 reduces to

$$D_3 = L + (1 - p) \max(-\varphi, 0), \quad L = \frac{2(m + 1) - (m - 3)a}{(m + 1)^2 (a + 1)(a + 2)}, \quad \varphi = \frac{2(m + 1)^2 + (m + 1)a - m a^2}{(m + 1)^2 (a + 1)(a + 2)(a + m + 2)}.$$

$L$ changes sign at $a_L = 2(m + 1)/(m - 3)$, and $\varphi$ at $a_\varphi = (m + 1)(1 + \sqrt{8m + 1})/(2m)$. If $a_\varphi < a_L$, as at $m = 5$, then $D_3 > 0$ near $a_L$. If $a_\varphi > a_L$, as at $m = 7$, then $D_3 = L < 0$ just above $a_L$: $D_3 = -2.0 \times 10^{-4}$ at $a = 4.1$. The two points meet exactly when $8m(m - 1)(m - 6) = 0$, so only at $m = 6$, which is $n = 11$. A one-off check in exact rationals, not part of any script, confirmed the formula at $m = 5$, 6 and 7 for seven values of $a$ each, from $a_L - 1/2$ to $a_L + 1/2$. So boxes prove $n = 10$, the route touches 0 at $n = 11$, and it fails at $n = 12$. Proving $n = 11$ this way needs a separate argument near that point, and Lemma 4 gives one.

> **Lemma 4** (for the zero at $n = 11$). Let $Z = A + (1, 6)$ and $W = B^-$, with $1/7 - 1/50 \le p \le 1/7$, $0 \le t \le 1$, $a > 0$ and $-2 \le a - (14/3 - 3t) \le 3$. Then $D_3(Z, W) \ge 0$.

*Proof.* Write $z$, $z^+$ and $z^-$ for the mean of $Z$ and its means after a win and after a loss, and $w$, $w^\pm$ and $w^{+\pm}$ for those of $W$. With $M_2 = \max(D_2, 0)$ and $N_2 = \max(-D_2, 0)$, the identity of Step 2 gives

$$D_3 = z M_2(Z^+, W) + (1 - z) M_2(Z^-, W) - w N_2(Z, W^+) - (1 - w) N_2(Z, W^-).$$

Since $p \le 1/7$, $z = (pa + 1)/(a + 7) \ge p$. $W^-$ is $B$ after two losses, with mean $w^- = pb/(b + 2)$, and the argument of Lemma 2 gives $D_2(Z, W^-) \ge z - w^- - w^-(w^{-+} - z)^+$. This bound rises with $z$, and at $z = p$ it equals

$$\frac{2p}{b + 2} - \frac{pb}{b + 2} \cdot \frac{(1 - 3p)^+}{b + 3} > 0.$$

So $N_2(Z, W^-) = 0$. Six comparisons hold on the box $[1/7 - 1/50, 1/7] \times [0, 14/3 + 3] \times [0, 1]$, which contains the region, since $a > 0$ there: $w^+ \ge z^+$, $w^{++} \ge z$, $w^{+-} \ge z$, $w^+ \ge z^-$, $w^- \le z^-$ and $w^- \le z^+$. Each compares a mean of $Z$ with a mean of $W$. With denominators cleared it is affine in each of $p$, $a$ and $t$, so `boxes.py` checks it at the 8 corners. Jensen's inequality gives $D_2(X, Y) \ge x - y - y(y^+ - x)^+ - (1 - y)(y^- - x)^+$, and with the comparisons

$$M_2(Z^+, W) \ge z^+ - w - w(w^+ - z^+), \qquad M_2(Z^-, W) \ge \max(0, G), \qquad G = z^- - w - w(w^+ - z^-).$$

Since $w^{++} \ge z$ and $w^{+-} \ge z$, $-D_2(Z, W^+) \le w^+(w^{++} - z) + (1 - w^+)(w^{+-} - z) = w^+ - z$, and $w^+ \ge z^+ > z$, so $N_2(Z, W^+) \le w^+ - z$. Hence $D_3 \ge \max(L_1, L_2)$, where

$$L_1 = z\big(z^+ - w - w(w^+ - z^+)\big) + w(z - w^+), \qquad L_2 = L_1 + (1 - z)G.$$

Over the positive denominator $(a + 7)(a + 8)(a + t + 1)(a + t + 2)$, $L_1$ and $L_2$ have polynomial numerators $P_1$ and $P_2$ of degree 6 and 5. Put $p = 1/7 - y_0/50$ and $t = y_2$. With $a = 14/3 - 3t + 3y_1$, $P_1$ has nonnegative Bernstein coefficients on the unit cube in $y$. With $a = 14/3 - 3t - 2y_1$, $P_2$ has them too. `boxes.py` computes both sets in exact rationals: 64 and 48 coefficients, each set with a single zero, at the vertex $y = 0$, which is the zero of $D_3$. Every point of the region lies on one of the two sides, so $D_3 \ge 0$ there. $\square$

At $p = 1/7$ and $t = 0$, $L_2$ is the $L$ of the family formula above at $m = 6$, and $L_1 = L - (1 - p)\varphi$. The split along $a = 14/3 - 3t$ follows the picture at the zero: $L_1$ rises with $a$ and $L_2$ falls. Swapping the two sides makes both certificates fail, and so does using $P_1$ on both sides. `boxes.py` asserts all three.

`boxes.py` lets a box of the shape $D_3(A + (1, 6), B^-)$ pass when it lies inside the region of Lemma 4. The region is convex, so a box lies in it when its 8 corners do. With that rule the shape takes 1,506,417 boxes: Lemma 4 settles 12,633 of them, Berry's criterion 16,576 and corner values 1,288,906, the smallest corner value used is $9.7 \times 10^{-10}$, and none stays open. The run took 167 s. The other 565 shapes of $n = 11$ do not use the new rule. They ran in six parts at below-normal priority, 235 s in all, and took 2,619,051 boxes with none open. The largest, $D_4(A + (1, 5), B^-)$, took 1,203,337 boxes and 103 s. The output is in [`results/boxes-eleven.txt`](results/boxes-eleven.txt). An independent review found Lemma 4 sound after text fixes, and no human expert has checked it.

A sixth check, `lemma4_check`, guards the lemma's code. The certificate must hold, and fail with the two sides swapped or with $P_1$ on both. Another shape must not use the lemma. $P_1$ and $P_2$ must equal $L_1$ and $L_2$ computed from the posterior means on a $6 \times 6 \times 6$ grid of rationals; both sides have degree at most 4 in each variable, so this proves the two polynomials equal. The Bernstein coefficients must reproduce both polynomials at 20 random points. At 200 random points of the region, exact $D_3$ must be at least $\max(L_1, L_2)$, the six comparisons must hold, the point must lie in the box of the comparisons, and the sheared polynomial must equal $P_1$ or $P_2$. And the region test must agree with the region's definition at the vertices of 200 random boxes. Twenty planted errors each made the check fail: five in the numerators, four in the Bernstein step, two in the change of variables, three in the comparisons, five in the region test, and one that used the lemma for every shape. An independent review added three of them.

## Step 10. Every n, when s2 − s1 ≥ n − 6

> **Theorem.** For every horizon $n$, Berry's conjecture holds whenever $s_2 - s_1 \ge \max(0, n - 6)$.

Put the other way round: if $p \ge q$ and machine 2 has $\Gamma = s_2 - s_1 \ge 0$ more data, the conjecture holds at every horizon $n \le \Gamma + 6$, and with Step 9 at every $n \le \max(11, \Gamma + 6)$. At equal means, Berry's dominance theorem needs $s_1 = s_2$, and Zhang and Wu need $p \ge (n - 1)/n$. This theorem needs neither.

The proof uses Lemma 2 of Step 9 and one more closed-form lemma at horizon 3. As in Step 5, $B = \mathrm{Beta}(pb, (1 - p)b)$, and $B^-$ is $B$ after a loss.

> **Lemma 3.** If $Z$ has mean $z \ge p$ and at most $b + 2$ data, one more than $B^-$, then $D_3(Z, B^-) > 0$.

*Proof.* Lowering $z$ with $s_Z$ fixed lowers machine 1's $\alpha$ and raises its $\beta$, which lowers $D_3$ (Berry and Fristedt 1985, Theorem 4.3.6). So take $z = p$ and $Z = \mathrm{Beta}(ps, (1 - p)s)$ with $s \le b + 2$. Write $W = B^-$, and $w = pb/(b + 1)$, $w^+ = (pb + 1)/(b + 2)$ and $z^+ = (ps + 1)/(s + 1)$ for the means of $W$, $W^+$ and $Z^+$. The identity of Step 2, with $M_2 = \max(D_2, 0)$ and $N_2 = \max(-D_2, 0)$, gives

```math
D_3(Z, W) = p\,M_2(Z^+, W) + (1 - p)\,M_2(Z^-, W) - w\,N_2(Z, W^+) - (1 - w)\,N_2(Z, W^-).
```

$W^-$ is $B$ after two losses. Since $W = \mathrm{Beta}(w(b + 1), (1 - w)(b + 1))$ and $z = p > w$, Lemma 2 with $w$ for $p$ and $b + 1$ for $b$ gives $D_2(Z, W^-) > 0$, so the last term vanishes. The proof of Lemma 2 with $Z^+$ for $Z$ gives $D_2(Z^+, W) \ge z^+ - w - w(w^+ - z^+)^+$.

If $p \ge 1/2$, then $w^+ \le p$, and $W^+$ has $b + 2 \ge s$ data, so the case $n = 2$ of Step 5 gives $D_2(Z, W^+) \ge 0$. Then $`D_3 \ge p\,D_2(Z^+, W) > 0`$ by Lemma 2.

If $p < 1/2$, then $z^- < p < w^+$. After a win, $W^+$ has mean $(pb + 2)/(b + 3) > p$, and after a loss $(pb + 1)/(b + 3) = p + (1 - 3p)/(b + 3)$. So

$$N_2(Z, W^+) = \Big(\frac{E}{b + 3} - p(z^+ - w^+)^+\Big)^+, \qquad E = w^+(2 - 3p) + (1 - w^+)(1 - 3p)^+.$$

The term in $Z^-$ is at least 0. Dropping it,

$$D_3 \ge S = p\big(z^+ - w - w(w^+ - z^+)^+\big) - w\Big(\frac{E}{b + 3} - p(z^+ - w^+)^+\Big)^+.$$

$S$ rises with $z^+$, and $z^+$ falls as $s$ grows, so take $s = b + 2$. There $z^+ - w = (b + 1 + 2p)/((b + 1)(b + 3))$ and $z^+ - w^+ = (p(b + 4) - 1)/((b + 2)(b + 3))$. The last bracket is positive there. Times $(b + 2)(b + 3)$ it equals $E(b + 2)$ if $z^+ \le w^+$, and otherwise $(1 - 2p - p^2)b + 3 - 5p - 4p^2$ for $p < 1/3$ and $2(1 - 2p)(pb + p + 1)$ for $1/3 \le p < 1/2$. So $S = p(z^+ - w) + pw(z^+ - w^+) - wE/(b + 3)$, whichever of $z^+$ and $w^+$ is larger. With $w = pb/(b + 1)$ this gives

```math
\frac{(b + 1)(b + 2)(b + 3)}{p}\,S = \begin{cases} p^2 b^2 + 4p^2 b + 2p b^2 + 7pb + 4p + 2, & p < 1/3, \\ (1 - 2p + 4p^2)\,b^2 + (1 + 2p)^2\,b + 2 + 4p, & 1/3 \le p < 1/2. \end{cases}
```

Both are positive. $\square$

The bound on the data is sharp: at $p = 3/200$ and $b = 19/4$, with $Z = \mathrm{Beta}(ps, (1 - p)s)$, $D_3(Z, B^-)$ is $+1.6 \times 10^{-4}$ when $Z$ has one more datum than $B^-$ and $-5.9 \times 10^{-5}$ when it has two, in exact arithmetic. `python invariants.py` checks Lemma 3 in exact rationals on 3,000 random cases: the sign of $D_3$, the bound $D_3 \ge S$, and at $s = b + 2$ the sign of the last bracket and both polynomials. It also requires $D_3 < 0$ at the sharpness point with two extra data. Three deliberate errors each made the check fail: a wrong coefficient in a polynomial, the sharpness point moved to one extra datum, and $S$ without its term $w(w^+ - z^+)^+$.

*Proof of the theorem.* Induction on $n$. For $n \le 6$ the condition reads $s_2 \ge s_1$, which Steps 5 to 7 cover. Take $n \ge 7$, assume the theorem below $n$, and take priors with $p \ge q$ and $s_2 - s_1 \ge n - 6$, which is positive. Step 5 moves machine 2 to mean $p$ without changing $s_2$, so take equal means, with $a = s_1$, $b = s_2$ and $b - a \ge n - 6$. The K_n route of Step 5 then needs three facts.

- $D_{n-1}(A, B^-) \ge 0$. $B^-$ has a mean below $p$ and $b - a + 1 \ge (n - 1) - 6$ more data than $A$, so the theorem at $n - 1$ applies.
- $D_{n-1}(A^+, B) \ge 0$. $A^+$ has a mean above $p$, and $B$ has $b - a - 1 \ge (n - 1) - 6 \ge 0$ more data than $A^+$, so the theorem at $n - 1$ applies again.
- $K_n \ge 0$. By Step 7, Lemma F gives it from the bad-branch conditions $D_h(A + d, B + c^-) \ge 0$, where $c$ and $d$ are good, $c^-$ is bad, $|c| + |d| \le n - 1 - h$ and $2 \le h \le n - 2$. If $h = 2$ and $c = 0$, Lemma 2 gives the condition. If $h = 3$ and $c = 0$, then $|d| \le n - 4$, so $A + d$ has at most $a + n - 4 \le b + 2$ data, and Lemma 3 gives it. Otherwise $A + d$ has a mean of at least $p$, and $B + c^-$ has a mean below $p$ and more data than $A + d$ by

$$(b - a) + |c| + 1 - |d| \ge (n - 6) + |c| + 1 - (n - 1 - h - |c|) = h - 4 + 2|c|.$$

This is at least $h - 4$ when $h \ge 4$, and at least 0 when $h \le 3$ and $c \ne 0$. Since $h - 4 \ge \max(0, h - 6)$, the theorem at horizon $h < n$ gives every condition. $\square$

Four places leave no slack. Lemma 3 is used at its limit when $h = 3$, $c = 0$ and $|d| = n - 4$. The gap is exactly 0 at $h = 2$ with $c = (1, 0)$ and $|d| = n - 4$, and at $h = 4$ with $c = 0$ and $|d| = n - 5$. And $D_{n-1}(A^+, B)$ has gap exactly $(n - 1) - 6$. A one-off enumeration of the conditions for $n = 7$ to $30$, not part of any script, confirms that Lemma 2, Lemma 3 or a gap of at least $\max(0, h - 6)$ settles every condition. Going on to $n - 7$ would need new lemmas at $h = 2$, 3 and 4 for negative gaps, and Lemma 3 itself fails with two extra data. Step 9 already covers $n \le 11$ for all priors, so the new cases are $n \ge 12$. HM would give the conjecture at every $n$ once $s_2 > s_1 + 1$ (Step 8). This theorem gets a weaker version of that unconditionally: the required gap grows with $n$, but nothing is assumed.

## Step 11. Every pair of priors, once n is large

> **Theorem.** Let $b_1 < b_2$ and $r = b_1/(1 + b_2)$. There are constants $0 < c \le C$ and $N$, which depend only on $a_1, b_1, a_2, b_2$, such that
> ```math
> c\,n^{-r} \le D_n(A, B) \le C\,n^{-r} \quad \text{for every } n \ge N.
> ```

With many pulls left, the machine with fewer pseudo-losses is the better first pull, whatever $a_1$ and $a_2$ are. Berry (1972, p. 892) conjectured this as Conjecture A, for a wider class of priors: for large $n$, $D_n$ has the sign of $b_2 - b_1$. For $b_1 > b_2$ swap the machines and use $D_n(A, B) = -D_n(B, A)$. $N$ has to depend on $a_1$ and $a_2$: at a fixed $n$, a large enough $a_2$ makes machine 2 the better first pull. The theorem does not cover $b_1 = b_2$. There $D_n$ has the sign of $a_1 - a_2$ at every $n$, by Lemma D or Berry's Theorem 6.5. Kelly (1981) proved the matching rule, "least failures", for discounted rewards as the discount factor tends to 1. We found no published proof for a fixed number of pulls.

> **Corollary.** For each pair of priors with $p \ge q$ and $s_1 \le s_2$ there is an $N$ such that $D_n(A, B) \ge 0$ for every $n \ge N$.

*Proof.* $b_1 = (1 - p)s_1 \le (1 - q)s_2 = b_2$. If $b_1 < b_2$, the theorem applies. If $b_1 = b_2$, then $p = q$ and $s_1 = s_2$, so the priors are equal and $D_n = 0$. $\square$

So a fixed pair of priors can violate Berry's conjecture at only finitely many horizons. This does not prove the conjecture: the proof gives no usable value of $N$, and no bound on $N$ as $B$ approaches $A$.

```mermaid
flowchart LR
    E["Lemma E<br/>reorder the pulls"] --> U["Lemma U<br/>an optimal strategy<br/>seldom neglects<br/>a machine"]
    E --> L["Lower bound<br/>on D_n"]
    U --> L
    E --> H["Upper bound<br/>on D_n"]
    U --> H
    L --> C["Berry's conjecture<br/>for n ≥ N(A, B)"]
```

Write $\theta_1$ and $\theta_2$ for the two win rates, and $\eta = 1 - \theta_1$ and $\zeta = 1 - \theta_2$ for the loss rates, so $\eta \sim \mathrm{Beta}(b_1, a_1)$ and $\zeta \sim \mathrm{Beta}(b_2, a_2)$. Think of each machine's results as a stack fixed in advance, from which each pull takes the next card. The proof uses one fact about Beta priors throughout: if $\eta \sim \mathrm{Beta}(\beta, \alpha)$ with $\alpha, \beta > 0$, there are constants $0 < c \le C$ with $c x^\beta \le \mathrm{P}(\eta \le x) \le C x^\beta$ for $0 < x \le 1$.

### Reordering pulls

> **Lemma E.** Take any state with $m$ pulls left and any strategy $\pi$, and let $N$ be the number of times $\pi$ pulls machine 1. Let $T$, with $0 \le T \le m$, be a stopping time of machine 1's own results. Some strategy $\rho$ pulls machine 1 first $T$ times in a row and earns $\mathrm{E}\left[(T - N)^+(\theta_1 - \theta_2)\right]$ more than $\pi$.

*Proof.* $\rho$ pulls machine 1 $T$ times and then follows $\pi$ from the start. Whenever $\pi$ asks for a result of machine 1 that $\rho$ already holds, $\rho$ uses it and spends no pull. $\rho$ stops after $m$ pulls. After $\pi$ has asked for $i$ results of machine 1 and $j$ of machine 2, $\rho$ has made $\max(i, T) + j$ pulls. If $N \ge T$, $\rho$ ends with the same counts as $\pi$. If $N < T$, $\rho$ runs out of pulls first, with $T$ pulls of machine 1. So $\rho$ pulls machine 1 $\max(N, T)$ times in both cases. A strategy with $M_1$ and $M_2$ pulls of the machines earns $\mathrm{E}[\theta_1 M_1 + \theta_2 M_2]$ on average, because each pull wins with the machine's win rate given the past. The counts of $\rho$ and $\pi$ differ by $(T - N)^+$, moved from machine 2 to machine 1. $\square$

This gives two inequalities.

- **At the root.** Let $\pi$ be optimal among strategies that pull machine 2 first, let $N$ be its count of machine 1 pulls, and let $T \ge 1$. Then $\rho$ pulls machine 1 first, so
$$D_n(A, B) \ge \mathrm{E}\left[(T - N)^+(\theta_1 - \theta_2)\right]. \tag{E1}$$
- **At a state where $`\pi`$ is optimal.** $\rho$ cannot beat $\pi$, so $\mathrm{E}\left[(T - N)^+(\theta_1 - \theta_2)\right] \le 0$, with the expectation taken at that state. $\qquad$ (E2)

### An optimal strategy seldom neglects a machine

> **Lemma U.** Let machine $X$ have prior $\mathrm{Beta}(\alpha, \beta)$ and machine $Y$ prior $\mathrm{Beta}(\alpha', \beta')$. Let $\pi$ be optimal among the strategies for $n$ pulls that pull $Y$ first, and let $1 \le K \le n/4$. Let $S$ be the event that $\pi$ pulls $X$ fewer than $K$ times and that all those pulls win. With $\delta = n^{-1/(1 + \beta)}$,
> ```math
> \mathrm{P}(S) \le C\,\delta^{\beta'} + \frac{C}{n}\sum_{i \ge 0,\ 2^i\delta < 1}(2^i\delta)^{\beta' - 1 - \beta},
> ```
> where $C$ depends only on the two priors, and not on $n$ or $K$.

*Proof.* $C$ and $c > 0$ stand for constants that depend only on the priors and may change from line to line. Here $\eta$ is the loss rate of $X$ and $\zeta$ that of $Y$.

*Setup.* Stop $\pi$ after $\lceil n/2 \rceil$ pulls, with $m = \lfloor n/2 \rfloor$ left, and let $H$ be the history. $S$ can still happen only if $H$ has fewer than $K$ pulls of $X$, all wins. Call such $H$ quiet. $Y$ then has at least $n/4$ pulls. Given $H$, $\zeta$ has a Beta distribution. Let $z$ be its mean. The variance is at most $4z/n$.

*A test of $`X`$.* From $H$, let $F_k$ count the losses in the next $k$ pulls of $X$, and let $T$ be the first $k \ge 1$ with $F_k > 1 + zk/2$, or $m$ if there is none. $\pi$ is optimal at $H$, so (E2) gives

$$\mathrm{E}\left[(T - N)^+(\zeta - \eta)^+ \mid H\right] \le \mathrm{E}\left[(T - N)^+(\eta - \zeta)^+ \mid H\right] \le \mathrm{E}\left[T(\eta - \zeta)^+ \mid H\right],$$

where $N$ counts the pulls of $X$ after $H$.

*The right side is at most 38.* Just before $T$ the count obeys $F \le 1 + zk/2$, so $F_T - zT/2 \le 2$. $F_k - \eta k$ is a martingale given $\eta$, so $`(\eta - z/2)\,\mathrm{E}[T \mid \eta] \le 2`$.

- If $\eta \ge 3z/4$, then $\eta - z/2 \ge \eta/3$, so $\mathrm{E}[T \mid \eta] \le 6/\eta$ and this part adds at most 6.
- If $\eta < 3z/4$, then $(\eta - \zeta)^+ \le z$, and it is 0 unless $\zeta < 3z/4$. By Chebyshev, that has probability at most $\frac{4z/n}{(z/4)^2} = \frac{64}{nz}$. With $T \le n/2$ this part adds at most $\frac{n}{2} \cdot z \cdot \frac{64}{nz} = 32$.

*The left side is large if $`S`$ is likely.* On $S$, $N \le K - 1$, so $(T - N)^+ \ge n/4$ when $T = m$. Fix the full record $G$ of the $n$ pulls of $\pi$, with $S$ true. Given $G$, $\eta$ and $\zeta$ are independent, and the results of $X$ beyond the record are independent pulls with loss rate $\eta$. The results of $X$ inside the record are wins, and turning losses into wins cannot make $T$ smaller, so $\mathrm{P}(T = m \mid G, \eta) \ge \mathrm{P}(T = m \mid \eta)$. For $\eta \le z/4$, $\mathrm{E}[e^{F_1}] = 1 + (e - 1)\eta \le e^{z/2}$, so $e^{F_k - zk/2}$ is a supermartingale that starts at 1, and it reaches $e$ with probability at most $1/e$. So $\mathrm{P}(T = m \mid \eta) \ge 1 - 1/e$. Given $G$, the distribution of $\eta$ is the prior updated by wins alone, which is stochastically smaller than the prior, so $\mathrm{P}(\eta \le z/4 \mid G) \ge \mathrm{P}(\eta \le z/4) \ge c z^\beta$. Where $\zeta \ge z/2$ and $\eta \le z/4$, $\zeta - \eta \ge z/4$. Together,

```math
\mathrm{E}\left[(T - N)^+(\zeta - \eta)^+ \mid H\right] \ge c\,n\,z^{1 + \beta}\,\mathrm{P}(S,\ \zeta \ge z/2 \mid H).
```

*Bound at one history.* Chebyshev gives $\mathrm{P}(\zeta < z/2 \mid H) \le 16/(nz)$, and $z \le 1$, so

```math
\mathrm{P}(S \mid H) \le \frac{16}{nz} + \frac{38}{c\,n\,z^{1 + \beta}} \le \frac{C}{n\,z^{1 + \beta}}.
```

*Average over histories.* By Markov, $\mathrm{P}(\zeta < 2z \mid H) \ge 1/2$. So $`\mathrm{P}(H \text{ quiet},\ z < x) \le 2\,\mathrm{P}(\zeta < 2x) \le C x^{\beta'}`$ for every $x > 0$. Use $\mathrm{P}(S \mid H) \le 1$ where $z < \delta$, and split the rest into the ranges $2^i\delta \le z < 2^{i + 1}\delta$. This gives the claim. $\square$

Two cases of the sum matter. Note that $`n\,\delta^{1 + \beta} = 1`$.

- If $\beta' \le \beta$, the exponent is at most $-1$, the sum is at most $`2\,\delta^{\beta' - 1 - \beta}`$, and $`\mathrm{P}(S) \le C\,n^{-\beta'/(1 + \beta)}`$. $\qquad$ (U1)
- In general the sum has at most $1 + \log_2 n$ terms, each at most $1 + \delta^{\beta' - 1 - \beta}$, so $\mathrm{P}(S) \le C \log n \left(n^{-\beta'/(1 + \beta)} + n^{-1}\right)$. $\qquad$ (U2)

### Proof of the theorem

**Upper bound.** Swap the machines in (E1): $\pi$ is optimal among strategies that pull machine 1 first, $N$ counts its pulls of machine 2, and $T = 1$. This gives $-D_n(A, B) \ge \mathrm{E}\left[(1 - N)^+(\theta_2 - \theta_1)\right]$, so $D_n(A, B) \le \mathrm{P}(N = 0)$. Lemma U with $X$ as machine 2, $Y$ as machine 1 and $K = 1$ has $\beta' = b_1 < b_2 = \beta$, and (U1) gives $`D_n(A, B) \le C\,n^{-b_1/(1 + b_2)}`$.

**Lower bound.** Let $`\varepsilon = \kappa\,n^{-1/(1 + b_2)}`$, with a constant $\kappa \in (0, 1]$ chosen at the end, and $K = \lceil 1/(2\varepsilon) \rceil$. Take $n$ large enough that $\varepsilon \le 1/8$ and $K \le n/4$. Let $F_k$ count the losses in machine 1's first $k$ results. Let $T$ be the first $k \ge 1$ with $F_k > 2\varepsilon k$, or $n$ if there is none. In words, stay on machine 1 while its loss rate looks like at most $2\varepsilon$. Since $2\varepsilon k < 1$ for $k \le K - 1$, $T > k$ means there that the first $k$ results are all wins. Let $\pi$ be optimal among strategies that pull machine 2 first, and let $N$ count its pulls of machine 1. By (E1),

$$D_n(A, B) \ge \mathrm{E}\left[(T - N)^+(\zeta - \eta)^+\right] - \mathrm{E}\left[(T - N)^+(\eta - \zeta)^+\right].$$

*The gain is at least $`c_1\varepsilon^{b_1}`$,* with $c_1$ free of $\kappa$. $\pi$ pulls machine 2 at least once, so $N \le n - 1$, and $T - N \ge 1$ when $T = n$. Take $\eta \le \varepsilon$. The first $K$ results are all wins with probability at least $1 - K\varepsilon \ge 1/2 - \varepsilon \ge 3/8$. After that, $T < n$ requires $F' > 1 + 2\varepsilon i$ for the count $F'$ of losses in the next $i$ results, for some $i$. As in Lemma U, $e^{F' - 2\varepsilon i}$ is a supermartingale, since $(e - 1)\eta \le 2\varepsilon$, so this has probability at most $1/e$. So $\mathrm{P}(T = n \mid \eta) \ge \frac{3}{8}(1 - 1/e) \ge 1/5$. $T$ and $\eta$ are independent of $\zeta$, and the gain is at least $`\frac{1}{5}\,\mathrm{P}(\eta \le \varepsilon)\,\mathrm{P}(\zeta \ge 1/2)\left(\frac{1}{2} - \varepsilon\right) \ge c_1\varepsilon^{b_1}`$.

*The loss.* Write $`(T - N)^+ = \sum_{k \ge 0} 1\{N \le k < T\}`$ and split the sum at $K$.

*Terms with $`k \ge K`$.* They add up to at most $\mathrm{E}\left[(T - K)^+(\eta - \zeta)^+\right]$. Since $`(\eta - \zeta)^+ \le \eta\,1\{\zeta < \eta\}`$ and $\zeta$ is independent of $T$ and $\eta$, this is at most $`C\,\mathrm{E}\left[(T - K)^+\eta^{1 + b_2}\right]`$.

- Where $\eta < 4\varepsilon$, use $T \le n$. This part is at most $`C n\,(4\varepsilon)^{1 + b_2}\,\mathrm{P}(\eta < 4\varepsilon) \le C_2\,n\,\varepsilon^{1 + b_2 + b_1} = C_2\,\kappa^{1 + b_2}\,\varepsilon^{b_1}`$, with $C_2$ free of $\kappa$.
- Where $\eta \ge 4\varepsilon$, $T > K - 1$ needs $K - 1$ wins in a row, which has probability $(1 - \eta)^{K - 1} \le e^{\eta - \eta/(2\varepsilon)} \le 3e^{-\eta/(2\varepsilon)}$. If $T$ comes $i$ pulls later, one pull earlier there were at most $2\varepsilon(K - 1) + 2\varepsilon(i - 1)$ further losses, so at $T$ there are at most $1 + 2\varepsilon(K - 1) + 2\varepsilon(i - 1) < 2 + 2\varepsilon i$. The martingale argument of Lemma U then gives a mean of at most $2/(\eta - 2\varepsilon) \le 4/\eta$ further pulls. This part is at most $`C\,\mathrm{E}\left[e^{-\eta/(2\varepsilon)}\eta^{b_2}\right] \le C_3\,\varepsilon^{b_1 + b_2}`$: the range $\eta \le 1/2$, where the density of $\eta$ is at most $C\eta^{b_1 - 1}$, gives this order, and $\eta > 1/2$ adds at most $Ce^{-1/(4\varepsilon)}$.

*Terms with $`k < K`$.* Here $k < T$ means that the first $k$ results of machine 1 are wins. Fix the record of $\pi$, with $N = j \le K - 1$ wins and no loss on machine 1. The later results of machine 1 are independent pulls with loss rate $\eta$, so these terms add up to at most

```math
\mathrm{E}\left[1_S\,(\eta - \zeta)^+\sum_{i \ge 0}(1 - \eta)^i\right] = \mathrm{E}\left[1_S\,\frac{(\eta - \zeta)^+}{\eta}\right] \le \mathrm{P}(S),
```

with $S$ as in Lemma U for $X$ as machine 1 and $Y$ as machine 2. (U2) bounds $\mathrm{P}(S)$ by $C_4\log n\left(n^{-b_2/(1 + b_1)} + n^{-1}\right)$, with $C_4$ free of $\kappa$.

*Conclusion.* Choose $\kappa$ with $`C_2\,\kappa^{1 + b_2} \le c_1/4`$. Then

```math
D_n(A, B) \ge \tfrac{3}{4}c_1\varepsilon^{b_1} - C_3\,\varepsilon^{b_1 + b_2} - C_4\log n\left(n^{-b_2/(1 + b_1)} + n^{-1}\right).
```

$\varepsilon^{b_1} = \kappa^{b_1}n^{-r}$ with $r = b_1/(1 + b_2)$. Because $b_1 < b_2$, both $r < b_2/(1 + b_1)$ and $r < 1$ hold, so the negative terms are of smaller order, and $D_n(A, B) \ge \frac{c_1}{2}\kappa^{b_1}n^{-r}$ for every large $n$. $\square$

> **Corollary (compact sets).** On a compact subset of $(0, \infty)^4$ where $b_1 < b_2$, one choice of $c$, $C$ and $N$ in the theorem works for every pair in the set.

*Proof.* The bounds $c x^\beta \le \mathrm{P}(\eta \le x) \le C x^\beta$ and the bound $C\eta^{b_1 - 1}$ on the density for $\eta \le 1/2$ hold with uniform constants on a compact set, because the parameters stay away from 0 and $\infty$. The same lower bound for $`\theta_2 \sim \mathrm{Beta}(a_2, b_2)`$ keeps $`\mathrm{P}(\zeta \ge 1/2) = \mathrm{P}(\theta_2 \le 1/2)`$, a factor of $c_1$, above a positive constant. The constants $c$ and $C$ of Lemma U, and $c_1$, $C_2$, $C_3$ and $C_4$, are built from these, so they are uniform too, and one $\kappa$ serves the whole set. $b_2$ is bounded above and below there, so $K \le n/4$, $\varepsilon \le 1/8$ and $`C_3\,\varepsilon^{b_2} \le c_1/4`$ hold from one $n$ on. The margins $b_2/(1 + b_1) - r$ and $1 - r$ are continuous and positive, so they stay above a positive number, and the last negative term is of smaller order uniformly. $\square$

A set that reaches $A = B$ is not covered. Step 12 drops the compactness of $B$.

**What the theorem adds.** Steps 9 and 10 settle each pair of priors up to $n = \max(11, \Gamma + 6)$, with $\Gamma = s_2 - s_1$. Step 11 settles all but finitely many of the horizons after that. What stays open is the stretch between, whose length the proof does not bound for priors close to each other. The upper bound shows that $D_n$ tends to 0, so any proof for every $n$ has to work with a margin that vanishes.

**Checks.** `python invariants.py` tests Lemma E in exact rationals on 200 random priors with $n \le 4$ and random stopping rules, over every sequence of results: the count $\max(N, T)$, the extra reward, (E1) and (E2). Seven deliberate errors in the check each made it fail. `python long_horizons/rate.py` measures the decay exponent $\log_2(D_n/D_{2n})$ for six pairs up to $n = 640$ ([`results/decay-rate.txt`](results/decay-rate.txt)). For $\mathrm{Beta}(1, 0.1)$ against $\mathrm{Beta}(1, 0.3)$ it climbs from 0.049 to 0.067, against $r = 0.077$. For $\mathrm{Beta}(1, 1)$ against $\mathrm{Beta}(1, 2)$ it climbs from 0.125 to 0.237, against $r = 0.333$. No pair has reached $r$ by $n = 640$, so the runs agree with the rate and do not confirm it.

## Step 12. One N for every machine 2 at a distance from machine 1

Step 11 gives an $N$ for each pair of priors. This step gives one $N$ for all machine 2 priors that stay a fixed distance from machine 1, however much data machine 2 has.

> **Theorem.** Fix $A$ and $\gamma > 0$. There is an $N$ such that $D_n(A, B) > 0$ for every $n \ge N$ and every $B$ with $q \le p$, $s_2 \ge s_1$ and $\max(p - q,\ s_2 - s_1) \ge \gamma$. One $N$ also works for all $A$ in a compact set of priors.

So at long horizons Berry's conjecture can fail only for $B$ close to $A$. The theorem does not say how small $\gamma$ can be at a given $n$.

*Proof.* Let $\mathcal{K}$ be a compact set of priors $A$. Constants below depend only on $\mathcal{K}$ and $\gamma$.

**Case 1: $`s_2 - s_1 < \gamma`$, so $`p - q \ge \gamma`$.** Let $\bar q = p - \gamma/2$. Then $\bar q \ge q + \gamma/2 \ge \gamma/2$, and the reduction of Step 5 moves machine 2 to $\mathrm{Beta}(\bar q s_2,\ (1 - \bar q)s_2)$ without raising $D_n$. The pairs left lie in a compact subset of $(0, \infty)^4$ on which $(1 - \bar q)s_2 - b_1 \ge \gamma s_1/2 > 0$, and the corollary on compact sets in Step 11 gives one $N$ for them.

**Case 2: $`s_2 - s_1 \ge \gamma`$.** The same reduction moves machine 2 to mean $p$. Write $v = 1 - p$, $t = s_2$, $\zeta \sim \mathrm{Beta}(vt, (1 - v)t)$ and $\hat\beta = b_1 + v\min(\gamma, 1)$. The set of these $B$ is not compact, because $t$ has no upper bound. The next fact replaces the bounds on the density of $\zeta$.

> **Small losses.** $\mathrm{P}(\zeta < x) \le C x^{\hat\beta}$ for every $x > 0$ and every $t \ge s_1 + \gamma$.

Let $t_0 = s_1 + \min(\gamma, 1) \le t$ and $\zeta_0 \sim \mathrm{Beta}(vt_0, (1 - v)t_0)$. If $t > t_0$, the ratio of the densities of $\zeta$ and $\zeta_0$ is a constant times $x^{v(t - t_0)}(1 - x)^{(1 - v)(t - t_0)}$, which rises from 0 and falls back to 0. So the difference of the densities has signs $-, +, -$, and the difference of the distribution functions changes sign once, from $-$ to $+$. The means agree, so that difference has integral 0 over $[0, 1]$, and its integral over $[0, x]$ is at most 0 for each $x$. That says $\mathrm{E}(x - \zeta)^+ \le \mathrm{E}(x - \zeta_0)^+$. So

```math
x\,\mathrm{P}(\zeta < x) \le \mathrm{E}(2x - \zeta)^+ \le \mathrm{E}(2x - \zeta_0)^+ \le 2x\,\mathrm{P}(\zeta_0 < 2x) \le C x \cdot x^{vt_0},
```

and $vt_0 = b_1 + v\min(\gamma, 1) = \hat\beta$.

*Lemma U.* Its proof uses the prior of the played machine $Y$ only through $\mathrm{P}(\zeta < 2x) \le Cx^{\beta'}$, and its number of pulls through the variance bound, which more prior data only improves. So Lemma U holds for $X = A$ and $Y = B$ with $\hat\beta$ in place of $\beta'$ and one constant $C$ for all these $B$, and (U2) reads $\mathrm{P}(S) \le C\log n\left(n^{-\hat\beta/(1 + b_1)} + n^{-1}\right)$.

*The stopping rule.* Repeat the lower bound of Step 11 with another $\varepsilon$. Let $\kappa \in (0, 1/8]$ be a constant chosen at the end, with $\kappa \le v/2$ on $\mathcal{K}$, and let $\varepsilon$ be the largest number in $(0, \kappa]$ with

```math
n\,\mathrm{E}(4\varepsilon - \zeta)^+ \le \kappa.
```

By the bound on small losses, $`\mathrm{E}(4\varepsilon - \zeta)^+ \le 4\varepsilon\,\mathrm{P}(\zeta < 4\varepsilon) \le C\varepsilon^{1 + \hat\beta}`$, so $\varepsilon \ge c_\kappa n^{-1/(1 + \hat\beta)}$ for every $n \ge 1$, where $c_\kappa > 0$ depends on $\kappa$ too. Hence $K = \lceil 1/(2\varepsilon) \rceil \le n/4$ for every large $n$. With this $\varepsilon$ and $T$ as in Step 11:

- *Gain.* On $T = n$ and $\eta \le \varepsilon$, $T - N \ge 1$ and $\zeta - \eta \ge \zeta - \varepsilon$, with $\zeta$ independent of $T$ and $\eta$. So the gain is at least $`\frac{1}{5}\,\mathrm{P}(\eta \le \varepsilon)\,\mathrm{E}(\zeta - \varepsilon)^+ \ge \frac{1}{5}\,\mathrm{P}(\eta \le \varepsilon)\,(v - \varepsilon) \ge c_1\varepsilon^{b_1}`$.
- *Loss, $`k \ge K`$ and $`\eta < 4\varepsilon`$.* At most $`n\,\mathrm{E}\left[(\eta - \zeta)^+;\ \eta < 4\varepsilon\right] \le n\,\mathrm{E}(4\varepsilon - \zeta)^+\,\mathrm{P}(\eta < 4\varepsilon) \le C\kappa\,\varepsilon^{b_1}`$.
- *Loss, $`k \ge K`$ and $`\eta \ge 4\varepsilon`$.* As in Step 11, at most $`12\,\mathrm{E}\left[e^{-\eta/(2\varepsilon)}\,1\{\zeta < \eta\}\right] \le C\,\mathrm{E}\left[e^{-\eta/(2\varepsilon)}\eta^{\hat\beta}\right] \le C\varepsilon^{b_1 + \hat\beta} \le C\kappa^{\hat\beta}\,\varepsilon^{b_1}`$, since $\varepsilon \le \kappa$.
- *Loss, $`k < K`$.* At most $\mathrm{P}(S) \le C\log n\left(n^{-\hat\beta/(1 + b_1)} + n^{-1}\right)$.

Here $c_1$ and the constants $C$ are free of $\kappa$. $\hat\beta$ is bounded below on $\mathcal{K}$, so one $\kappa$ makes the second and third items at most $\frac{c_1}{4}\varepsilon^{b_1}$ each. Then $`\varepsilon^{b_1} \ge c\,n^{-b_1/(1 + \hat\beta)}`$. Since $\hat\beta - b_1 = v\min(\gamma, 1)$ is bounded below on $\mathcal{K}$, the exponent $b_1/(1 + \hat\beta)$ stays below both $\hat\beta/(1 + b_1)$ and 1 by a fixed margin. So the last item is at most $\frac{c_1}{4}\varepsilon^{b_1}$ for every $n \ge N$, with one $N$ for all $A \in \mathcal{K}$ and all these $B$, and $D_n(A, B) \ge \frac{c_1}{4}\varepsilon^{b_1} > 0$. $\square$

**What this step leaves at long horizons.** Take $A$ in a compact set. By this theorem, a violation at a long horizon needs $B$ near $A$. The proof's bounds on the gain and the loss there have the same order, $n^{-b_1/(1 + b_1)}$, and constants alone decide which is larger. Step 14 settles that case.

**Check.** In a one-off float run, not in any script, $\mathrm{E}(x - \zeta)^+ \le \mathrm{E}(x - \zeta_0)^+$ and $`\mathrm{P}(\zeta < x) \le 2\,\mathrm{P}(\zeta_0 < 2x)`$ held at 20,000 random choices of $v$, $t_0 < t$ and $x$.

## Step 13. An exact formula for D_n, and one inequality that is left

This step writes $D_n$ at equal means as two terms that are proven nonnegative plus a sum over pairs of histories. The conjecture, for every $n$ and all priors, follows if each pair in that sum is nonnegative. That last claim is tested and not proven.

By Step 5 it is enough to treat equal means. Let $p = q$ and $s_1 < s_2$. If $s_1 = s_2$ as well, the priors agree and $D_n = 0$.

**The stopping rule.** Take the best strategy among those that pull machine 2 first, and let it leave machine 2 as soon as machine 1 is at least as good. With $\eta$ a string of $v$ results of machine 2, it leaves at the first $v \ge 1$ with $D_{n-v}(A, B + \eta) \ge 0$, or at $v = n$. This rule reads nothing but the results of the machine being pulled, so it can be applied to either machine. Let $x$ and $y$ be the results of machines 1 and 2, in the order in which pulls reveal them, and let $\sigma(x)$ and $\sigma(y)$ be the times at which the rule stops on each. Call a string *live* if the rule has not stopped on it, and *stopped* if the rule stops at its last result. Write $A + \xi$ for machine 1's belief after the results $\xi$, and $`\mathrm{P}_A(\xi)`$, $`\mathrm{P}_B(\xi)`$ for the probability of $\xi$ under each prior. Let $u^+ = \max(u, 0)$ and $u^- = \max(-u, 0)$, and let $D_0 = 0$.

> **Theorem (exact formula).** For $p = q$, $D_n(A, B) = L_0 + G_0 + \sum_{(\xi, \eta)} \big[g(\xi, \eta) - v(\xi, \eta)\big]$, where the sum runs over live $\xi$ and stopped $\eta$ with $|\xi|, |\eta| \ge 1$ and $m = n - |\xi| - |\eta| \ge 1$, and
>
> - $`L_0 = \mathrm{E}\left[(\theta_1 - \theta_2)\,(\sigma(x) + \sigma(y) - n)^+\right]`$,
> - $G_0 = \mathrm{E}\left[\sum_{1 \le i < \sigma(x)} D_{n-i}(A + x_{1..i}, B)^-\right] + \mathrm{E}\left[D_{n - \sigma(x)}(A + x_{1..\sigma(x)}, B)^+\right] \ge 0$,
> - $`g(\xi, \eta) = \mathrm{P}_A(\eta)\,\mathrm{P}_B(\xi)\,D_m(A + \eta, B + \xi)^+`$ and $`v(\xi, \eta) = \mathrm{P}_A(\xi)\,\mathrm{P}_B(\eta)\,D_m(A + \xi, B + \eta)^-`$.
>
> **Theorem (main term).** $L_0 \ge 0$.
>
> **Claim P (tested, not proven).** $g(\xi, \eta) \ge v(\xi, \eta)$ for every pair in the sum.

So $D_n(A, B) \ge L_0 \ge 0$ whenever claim P holds, and **claim P for every $`n`$ and all equal-mean priors with $`s_1 < s_2`$ implies Berry's conjecture**. Only a pair with $v(\xi, \eta) > 0$ matters. In such a pair, machine 2 with results $\xi$ would beat a fresh machine 1, machine 2 with results $\eta$ would not, and yet machine 2 with $\eta$ beats machine 1 with $\xi$. No such pair would exist if one index decided every choice, did not depend on the number of pulls left, rose with the mean and fell as data grows at a fixed mean. With a fixed number of pulls such an index need not exist, and $v$ measures the effect of that. The random tests met no such pair for $n \le 7$.

```mermaid
flowchart LR
    S["Pull machine 1<br/>until the rule stops,<br/>then machine 2"]
    T["Pull machine 2<br/>until the rule stops,<br/>then machine 1"]
    M{"Do both rules stop<br/>within n pulls?"}
    Y["Same results known:<br/>the futures agree"]
    N["Pull counts differ by<br/>σ(x) + σ(y) − n:<br/>main term L0"]
    S --> M
    T --> M
    M -->|yes| Y
    M -->|no| N
```

### Proof of the formula

For $i + j \le n$ let $U(i, j)$ be the best expected total over $n$ pulls, given the first $i$ results of machine 1 and the first $j$ of machine 2, with the wins among them counted. When $i + j < n$, pulling machine 1 next gives $`\mathrm{E}\,U(i+1, j)`$ and pulling machine 2 next gives $`\mathrm{E}\,U(i, j+1)`$, given the results so far. $U(i, j)$ is the larger of the two, and their difference is $D(i, j) = D_{n-i-j}(A + x_{1..i}, B + y_{1..j})$. So

```math
\mathrm{E}\,U(i+1, j) = U(i, j) - D(i, j)^-, \qquad \mathrm{E}\,U(i, j+1) = U(i, j) - D(i, j)^+.
```

Write $\sigma_1 = \sigma(x)$ and $\sigma_2 = \sigma(y)$.

- *Route 1* pulls machine 1 $\sigma_1$ times, then machine 2 $\min(\sigma_2, n - \sigma_1)$ times. Its first pull is machine 1, so it starts from the value $`Q_1 = \mathrm{E}\,U(1, 0)`$. Following it to its end state $e_1$ gives
```math
Q_1 = \mathrm{E}\,U(e_1) + \mathrm{E}\sum_{1 \le i < \sigma_1} D(i, 0)^- + \mathrm{E}\sum_{0 \le j < \min(\sigma_2, n - \sigma_1)} D(\sigma_1, j)^+.
```
- *Route 2* pulls machine 2 $\sigma_2$ times, then machine 1 $\min(\sigma_1, n - \sigma_2)$ times, and ends at $e_2$. For $1 \le j < \sigma_2$ the rule has not stopped, so $D(0, j) < 0$ and $D(0, j)^+ = 0$. At $j = \sigma_2 < n$ the rule stops, so $D(0, \sigma_2)^- = 0$. Hence
```math
Q_2 = \mathrm{E}\,U(0, 1) = \mathrm{E}\,U(e_2) + \mathrm{E}\sum_{1 \le i < \min(\sigma_1, n - \sigma_2)} D(i, \sigma_2)^-.
```

*The end states.* If $\sigma_1 + \sigma_2 \le n$, both routes end at $(\sigma_1, \sigma_2)$ and $U(e_1) = U(e_2)$. Otherwise both routes use all $n$ pulls. Route 1 ends with $\sigma_1$ pulls of machine 1 and route 2 with $n - \sigma_2$, so

$$U(e_1) - U(e_2) = \sum_{n - \sigma_2 < i \le \sigma_1} x_i - \sum_{n - \sigma_1 < j \le \sigma_2} y_j.$$

The term $x_i$ is counted when $\sigma_1 \ge i$ and $\sigma_2 \ge n + 1 - i$. The first event depends only on $x_1, \dots, x_{i-1}$ and the second only on $y$. So given $\theta_1$ and $\theta_2$, $x_i$ is independent of both events and has mean $\theta_1$. The same holds for $y_j$ and $\theta_2$. Each sum has $(\sigma_1 + \sigma_2 - n)^+$ terms, and $\mathrm{E}\left[U(e_1) - U(e_2)\right] = L_0$.

*The sums.* The first sum in $Q_1$ and the $j = 0$ term of the second give $G_0$. In the terms with $j \ge 1$, machine 1 has shown a stopped string $\eta$ and machine 2 a live string $\xi$ with $|\xi| + |\eta| < n$, and they add up to $\sum g(\xi, \eta)$. In the sum in $Q_2$, machine 1 has shown a live $\xi$ and machine 2 a stopped $\eta$, over the same pairs, which gives $\sum v(\xi, \eta)$. Subtract $Q_2$ from $Q_1$. $\square$

### Proof that the main term is nonnegative

> **Lemma T.** Let $p = q$ and $s_1 < s_2$, and let $\theta_1 \sim A$ and $\theta_2 \sim B$ be independent. For all $c_1, c_2 \in [0, 1)$,
> ```math
> I(c_1, c_2) = \mathrm{E}\left[(\theta_1 - \theta_2)\big(1\{\theta_1 > c_1, \theta_2 > c_2\} + 1\{\theta_1 > c_2, \theta_2 > c_1\}\big)\right] \ge 0.
> ```

*Lemma T gives $`L_0 \ge 0`$.* Count the integers $k$ with $n + 1 - \sigma(y) \le k \le \sigma(x)$:

```math
(\sigma(x) + \sigma(y) - n)^+ = \sum_{k=1}^{n} 1\{\sigma(x) \ge k\}\,1\{\sigma(y) \ge n + 1 - k\}.
```

Let $f_k(\theta)$ be the probability of $\sigma \ge k$ on a machine with win rate $\theta$. Then $`L_0 = \sum_k \mathrm{E}\left[(\theta_1 - \theta_2)\,f_k(\theta_1)\,f_{n+1-k}(\theta_2)\right]`$. The event $\sigma \ge k$ says that $D_{n-v}(A, B + y_{1..v}) < 0$ for $1 \le v < k$. Turning a loss in $y$ into a win never raises these values, by Berry's Theorem 5.1 (quoted in Step 4), so the event survives the change. Hence $f_k$ is a nondecreasing polynomial, and $`f_k(\theta) = f_k(0) + \int_0^1 1\{\theta > c\}\,f_k'(c)\,dc`$ is a mixture, with nonnegative weights, of indicators $`1\{\theta > c\}`$ with $c \in [0, 1)$. The constant $f_k(0)$ is the case $c = 0$, since $\theta > 0$ almost surely. Average the sum over $k$ with the same sum over $n + 1 - k$. This writes $2L_0$ as a mixture, with nonnegative weights, of values $I(c_1, c_2)$. $\square$

*Proof of Lemma T.* Let $\alpha$ be the density of $A$ and $\rho$ the density of $B$ divided by $\alpha$. The means agree, so $\rho(\theta)$ is a constant times $\theta^{p(s_2 - s_1)}(1 - \theta)^{(1-p)(s_2 - s_1)}$: it rises from 0 on $(0, p)$ and falls to 0 on $(p, 1)$. For $c \in [0, 1)$ let

```math
\bar A(c) = \mathrm{P}(\theta_1 > c), \quad a(c) = \mathrm{E}\left[(\theta_1 - p)\,1\{\theta_1 > c\}\right], \quad \bar B(c) = \mathrm{P}(\theta_2 > c), \quad b(c) = \mathrm{E}\left[(\theta_2 - p)\,1\{\theta_2 > c\}\right].
```

Subtracting $p$ from both rates changes nothing in $I$, so with subscripts for the argument,

$$I(c_1, c_2) = a_1 \bar B_2 - \bar A_1 b_2 + a_2 \bar B_1 - \bar A_2 b_1.$$

**(i) $`a \ge b \ge 0`$.** Since $b' = -(c - p)\rho\alpha$, $b$ rises from 0 on $(0, p)$ and falls back to 0 on $(p, 1)$, so $b \ge 0$. The ratio $\rho$ has mean 1 under $A$, so $\rho > 1$ exactly on an interval $(u_1, u_2)$ that contains $p$. The difference $h = a - b$ has $h(0) = 0$, $h(c) \to 0$ as $c \to 1$, and $h' = (\rho - 1)(c - p)\alpha$, whose signs on $(0, u_1)$, $(u_1, p)$, $(p, u_2)$, $(u_2, 1)$ are $+, -, +, -$. So $h \ge \min(0, h(p))$. Finally $h(p) = \mathrm{E}(\theta_1 - p)^+ - \mathrm{E}(\theta_2 - p)^+$. Let $\ell$ be the chord of $\phi(\theta) = (\theta - p)^+$ between $u_1$ and $u_2$. The function $\phi$ is convex, so $\phi - \ell$ and $1 - \rho$ are both at most 0 on $(u_1, u_2)$ and both at least 0 outside it. The means agree, so $`\mathrm{E}\,\ell(\theta_1) = \mathrm{E}\,\ell(\theta_2)`$ and $h(p) = \mathrm{E}\left[(1 - \rho(\theta_1))(\phi - \ell)(\theta_1)\right] \ge 0$.

**(ii) The tail ratio $`r = \bar B/\bar A`$ rises from 1 and then falls.** Its derivative is $r' = \alpha(r - \rho)/\bar A$. At $c = 0$, $r = 1$ and $\rho = 0$. For $c \ge p$, $r(c)$ is the average of $\rho$ over $(c, 1)$ under $A$, which is below $\rho(c)$, so $r$ falls. So $r = \rho$ somewhere in $(0, p)$. At any such point $r' = 0 < \rho'$, so $r - \rho$ can only cross 0 downward, and it does so once, at a point $`c^* \in (0, p)`$. Therefore $r$ rises on $`(0, c^*)`$ and falls on $`(c^*, 1)`$.

**(iii) The tail means are ordered.** Let $\mu_A(c) = p + a/\bar A$ and $\mu_B(c) = p + b/\bar B$, the means of $\theta_1$ and $\theta_2$ given that they exceed $c$. Then $\mu_B(c) \le \mu_A(c)$ for every $c$:

- For $`c \le c^*`$, $r \ge 1$, so $b/\bar B \le b/\bar A \le a/\bar A$ by (i).
- For $c \ge p$, $\rho$ falls on $(c, 1)$, so weighting by $\rho$ lowers the mean of $\theta_1$ given $\theta_1 > c$.
- For $`c^* < c < p`$, differentiate: $\mu_A' = \lambda_A(\mu_A - c)$ and $\mu_B' = \lambda_B(\mu_B - c)$, with $\lambda_A = \alpha/\bar A$ and $`\lambda_B = \rho\alpha/\bar B = \lambda_A\,\rho/r > \lambda_A`$ by (ii). If $H = \mu_B - \mu_A$ were positive at some point of this interval, then as long as $H > 0$, $H' \ge \lambda_A\big[(\mu_B - c) - (\mu_A - c)\big] = \lambda_A H > 0$. So $H$ would stay positive up to $p$, where $H(p) \le 0$ by the previous item.

**(iv) $`I \ge 0`$.** $I$ is symmetric, so let $c_1 \le c_2$.

- If $r(c_1) \ge r(c_2)$, write $\frac{I}{\bar A_1 \bar A_2} = r(c_2)\big[\mu_A(c_1) - \mu_B(c_2)\big] + r(c_1)\big[\mu_A(c_2) - \mu_B(c_1)\big]$. By (iii), $\mu_A(c_2) \ge \mu_B(c_2) \ge \mu_B(c_1)$, so the second bracket is nonnegative, and replacing $r(c_1)$ by $r(c_2)$ gives at least $r(c_2)\big[(\mu_A - \mu_B)(c_1) + (\mu_A - \mu_B)(c_2)\big] \ge 0$.
- If $r(c_1) < r(c_2)$, then $`c_1 < c^*`$ by (ii), so $1 \le r(c_1) < r(c_2)$. Then $\bar B_1 \ge \bar A_1$ and $\bar B_2 \ge \bar A_2$, and (i) gives $a_1 \bar B_2 \ge b_1 \bar A_2$ and $a_2 \bar B_1 \ge b_2 \bar A_1$. Add the two. $\square$

### What the tests say about claim P

[`long_horizons/transitive.py`](long_horizons/transitive.py) checks the formula and claim P in floating point at random equal-mean priors, with gaps $s_2 - s_1$ from $10^{-4}$ to 20 ([`results/transitive.txt`](results/transitive.txt)). Over 984,658 priors and $n = 7$ to 30, the largest error of the formula was $3 \times 10^{-14}$. In 12,348 of them some pair had $v > 0$. The script groups strings by their numbers of pulls and wins and ignores $D$ above $-10^{-10}$, which left 30,229 pairs of groups. $g \ge v$ in each one, with $g/v - 1$ at least $`0.36\,(s_2 - s_1)`$ for its sampling, where $s_1$ is $0.05$ plus an exponential with mean 3. The factor falls as $s_1$ grows: the review of this step found 0.005 near $s_1 = 500$, with no failure in 35,974 further pairs from 1.67 million priors at $n = 6$ to 24. A one-off search that climbed toward the smallest $g/v$ from 3,578 random starts, at $n = 9$, 12, 16 and 20, met 292,649 such pairs and none with $g < v$. `formula_check` in [`invariants.py`](invariants.py) confirms the formula, $L_0 \ge 0$ and claim P in exact rational arithmetic at 90 equal-mean priors with $n \le 9$, 60 of them drawn from narrow ranges where $v > 0$ is common, and 15 with $v > 0$ somewhere. It also confirms the formula at 30 priors with unequal means, since the proof does not use $p = q$. All 10 planted code errors were caught. At equal means the first sum in $G_0$ was 0 in every test.


- The bound $D_n \ge L_0$ needs the terms $g$. At small gaps $\sum v$ can exceed $L_0$, as it did in 23 of the 12,348 priors: as $s_2 \to s_1$, $L_0$ goes to 0 while $\sum v$ need not. In the limit $A = B$ each pair has $g = v$ exactly, so the claim says that extra data on machine 2 moves each pair in the right direction.
- The two factors of $g/v$ do not both favour machine 1 in every pair. In a one-off run, $D_m(A + \eta, B + \xi) \ge \left|D_m(A + \xi, B + \eta)\right|$ held in all 2,444 pairs with $v > 0$, at $n = 10$ and 16, but the weight ratio $`\mathrm{P}_A(\eta)\mathrm{P}_B(\xi) / (\mathrm{P}_A(\xi)\mathrm{P}_B(\eta))`$ was below 1 in 5 of them.
- The unweighted sum in that item is $F_m(\eta, \xi)$ of Step 7, but claim P asks for it only at pairs with $\xi$ live, $\eta$ stopped and $v > 0$.

**The margin as the gap closes.** At $\tau = s_2 - s_1 = 0$ each pair has $g = v$, so the margin of claim P at small gaps is $`c = \frac{d}{d\tau} \log(g/v)`$ at $\tau = 0$. Searches up to $n = 44$ found the least $c$ at pairs with $m = 1$, where $D_1$ is a difference of means. Write a record $r$ of $N_r$ pulls and $w_r$ wins, $\mu_r = (p s_1 + w_r)/(s_1 + N_r)$ for its posterior mean under $A$, and $\Delta = \mu_\eta - \mu_\xi > 0$. Machine 2's mean after $r$ changes at rate $`\frac{d}{d\tau}\mu = -(\mu_r - p)/(s_1 + N_r)`$, and its weight $`\mathrm{P}_B(r)`$ changes at rate $S(r)$, the $\tau$-derivative of $`\log \mathrm{P}_B(r)`$. Differentiating $`\log g - \log v`$ term by term gives

```math
c = S(\xi) - S(\eta) + \frac{1}{\Delta}\left(\frac{\mu_\xi - p}{s_1 + N_\xi} + \frac{\mu_\eta - p}{s_1 + N_\eta}\right), \qquad S(r) = \sum_{i < w_r} \frac{p}{p s_1 + i} + \sum_{j < N_r - w_r} \frac{1 - p}{(1 - p) s_1 + j} - \sum_{k < N_r} \frac{1}{s_1 + k}.
```

The minimizers share one shape: $\xi = (2 \text{ pulls}, 1 \text{ win})$, only just live, and $\eta$ with $n - 3$ pulls and $\lfloor (n-4)/2 \rfloor$ wins, at least one loss more than wins and only just stopped. They have $p$ near $1/2 - 0.6/n$ and $s_1$ between $`0.06\,n^2`$ and $`0.085\,n^2`$. Since $c$ shrinks like $1/s_1$ at a fixed $n$, the table reports $`c\,s_1`$, the margin per unit of relative gap $\tau/s_1$. [`long_horizons/claim_p_margin.py`](long_horizons/claim_p_margin.py) imposes every condition of claim P on this family and its two neighbours with one more or one fewer win in $\eta$ ([`results/claim-p-margin.txt`](results/claim-p-margin.txt)). It checks the formula against a central difference.

| $n$ | 28 | 44 | 60 | 80 | 100 |
|---|---|---|---|---|---|
| least $`c\,s_1`$ | 2.07 | 1.69 | 1.63 | 1.41 | 1.43 |
| $n(1/2 - p)$ | 0.73 | 0.65 | 0.60 | 0.59 | 0.57 |
| $s_1/n^2$ | 0.071 | 0.073 | 0.075 | 0.064 | 0.065 |

These values are upper bounds from a grid and a local search. Longer one-off searches found 1.50, 1.48, 1.40, 1.38 and 1.34 at $n = 60$, 70, 80, 90 and 100. No pair had $c < 0$. The margin stays positive and falls slowly. A power law $n^{-0.23}$ and a limit of about 1.1 fit these points equally well, so the run cannot tell a positive limit from 0. This is evidence for claim P, not a proof.

## Step 14. One N for every machine 2

Step 12 leaves long horizons open only for machine 2 priors close to machine 1's. This step closes that case.

> **Theorem.** Let $\mathcal{K} \subset (0, \infty)^2$ be a compact set of priors $A$. There is an $N$ such that $D_n(A, B) > 0$ for every $n \ge N$, every $A \in \mathcal{K}$ and every $B \ne A$ with $q \le p$ and $s_2 \ge s_1$.

So for each machine 1 prior, Berry's conjecture holds at every long horizon, whatever machine 2's prior is. With Step 9, what stays open for $A$ is the finite range $12 \le n < N(A)$. The proof gives no usable value of $N(A)$, and $N(A)$ may grow without bound as $A$ leaves every compact set.

```mermaid
flowchart TD
    W["Lemma W<br/>stay with a winner"] --> M["Mirror strategy:<br/>gain minus loss"]
    W --> C["Lemma C<br/>when the better pull<br/>must be tested"]
    C --> L["Lemma L<br/>a machine still held<br/>has a small loss rate"]
    C --> R["Lemma R<br/>no early return"]
    L --> R
    R --> P["The two paths meet,<br/>so the loss is at most<br/>C τ n^−r"]
    M --> G["The gain is at least<br/>c min(1, τ log n) n^−r"]
    P --> T["D_n > 0 for B near A<br/>and every large n"]
    G --> T
    S["Step 12<br/>B away from A"] --> E["Every B, n ≥ N"]
    T --> E
```

### Reduction and notation

**Reduction.** It is enough to find $\gamma > 0$ and $N$ such that $D_n(A, B) > 0$ when $p = q$, $0 < s_2 - s_1 \le \gamma$, $A \in \mathcal{K}$ and $n \ge N$. If $\max(p - q, s_2 - s_1) \ge \gamma$, Step 12 applies. If not and $s_2 > s_1$, the reduction of Step 5 moves machine 2 to mean $p$ without raising $D_n$ or changing $s_2$. If $s_2 = s_1$, then $p > q$ and strict dominance (Step 4) gives $D_n > 0$.

From here on $p = q$, $\tau = s_2 - s_1 \in (0, \gamma]$ and $\gamma \le 1/2$. Write $b = b_1$, so $b_2 = b + (1 - p)\tau \in (b, b + 1/2]$. Let $r = b/(1 + b)$ and $\delta = n^{-1/(1 + b)}$. Constants $c, C > 0$ depend only on $\mathcal{K}$ and may change from line to line, and "$`n`$ large" means $n \ge N$ with $N$ depending only on $\mathcal{K}$. $\eta = 1 - \theta_1$ and $\zeta = 1 - \theta_2$ are the loss rates. A record is a string of results of one machine, and $A + x$ and $B + y$ are the beliefs after the records $x$ and $y$.

**We assume $`D_n(A, B) \le 0`$ and derive a contradiction.**

**Beta facts.** Let $v \sim \mathrm{Beta}(\beta, \alpha)$ be a loss rate with mean $z = \beta/(\alpha + \beta)$.

- (B1) $\mathrm{P}(v < x) \le 2(ex/z)^\beta$ for all $x > 0$, $\alpha > 0$ and $\beta > 0$. For $x \le 1/2$ the density is at most $`2v^{\beta - 1}\,\Gamma(\alpha + \beta)/(\Gamma(\alpha)\Gamma(\beta))`$, so the probability is at most $`2x^\beta\,\Gamma(\alpha + \beta)/(\Gamma(\alpha)\Gamma(\beta + 1))`$. Use $\Gamma(\alpha + \beta)/\Gamma(\alpha) \le (\alpha + \beta)^\beta$ and $\Gamma(\beta + 1) \ge (\beta/e)^\beta$. For $x > 1/2$ the bound exceeds 1.
- (B2) If $\beta$ stays in a compact subset of $(0, \infty)$ and $\alpha$ is bounded below by a positive constant, then $\mathrm{P}(v \le x) \ge c\min(1, x/z)^\beta$. For $x \le z$ and $v \le x$, $(1 - v)^{\alpha - 1} \ge \min(1, (1 - z)^{\alpha - 1}) \ge e^{-\beta}$, because $(1 - z)^\alpha = (1 + \beta/\alpha)^{-\alpha}$. So the probability is at least $`e^{-\beta}\,\frac{\Gamma(\alpha + \beta)}{\Gamma(\alpha)\Gamma(\beta + 1)}\,x^\beta \ge c\,(\alpha + \beta)^\beta x^\beta = c\,(\beta x/z)^\beta`$. For $x > z$ use monotonicity.
- (B3) If $\beta$ is bounded below by a positive constant, then $`\mathrm{E}\,v^k \le C_k z^k`$ for each real $k \ge 1$, with $C_k$ bounded for $k$ in a compact set. For whole $k$, $`\mathrm{E}\,v^k = \prod_{i < k}\frac{\beta + i}{\alpha + \beta + i} \le z^k\prod_{i < k}(1 + i/\beta)`$, and Lyapunov's inequality gives the rest.

### Stay with a winner

> **Lemma W.** Let $n \ge 2$. If $D_n(X, Y) \ge 0$, then $D_{n-1}(X^+, Y) \ge 0$. If $D_n(X, Y) \le 0$, then $D_{n-1}(X, Y^+) \le 0$.

Berry (1972) and Berry and Fristedt (1985) treat such stay-with-a-winner rules. The version with ties is what we need, so here is a proof.

*Proof.* Suppose $D_{n-1}(X^+, Y) < 0$. By Berry's Theorem 5.1 (quoted in Step 4), $D_{n-1}(X^-, Y) \le D_{n-1}(X, Y) \le D_{n-1}(X^+, Y)$ and $D_{n-1}(X, Y^+) \le D_{n-1}(X, Y)$, so all of these are negative. In the identity of Step 2, $T_1 = 0$ and $T_2 > 0$, so $D_n(X, Y) < 0$. The second claim is the first with the machines swapped. $\square$

**Tie rule.** All optimal strategies below switch machines only when the other machine is strictly better. By Lemma W, a strategy that is on a machine because it is at least as good a pull stays there through that machine's next loss, or to the end. In particular, one that switches to a machine stays through its first loss there.

**The strategy $`\pi`$.** Let $\pi$ be optimal among strategies that pull machine 2 first, with this tie rule. Since $D_n(A, B) \le 0$, $\pi$ stays on machine 2 through its first loss. Let $\sigma(y)$ be the number of pulls of machine 2 before the first pull of machine 1, or $n$ if there is none. So $\sigma(y)$ is the first $j \ge 1$ with $D_{n-j}(A, B + y_{1..j}) > 0$, and $\sigma$ is a stopping rule on machine 2's results.

### The mirror strategy

Let $\bar\pi$ be $\pi$ with the machines' names swapped: with record $x$ on machine 1 and $y$ on machine 2, it treats machine 1 as if its belief were $B + x$ and machine 2 as if it were $A + y$. It pulls machine 1 first. Plot each strategy by its pull counts $(i, j)$ on fixed stacks of results $x$ and $y$. After each pull the paths of $\pi$ and $\bar\pi$ lie on a common line $i + j = t$. The path of $\bar\pi$ starts with the larger $i$, and the difference changes by at most 1 per pull, so once they have separated they meet again before they cross. Below, "the paths meet" means at a point after the first pull.

Let $\rho$ follow $\bar\pi$ until the paths meet and then follow $\pi$. This is a legal strategy: whether $\pi$ passes through the current point $(i, j)$ of $\rho$ depends only on $x_{1..i}$ and $y_{1..j}$, which $\rho$ knows. If $\pi$ asks for result $i + 1$ of $x$ or result $j + 1$ of $y$ before it reaches $(i, j)$, it never passes through $(i, j)$. The tie rule adds the machine $\pi$ pulled last, which the same results determine. Let $G \ge 0$ be the number of machine 1 pulls of $\rho$ minus that of $\pi$. $G = 0$ if the paths meet. If they do not, $G$ is the final gap $i - i'$ between the counts of $\bar\pi$ and $\pi$.

Swapping the two stacks swaps the paths and mirrors them, so $G(x, y) = G(y, x)$. $\rho$ pulls machine 1 first and $\pi$ is optimal among the strategies that pull machine 2 first, so

```math
D_n(A, B) \ge \mathrm{E}_{AB}\left[(\theta_1 - \theta_2)\,G\right],
```

where $`\mathrm{E}_{AB}`$ takes $\theta_1 \sim A$ and $\theta_2 \sim B$. Let $g$ be the density of $B$ divided by that of $A$. With $\ell(\theta) = p\log\theta + (1 - p)\log(1 - \theta) \le 0$, $`g = e^{\tau\ell}/\mathrm{E}_A[e^{\tau\ell}]`$. Both $\ell$ and $g$ rise on $(0, p)$ and fall on $(p, 1)$. Write the bound under $`\mathrm{E}_{AA}`$ with the factor $g(\theta_2)$, average it with its mirror image, and use the symmetry of $G$ once more to keep only $\theta_1 < \theta_2$:

```math
D_n(A, B) \ge \tfrac{1}{2}\mathrm{E}_{AA}\left[(g(\theta_2) - g(\theta_1))(\theta_1 - \theta_2)\,G\right] = \mathrm{E}_{AA}\left[(g(\theta_1) - g(\theta_2))(\theta_2 - \theta_1)\,G;\ \theta_1 < \theta_2\right]. \tag{M}
```

There is no error term, and the right side vanishes with $\tau$. Split it into a **gain**, where $g(\theta_1) > g(\theta_2)$, and a **loss**, where $g(\theta_1) < g(\theta_2)$. On the loss part $\theta_1 < p$, since $g$ falls on $(p, 1)$. The constants $c$ and $C$ in the two claims below serve every $\tau \le 1/2$ and do not depend on $\gamma$, which is chosen at the end.

### The gain

> **Claim.** The gain is at least $`c\min(1, \tau\log n)\,n^{-r}`$ for $n$ large.

*Proof.* Take $\theta_1 \in [p/2, p]$ and $\zeta \le \kappa\delta$ with a small constant $\kappa > 0$ that depends only on $\mathcal{K}$ and is fixed before the other constants, and suppose $\sigma(y) = n$. Then $\pi$ never pulls machine 1 and $\bar\pi$ does, so the paths never meet and $G \ge 1$.

*The weight.* For $\theta_1 < p$, $\ell(p) - \ell(\theta_1) \le p\log(p/\theta_1)$, because $\log\frac{1 - p}{1 - \theta_1} < 0$. So here $\ell(\theta_1) \ge \ell(p) - \log 2 \ge -2\log 2$. Also $\ell(\theta_2) \le (1 - p)\log\zeta$, so $\ell(\theta_1) - \ell(\theta_2) \ge c\log n$ for $n$ large. Since $`\mathrm{E}_A[e^{\tau\ell}] \le 1`$ and $\tau \le 1$, $g(\theta_1) \ge e^{\tau\ell(\theta_1)} \ge 1/4$. So $g(\theta_1) - g(\theta_2) = g(\theta_1)\big(1 - e^{-\tau(\ell(\theta_1) - \ell(\theta_2))}\big) \ge c\min(1, \tau\log n)$. And $\theta_2 - \theta_1 \ge (1 - p)/2$.

*The probability.* Under $`\mathrm{E}_{AA}`$, $`\mathrm{P}(\zeta \le \kappa\delta) \ge c\,(\kappa\delta)^b = c\kappa^b n^{-r}`$. It remains to show $\mathrm{P}(\sigma(y) = n \mid \zeta) \ge c$ for $\zeta \le \kappa\delta$. Let $K = \lceil 1/(\kappa\delta)\rceil$. The first $K$ results of machine 2 are all wins with probability at least $(1 - \kappa\delta)^K \ge c$. Given that, with probability at least $1 - 1/e$ the number of losses in the next $i$ results is at most $1 + 2\kappa\delta i$ for every $i$, by the supermartingale of Lemma U. On both events $\pi$ never leaves machine 2:

- During the first $K$ wins it stays by Lemma W.
- After $j \ge K$ pulls, $\zeta$ has a Beta posterior with mean $z_j \le (b_2 + 1)/K + 2\kappa\delta \le (b + 4)\kappa\delta$. By (B1) for $\eta$ and (B3), $`n\,\mathrm{E}(\zeta - \eta)^+ \le n\,\mathrm{E}\left[\zeta\,\mathrm{P}(\eta < \zeta \mid \zeta)\right] \le Cn\,z_j^{1 + b} \le C\kappa^{1 + b}`$, while $\mathrm{E}(\eta - \zeta)^+ \ge (1 - p) - z_j \ge (1 - p)/2$. For small $\kappa$, Lemma X says that machine 2 is strictly better. $\square$

> **Lemma X.** With $m$ pulls left, let $U$ and $V$ be machines with independent loss rates $u$ and $v$. If $`m\,\mathrm{E}(v - u)^+ < \mathrm{E}(u - v)^+`$, then $V$ is strictly the better first pull.

*Proof.* A strategy that pulls $U$ first pulls it $M \ge 1$ times, and it earns $`\mathrm{E}[M(v - u)] \le m\,\mathrm{E}(v - u)^+ - \mathrm{E}(u - v)^+ < 0`$ more than pulling $V$ throughout. $\square$

### When the other machine must be tested

> **Lemma C.** With $m$ pulls left, let $U$ and $V$ have independent Beta loss rates $u$ and $v$, and let $V$ be at least as good a first pull as $U$. Let $1 \le K \le m/2$, let $W$ be the event that the first $K$ results of $U$ are wins, and let $P = \mathrm{P}(W, u \le 1/K)$. Then for every $\varepsilon > 0$
> ```math
> 0.15\,P\ \mathrm{P}(v \ge 2/K) \le m\,e^{-\varepsilon K} + m\,\varepsilon\,\mathrm{P}(W)\,\mathrm{P}(v < \varepsilon) + \mathrm{P}\left(v < \frac{1}{K} + \frac{4}{mP}\right).
> ```

In words: if $V$ is still the better pull, then $U$ is unlikely to be excellent, or $V$ may be excellent itself.

*Proof.* Let $\pi_V$ be optimal among the strategies that pull $V$ first, with the tie rule. Let $\sigma$ be its number of $V$ pulls before its first $U$ pull ($m$ if there is none) and $N$ its number of $U$ pulls. Let $f$ be the index of $`U`$'s first loss and $f_V$ that of $`V`$'s. Three facts:

- $\sigma$ depends only on $`V`$'s results, so $(\sigma, v)$ is independent of $`U`$'s results and $u$.
- $V$ is at least as good now, so by Lemma W $\sigma \ge \min(f_V, m)$.
- When $\pi_V$ switches to $U$, it stays through $`U`$'s first loss or to the end. So $N \ge \min(f, m - \sigma)$.

Let $T = f$ if $f \le K$, and $T = m$ on $W$. This is a stopping time of $`U`$'s results with $T \ge 1$. Let $D$ be the advantage of pulling $U$ first. By (E1) of Step 11, $0 \ge D \ge \mathrm{E}\left[(T - N)^+(v - u)\right]$. Let $Q$ be the event $\sigma > m - K$.

- *Where $`f \le K`$,* $(T - N)^+ = (f - N)^+$ is 0 unless $m - \sigma < f$, which implies $Q$, and it is at most $f$. Given $u$, $`\mathrm{E}[f\,1\{f \le K\}] \le 1/u`$. So this part is at least $`-\mathrm{E}[f u\,1\{f \le K\}\,1_Q] \ge -\mathrm{P}(Q)`$.
- *On $`W`$,* $(T - N)^+ = m - N$ is the number of $V$ pulls, which lies between $\sigma$ and $m$. So this part is at least $`\mathrm{E}\left[1_W\,\sigma\,(v - u)^+\right] - m\,\mathrm{E}\left[1_W(u - v)^+\right]`$, and the first term is at least $`P\,\mathrm{E}\left[\sigma(v - 1/K)^+\right]`$ by independence.

Use half of $`P\,\mathrm{E}[\sigma(v - 1/K)^+]`$ with $\sigma \ge \min(f_V, m)$, and the other half on $Q$, where $\sigma \ge m/2$:

```math
0 \ge \tfrac{1}{2}P\,\mathrm{E}\left[\min(f_V, m)(v - \tfrac{1}{K})^+\right] - m\,\mathrm{E}\left[1_W(u - v)^+\right] - \mathrm{E}\left[1_Q\left(1 - \tfrac{m}{4}P(v - \tfrac{1}{K})^+\right)\right].
```

The last expectation is at most $\mathrm{P}\left(v < \frac{1}{K} + \frac{4}{mP}\right)$, since the bracket is at most 1 and is positive only there. For the first, $\mathrm{E}[\min(f_V, m) \mid v] = (1 - (1 - v)^m)/v$, which is at least $(1 - 1/e)/v$ when $v \ge 2/K \ge 1/m$, and then $(v - 1/K)/v \ge 1/2$. So that expectation is at least $`0.3\,\mathrm{P}(v \ge 2/K)`$. For the second, $\mathrm{P}(W \mid u) = (1 - u)^K \le e^{-\varepsilon K}$ where $u > \varepsilon$, and $`(u - v)^+ \le \varepsilon\,1\{v < \varepsilon\}`$ where $u \le \varepsilon$. $\square$

### A machine that is still held has a small loss rate

> **Lemma L.** There are constants $C$ and $m_0$ such that the following holds for $m_0 \le m \le n$ and $K = \lceil m^{1/(1 + b)}\rceil$. Let $y$ be a record with $l \ge 1$ losses, and let $z$ be the mean loss rate of $B + y$. If $D_m(A, B + y) \le 0$, then $`z \le (C\log n)^2\,K^{-l/(b + l)}`$.

*Proof.* Apply Lemma C with $U$ a fresh machine with belief $A$ and $V$ with belief $B + y$, so $v \sim \mathrm{Beta}(\beta, \cdot)$ with $\beta = b_2 + l \ge b + l$. On $\mathcal{K}$ the parameter $b$ is bounded below, so $K \le m/2$ for $m \ge m_0$, as Lemma C needs. Take $\varepsilon = C_1\log n/K$. If $Kz \le C\log n$, the claim holds. Otherwise $\mathrm{P}(v < 2/K) \le 2(2e/(Kz))^\beta \le 1/2$ by (B1), because $\beta \ge 1$. The prior $A$ gives $P \ge cK^{-b}$ and $\mathrm{P}(W) = \mathrm{E}(1 - \eta)^K \le CK^{-b}$. Since $K^{1 + b} \ge m$ and $(K - 1)^{1 + b} \le m$,

```math
m\,\varepsilon\,\mathrm{P}(W) \le C\log n \cdot mK^{-1-b} \le C\log n, \qquad \frac{1}{K} + \frac{4}{mP} \le \frac{1}{K} + \frac{CK^b}{m} \le \frac{C}{K}.
```

For a large constant $C_1$ the term $`m\,e^{-\varepsilon K} = m\,n^{-C_1}`$ is at most a quarter of the left side of Lemma C. By (B1), with $x = \varepsilon$ and $x = C/K$, the other two terms are at most $C\log n\left(\frac{C\log n}{Kz}\right)^\beta$ together. So $cK^{-b} \le C\log n\left(\frac{C\log n}{Kz}\right)^\beta$, that is $`Kz \le C\log n\,(CK^b\log n)^{1/\beta} \le (C\log n)^2K^{b/\beta}`$, and $b/\beta \le b/(b + l)$. $\square$

Let $C_2$ be a constant with $\theta^{C_2\log n - 1} \le Cn^{-3}$ for every $\theta \le p$ and every $p$ on $\mathcal{K}$. Let $\bar b$ be the largest $b$ on $\mathcal{K}$, and let $c_5 = \frac{1}{2(1 + \bar b)^2}$ and $c_3 = c_5/2$. Since $l/(b + l) \ge 1/(1 + b)$, Lemma L gives $z \le n^{-c_5}$ whenever $m \ge n/3$ and $n$ is large.

### No early return

> **Lemma R.** Let $n$ be large. Let $x$ be a record of $w \le C_2\log n$ wins followed by one loss, and $y$ a record of $j$ pulls with $l \ge 1$ losses. Let $m = n - j$ and $m' = m - w - 1 \ge 1$. Suppose that $D_m(A, B + y) \le 0$, and that $m \ge n^{c_3}$ or the mean loss rate $z$ of $B + y$ is at most $n^{-c_5/2}$. Then $D_{m'}(A + y, B + x) > 0$.

In words: if machine 2 with the results $y$ is good enough to be kept against a fresh machine 1, it beats a machine 1 that has just lost after a short run of wins.

*Proof.* Let $u$ be the loss rate under $A + y$, with mean $z'$ and first parameter $b + l$, and $v$ the loss rate under $B + x$, with mean $z_x$ and first parameter $b' = b_2 + 1 \ge b + 1$. Then $z' \le Cz$, and $z_x = (b_2 + 1)/(s_2 + w + 1) \ge c/\log n$, so (B1) gives $\mathrm{P}(v < x') \le (Cx'\log n)^{b'}$ for $x' > 0$. In each case below $z'$ is at most a negative power of $n$, so $y$ contains a win, and $\mathrm{E}(v - u)^+ \ge z_x - z' \ge c/\log n$. By (B3),

```math
m'\,\mathrm{E}(u - v)^+ \le m'\,\mathrm{E}\left[u\,(Cu\log n)^{b'}\right] \le (C\log n)^{C}\,m'\,z'^{\,1 + b'}. \tag{R}
```

*Case 1: $`m < n^{c_3}`$, so $`z \le n^{-c_5/2}`$.* The right side of (R) is at most $(C\log n)^C n^{c_3 - (c_5/2)(1 + b')} \le (C\log n)^C n^{-(c_5/2)b'}$, since $c_3 = c_5/2$. Lemma X, with $B + x$ as $U$ and $A + y$ as $V$, gives the claim.

*Case 2: $`m \ge n^{c_3}`$ and $`l > L`$,* with a constant $L$ chosen now. By Lemma L, $`z' \le (C\log n)^2\,n^{b/(b + L)}K^{-1}`$ with $K \ge m^{1/(1 + b)}$. Since $1 + b' \ge 2 + b$, the right side of (R) is at most $`(C\log n)^C\,n^{(1 + b')b/(b + L)}\,m^{-1/(1 + b)}`$. Here $m^{-1/(1+b)} \le n^{-c_3/(1 + \bar b)}$, so a large $L$, depending only on $\mathcal{K}$, makes this a negative power of $n$. Lemma X gives the claim again.

*Case 3: $`m \ge n^{c_3}`$ and $`1 \le l \le L`$.* Now $m' \ge m/2$. Suppose $D_{m'}(A + y, B + x) \le 0$, and apply Lemma C with $m'$ pulls left, $U$ with belief $A + y$ and $V$ with belief $B + x$. Let

```math
c_4 = \frac{c_3}{2(1 + \bar b)(\bar b + L)}, \qquad K' = \lceil n^{c_4}\,m'^{1/(1 + b')}\rceil, \qquad \varepsilon = \frac{C_1\log n}{K'}.
```

$K' \le m'/2$ for $n$ large, since $b'/(1 + b') \ge 1/2$ and $c_4 \le c_3/4$ if $L \ge 2$. The first parameter $b + l$ of $u$ lies in a compact set and the second is at least $a_1$, so (B2) gives $P \ge \frac{1}{4}\mathrm{P}(u \le 1/K') \ge c\min\left(1, \frac{1}{K'z'}\right)^{b + l}$.

*$`P`$ is large enough.* By Lemma L, $`z' \le (C\log n)^2\,m^{-\frac{l}{(1 + b)(b + l)}}`$, so

```math
(K'z')^{b + l}\,m'^{-\frac{b'}{1 + b'}} \le (C\log n)^C\,n^{c_4(b + L)}\,m^{e}, \qquad e = \frac{b + l - b'}{1 + b'} - \frac{l}{1 + b} \le \frac{l - 1}{2 + b} - \frac{l}{1 + b} = -\frac{l + 1 + b}{(1 + b)(2 + b)} \le -\frac{1}{1 + b},
```

where the first inequality uses $b' \ge b + 1$ and the last one $l \ge 1$. By the choice of $c_4$, the product is at most $(C\log n)^C n^{-c_3/(2(1 + \bar b))}$. Hence, with $c_6 = c_3/(4(1 + \bar b))$ and $n$ large, $`P\,m'^{b'/(1 + b')} \ge n^{c_6}`$. The case $K'z' < 1$ gives the same, since then $P \ge c$ and $m'^{1/2} \ge n^{c_3/3}$.

*Each term of Lemma C is small against $`P`$.* $\mathrm{P}(v \ge 2/K') \ge 1/2$ for $n$ large, so the left side is at least $0.07P$. On the right:

- $m'e^{-\varepsilon K'} = m'n^{-C_1}$ is small against $P \ge n^{-1}$ for $C_1 = 3$ and $n$ large.
- $\mathrm{P}(W) \le \mathrm{P}(u \le \varepsilon) + n^{-C_1}$, and $`\mathrm{P}(u \le \varepsilon) \le (\varepsilon K')^{b + l}\,\mathrm{P}(u \le 1/K') \le (C\log n)^C P`$, because $y$ contains a win, so the second parameter of $u$ exceeds 1 and the density of $u$ divided by $u^{b + l - 1}$ does not increase. So $`m'\varepsilon\,\mathrm{P}(W)\,\mathrm{P}(v < \varepsilon) \le (C\log n)^C\left[m'K'^{-1-b'}P + n^{1 - C_1}\right] \le (C\log n)^C\left[n^{-c_4(1 + b')}P + n^{1 - C_1}\right]`$.
- $\mathrm{P}\left(v < \frac{1}{K'} + \frac{4}{m'P}\right) \le (C\log n)^{b'}\left[K'^{-b'} + (m'P)^{-b'}\right]$. Here $K'^{-b'} \le m'^{-b'/(1 + b')} \le n^{-c_6}P$. And $`(m'P)^{-b'} = P\left(P\,m'^{b'/(1 + b')}\right)^{-(1 + b')} \le n^{-c_6}P`$.

So for $n$ large the right side is below $0.07P$, a contradiction. $\square$

### The loss

> **Claim.** The loss is at most $`C\tau\,n^{-r}`$ for $n$ large.

*Proof.* On the loss part, $g(\theta_2) - g(\theta_1) = g(\theta_2)\left(1 - \frac{g(\theta_1)}{g(\theta_2)}\right)$ and $1 - \frac{g(\theta_1)}{g(\theta_2)} \le \tau(\ell(\theta_2) - \ell(\theta_1)) \le \tau(\ell(p) - \ell(\theta_1)) \le \tau\log(p/\theta_1)$. The factor $g(\theta_2)$ turns $`\mathrm{E}_{AA}`$ into $`\mathrm{E}_{AB}`$. Bound $\theta_2 - \theta_1$ by 1 and drop the condition $\theta_1 < \theta_2$, since every term is nonnegative:

```math
\text{loss} \le \tau\,\mathrm{E}_{AB}\left[\log(p/\theta_1)\,G;\ \theta_1 < p\right].
```

Let $f$ be the index of the first loss in machine 1's stack $x$, and $\sigma = \sigma(y)$. Call the stacks *typical* if $f \le C_2\log n$ and, for each $j$ with $n/2 \le j < \sigma$, the mean loss rate $z_j$ of $B + y_{1..j}$ is at most $n^{-c_5/2}$.

**On typical stacks, $`G = 0`$ if $`\sigma \le n - f`$, and $`G \le f`$ otherwise.**

- *Path of $`\bar\pi`$, machine 1.* $\bar\pi$ starts on machine 1, which it treats as a machine with belief $B$ against $A$. Since $D_n(A, B) \le 0$, it stays through the first loss, by Lemma W. At that point the record $x_{1..f}$ has one loss and mean loss rate at least $c/\log n$. By Lemma L with $m = n - f$, $D_{n-f}(A, B + x_{1..f}) > 0$. So $\bar\pi$ leaves machine 1 after exactly $f$ pulls.
- *Path of $`\bar\pi`$, machine 2.* It then stays on machine 2 through machine 2's first loss, by Lemma W. Take $j < \min(\sigma, n - f)$ at or after that loss. Then $j < \sigma$ gives $D_{n-j}(A, B + y_{1..j}) \le 0$. Lemma R applies to $x_{1..f}$ and $y_{1..j}$, because either $n - j \ge n^{c_3}$ or $j \ge n/2$ and the stacks are typical. It gives $D_{n-j-f}(A + y_{1..j}, B + x_{1..f}) > 0$, so $\bar\pi$ pulls machine 2 again. Hence the path of $\bar\pi$ runs from $(f, 0)$ straight to $(f, \min(\sigma, n - f))$.
- *Path of $`\pi`$.* $\pi$ pulls machine 2 $\sigma$ times. If $\sigma < n$, it switches to machine 1 and stays through the loss at $f$, or to the end.

If $\sigma \le n - f$, both paths pass through $(f, \sigma)$, so they meet and $G = 0$. If $\sigma > n - f$, $\bar\pi$ ends with $f$ pulls of machine 1, so $G \le f$.

**The probability that machine 2 is held almost to the end.** Let $k_0 = \lceil C_2\log n\rceil$. We show that $`\mathrm{P}(\sigma > n - k_0) \le C\,n^{-r}`$ when $y$ comes from the prior $B$. This is the argument of Lemma U, and it is simpler here because $\sigma$ depends only on $y$. Let $h = \lceil n/2\rceil$, let $H$ be the record $y_{1..h}$ with $\sigma > h$, and let $z$ be the mean of $\zeta$ given $H$. From $H$ let $T$ be the stopping time of machine 1's results in Lemma U: the first $k \ge 1$ with more than $1 + zk/2$ losses, or $m_1 = n - h$ if there is none. $\pi$ is optimal at $H$, so (E2) gives $\mathrm{E}[(T - N)^+(\zeta - \eta)^+ \mid H] \le \mathrm{E}[T(\eta - \zeta)^+ \mid H] \le C$, by the bound in Lemma U. If $\sigma > n - k_0$, then $N < k_0 \le n/8$. Given $H$, the event $\sigma > n - k_0$ and $\zeta$ are independent of $\eta$ and $T$. Where $\eta \le z/4$ and $\zeta \ge z/2$, $\zeta - \eta \ge z/4$, and $T = m_1$ has probability at least $1 - 1/e$ given such an $\eta$. So

```math
c\,n\,z\,\mathrm{P}(\eta \le z/4)\ \mathrm{P}(\sigma > n - k_0,\ \zeta \ge z/2 \mid H) \le C.
```

With $\mathrm{P}(\eta \le z/4) \ge cz^b$ and Chebyshev for $\zeta < z/2$, $`\mathrm{P}(\sigma > n - k_0 \mid H) \le \min\left(1, \frac{C}{n\,z^{1 + b}}\right)`$. As in Lemma U, $`\mathrm{P}(z < x) \le 2\,\mathrm{P}(\zeta < 2x) \le Cx^{b_2}`$. Splitting at $z = 2^i\delta$ and using $n\delta^{1 + b} = 1$,

```math
\mathrm{P}(\sigma > n - k_0) \le C\delta^{b_2} + \frac{C}{n}\sum_{i \ge 0}(2^i\delta)^{b_2 - 1 - b} \le C\delta^{b_2} \le C\delta^b = C\,n^{-r},
```

because $b_2 - 1 - b \le -1/2$ makes the sum geometric.

**Stacks that are not typical.** Given $\theta_1 < p$, $\mathrm{P}(f > C_2\log n \mid \theta_1) \le \theta_1^{C_2\log n - 1} \le Cn^{-3}$ by the choice of $C_2$. Now let $h = \lceil n/2\rceil$ and suppose $\sigma > h$. Then $z_h \le n^{-c_5}$: by Lemma L if $y_{1..h}$ contains a loss, and because $z_h \le C/n$ if it does not. Write $x_1 = n^{-c_5/2}$. By (B3) and Markov's inequality for a high fixed moment, $\mathrm{P}(\zeta > x_1/8 \mid y_{1..h}) \le n^{-3}$. If $\zeta \le x_1/8$, the later results contain more than $nx_1/4$ losses with probability at most $e^{-cnx_1}$, by Chernoff's bound, since their mean is at most $nx_1/16$. Otherwise $z_j \le z_h + \frac{nx_1/4}{n/2} \le n^{-c_5} + x_1/2 \le x_1$ for every $j \ge h$. So the stacks fail the second condition with probability at most $Cn^{-3}$, and this event depends only on $y$.

**Sum.** $G \le n$ always. $(x, \theta_1)$ and $(y, \theta_2)$ are independent, so

```math
\mathrm{E}_{AB}\left[\log(p/\theta_1)\,G;\ \theta_1 < p\right] \le \mathrm{E}_A\left[\log(p/\theta_1)\,f;\ \theta_1 < p\right]\,\mathrm{P}(\sigma > n - k_0) + n \cdot Cn^{-3}\,\mathrm{E}_A\left[\log(p/\theta_1);\ \theta_1 < p\right].
```

Given $\theta_1 < p$, $\mathrm{E}[f \mid \theta_1] \le 1/(1 - p)$, and $`\mathrm{E}_A[\log(p/\theta_1);\ \theta_1 < p] \le C`$ because $a_1$ is bounded below. So the right side is at most $`C\,n^{-r} + C\,n^{-2} \le C\,n^{-r}`$. $\square$

### Conclusion

By (M) and the two claims, for $n$ large

$$D_n(A, B) \ge \left[c\min(1, \tau\log n) - C\tau\right]n^{-r}.$$

If $\tau\log n \le 1$, the bracket is $\tau(c\log n - C) > 0$ for $n$ large. If $\tau\log n > 1$, it is at least $c - C\gamma$, which is positive for $\gamma = \min(\frac{1}{2}, \frac{c}{2C})$. Either way $D_n(A, B) > 0$, which contradicts the assumption $D_n(A, B) \le 0$. $\square$

**Why the factor $`\log n`$ appears.** Near $B = A$ the gain and the loss both have order $n^{-r}$, and at $B = A$ they cancel. Extra data on machine 2 makes a near-perfect machine 2 less likely by a factor $1 - c\tau\log n$, because its loss rate would have to be as small as a power of $1/n$. Ordinary win rates change by a factor $1 \pm C\tau$ only. So the case that decides the sign is machine 2 being near-perfect, and that case is what more data makes rarer.

**Checks.** `mirror_check` in [`invariants.py`](invariants.py) confirms Lemma W, $G \ge 0$, the symmetry of $G$, that $\pi$ earns the optimal value of pulling machine 2 first, and that $\rho$ earns no more than that of machine 1. It works in exact rational arithmetic at 60 random equal-mean priors with $n \le 4$, over all results. It caught 9 of 10 planted errors. The tenth lowers the reward of $\rho$, which an upper bound cannot reveal. In a one-off float run, Lemma C held at each of 4,429 random pairs of machines with 3 to 18 pulls left, for each whole $K \le m/2$, and Lemma W at every state below them. The right side of Lemma C exceeded the left by a factor of 21 or more in a search for the tightest pair with up to 60 pulls left, so this run could only have caught a large error in the lemma. [`long_horizons/near_diagonal.py`](long_horizons/near_diagonal.py) estimates the gain and the loss per unit of $\tau$ as $\tau \to 0$, by Monte Carlo ([`results/near-diagonal.txt`](results/near-diagonal.txt)). For five priors $A$ the loss is 0.14 to 0.19 of the gain at $n = 10$ and 0.04 to 0.07 at $n = 60$. Paths that Lemmas L and R rule out for large $n$ occur in 0.8 to 7.4 percent of the runs at $n = 10$ and in 0.01 to 0.41 percent at $n = 60$. These runs agree with the proof and are not part of it.


## Step 15. Every n up to about three times s₁/b₁

Zhang and Wu (2023) prove the conjecture for $n \le e$, where $e = s_1/b_1 = 1 + a_1/b_1 = 1/(1 - p)$. This step reaches $n \le 3e$. It uses the exact formula of Step 13: at these horizons each pair has $v = 0$.

> **Theorem.** Let $q \le p$, $s_2 \ge s_1$ and $B \ne A$. If $2 \le n \le \lfloor e \rfloor + \lfloor 2e \rfloor + 2$, then $D_n(A, B) > 0$.

Since $\lfloor e \rfloor + \lfloor 2e \rfloor > 3e - 2$, every $n \le 3/(1 - p)$ is covered.

| Machine 1's mean | Zhang and Wu | Step 15 |
|---|---|---|
| any $p > 0$ | $n \le 1$ | $n \le 5$ |
| $p \ge 1/2$ | $n \le 2$ | $n \le 8$ |
| $p \ge 2/3$ | $n \le 3$ | $n \le 11$ |
| $p \ge 3/4$ | $n \le 4$ | $n \le 14$ |
| $p \ge 9/10$ | $n \le 10$ | $n \le 32$ |
| $p \ge 99/100$ | $n \le 100$ | $n \le 302$ |

The first row gives $n \le 5$ for all priors without the calculations of Steps 5 to 7. From $p = 3/4$ on, the horizons go past the $n \le 11$ of Step 9.

*Proof.* Induction on $n$. Write $N(p)$ for the upper limit, which does not fall as $p$ grows. The theorem at smaller horizons, with $D_1 = p - q$, gives:

> (\*) If $m < n$, the mean of $X$ is at least $p$ and at least the mean of $Y$, and $Y$ has at least as much data as $X$, then $D_m(X, Y) \ge 0$. If also $m \ge 2$ and $X \ne Y$, then $D_m(X, Y) > 0$.

**Reduction.** If $s_2 = s_1$, then $p > q$ and strict dominance (Step 4) applies. If $s_2 > s_1$ and $q < p$, the reduction of Step 5 moves machine 2 to mean $p$ without raising $D_n$ or changing $s_2$. So let $p = q$ and $s_2 = \lambda s_1$ with $\lambda > 1$, which makes $b_2 = \lambda b_1$. **Suppose $`D_n(A, B) \le 0`$.**

**The formula with ties.** Let the stopping rule of Step 13 leave a machine only when the other one is strictly better: with results $\eta$ of length $v$, it stops at the first $v \ge 1$ with $D_{n-v}(A, B + \eta) > 0$, or at $v = n$. The proof of the formula goes through, because $D(0, j) \le 0$ for $1 \le j < \sigma_2$ and $D(0, \sigma_2) > 0$ when $\sigma_2 < n$. So does the proof of $L_0 \ge 0$. By Lemma W (Step 14) and $D_n(A, B) \le 0$, every string of fewer than $n$ wins is live.

**The main term is positive.** In $L_0 = \sum_k \mathrm{E}\left[(\theta_1 - \theta_2) f_k(\theta_1) f_{n+1-k}(\theta_2)\right]$, each pair of terms $k$ and $n + 1 - k$ has a nonnegative sum by Lemma T. For $k = 1$ and $k = n$, $f_1 = 1$ and the sum is

```math
\mathrm{E}\left[(\theta_1 - p) f_n(\theta_1)\right] - \mathrm{E}\left[(\theta_2 - p) f_n(\theta_2)\right] = \int_0^1 h(c)\,f_n'(c)\,dc,
```

with $h = a - b$ from part (i) of the proof of Lemma T. There $h(p) > 0$, because the integrand $(1 - \rho)(\phi - \ell)$ is positive outside $[u_1, u_2]$, and the signs of $h'$ then give $h > 0$ on $(0, 1)$. The polynomial $f_n$ does not decrease and is not constant: $f_n(1) = 1$ because strings of wins are live, and $f_n(0) = 0$ because after $n - 1$ losses $D_1 > 0$. So $L_0 > 0$.

**It remains to show $`v(\xi, \eta) = 0`$ for each pair**, since then $D_n(A, B) \ge L_0 > 0$, a contradiction. Let $\xi$ be live with $i$ results and $l$ losses, let $\eta$ be stopped with $j$ results and $l'$ losses, and let $m = n - i - j \ge 1$. We show $D_m(A + \xi, B + \eta) \ge 0$. The belief $A + \xi$, or $B + \xi$, has a mean above $p$ exactly when the share of losses in $\xi$ is below $1/e$, that is when $i > le$.

- **$`i > le`$.** Since $\xi$ is live, $D_{n-i}(A, B + \xi) \le 0$, and $n - i \ge 2$. If $i \le le$, the mean of $B + \xi$ is at most $p$, and (\*) gives $D_{n-i}(A, B + \xi) > 0$.
- **$`l = 0`$.** Since $\eta$ is stopped, $D_{n-j}(A, B + \eta) > 0$. Lemma W, applied to $i$ wins of machine 1, gives $D_m(A + \xi, B + \eta) \ge 0$.
- **$`l' = 0`$** does not occur, because strings of wins are live.
- **$`1 \le l \le l'`$.** Suppose $D_m(A + \xi, B + \eta) < 0$. The second parameters satisfy $b_1 + l \le b_2 + l'$. If the first parameter of $B + \eta$ is at most that of $A + \xi$, Lemma D (Step 4) gives a contradiction. Otherwise $B + \eta$ has more data, so by (\*) its mean exceeds that of $A + \xi$, which exceeds $p$. Hence $j > l'e$.
  - *If $`l' = l`$,* comparing the two loss rates, $\frac{\lambda b_1 + l}{\lambda s_1 + j} < \frac{b_1 + l}{s_1 + i}$, which rearranges to
    $$(\lambda - 1)(b_1 i - l s_1) + (b_1 + l)(i - j) < 0.$$
    Here $b_1 i > l s_1$ because $i > le$, so $j > i$. Then $B + \eta$ is $B + \xi$ after $j - i$ further wins, and Lemma W turns $D_{n-i}(A, B + \xi) \le 0$ into $D_{n-j}(A, B + \eta) \le 0$. But $\eta$ is stopped.
  - *If $`l' > l`$,* then $i \ge \lfloor le \rfloor + 1$ and $j \ge \lfloor l'e \rfloor + 1$, so $n \ge i + j + 1 \ge \lfloor e \rfloor + \lfloor 2e \rfloor + 3$, which is too large.
- **$`l > l' \ge 1`$.** Here $l \ge 2$, so $i \ge \lfloor 2e \rfloor + 1$ and $j + m = n - i \le \lfloor e \rfloor + 1$. We show by induction on $h$ that $D_h(A + \xi, B + \eta') \ge 0$ for every record $\eta'$ with at least one loss and $k$ results, whenever $h \ge 1$ and $k + h \le \lfloor e \rfloor + 1$. Since $k \le \lfloor e \rfloor$, the mean of $B + \eta'$ is at most $p$, which settles $h = 1$. For $h \ge 2$, both beliefs that can follow $B + \eta'$ satisfy the claim at horizon $h - 1$, so $T_2 = 0$ in the identity of Step 2 and $D_h = T_1 \ge 0$. Take $\eta' = \eta$ and $h = m$. $\square$

**Where the argument stops.** The limit on $n$ enters only through (\*) and the loss counts. So if the conjecture holds at every horizon below $n$, with $D > 0$ for $B \ne A$ from horizon 2 on, the same steps give a rule for each pair with $v > 0$: $l$ and $l'$ are at least 1 and differ, $i > le$, and $n \ge \lfloor le \rfloor + \lfloor l'e \rfloor + 3$. This does not need $D_n(A, B) \le 0$. If $D_{n-1}(A, B^+) > 0$, the rule stops on every first result by Theorem 5.1, and there are no pairs. If not, Lemma W keeps strings of wins live. Step 13's own rule stops already at $D \ge 0$. The argument covers it too, with a strict form of Lemma W: if $D_n(X, Y) < 0$, then $D_{n-1}(X, Y^+) < 0$. For if $D_{n-1}(X, Y^+) \ge 0$, Theorem 5.1 gives $D_{n-1}(X, Y^-) \ge 0$ as well, so $T_2 = 0$ in the identity of Step 2 and $D_n(X, Y) = T_1 \ge 0$. So claim P holds in the whole range of the theorem. For $l > l'$ the induction runs over records with at least $l'$ losses and $k + h \le \lfloor l'e \rfloor + 1$. Pairs with $v > 0$ do appear past the limit, so $D_n \ge L_0$ is no longer guaranteed there, and claim P is what is left to prove.

**Checks.** [`long_horizons/few_losses.py`](long_horizons/few_losses.py) lists the pairs with $v > 0$ in floating point and tests the rule ([`results/few-losses.txt`](results/few-losses.txt)). It met 920 such pairs in 424,981 random priors with $n = 8$ to 22, and none broke the rule. For $(l, l') = (3, 1)$ and $(1, 3)$, among others, a pair appears at the smallest $n$ the rule allows. `formula_check` in [`invariants.py`](invariants.py) tests the same rule in exact rational arithmetic. These runs are not part of the proof.

## Step 16. Priors for which the conjecture holds in full

Step 14 leaves a finite range of horizons open for each machine 1 prior. This step closes that range when machine 1 has few pseudo-losses.

> **Theorem.** For every $`a_* > 0`$ there is a $`b_* > 0`$ such that, for every $A$ with $`a_1 \ge a_*`$ and $`b_1 \le b_*`$, Berry's conjecture holds at every horizon $n$: $D_n(A, B) \ge 0$ for every machine 2 prior $B$ with $q \le p$ and $s_2 \ge s_1$. For $n \ge 2$ and $B \ne A$, $D_n(A, B) > 0$.

So the closed set $`\{a \ge a_*,\ b \le b_*\}`$, which contains an open region, has nothing left to prove. The proof gives no usable value of $`b_*`$.

```mermaid
flowchart TD
    R["b1 small,<br/>machine 2 has λ times the data"] --> S["n ≤ 3 s1/b1"]
    R --> L["n > 3 s1/b1"]
    S -->|"Step 15"| D["D_n > 0"]
    L --> B1["λ large"]
    L --> B2["λ bounded"]
    B1 -->|"exchange lemma<br/>or Lemma C"| D
    B2 -->|"mirror bound:<br/>gain beats loss"| D
```

### Notation and Beta facts

Write $a, b, s$ for $a_1, b_1, s_1$. As in Step 15, it is enough to treat $p = q$ and $s_2 = \lambda s$ with $\lambda > 1$, so $B = \mathrm{Beta}(\lambda a, \lambda b)$. Let $\mu = \lambda - 1$ and $\tau = s_2 - s_1 = \mu s$. By Step 15 we may assume $n > 3s/b$. Loss rates have the natural unit $1/s$ and pulls the unit $s$, so let

$$T = n/s > 3/b, \qquad \kappa = b\log T \ge b\log(3/b), \qquad r = \frac{b}{1 + b}, \qquad \delta = \frac{1}{s}T^{-1/(1 + b)}.$$

Then $(s\delta)^b = T^{-r}$. Assume $`a_* \le 1`$ and $`b_* \le a_*`$, so $a \le s \le 2a$. Constants $c, C > 0$ depend only on $`a_*`$, and "for $b$ small" means $`b \le b_*`$ with $`b_*`$ depending only on $`a_*`$. The constants are chosen in this order: $\varepsilon_1$ and $\Lambda_0$ (Claim 1), $\Lambda_1$ (Claim 2), $\Lambda = \max(\Lambda_0, \Lambda_1)$, $\kappa_0$ (Claim 4), and $`b_*`$ last. In Claims 1 and 2, $c$ and $C$ do not depend on $\Lambda_0$ or $\Lambda_1$. After Claim 2 they may depend on $\Lambda$. Since $T > 3/b$, $T$ is as large as we need for $b$ small, and $T^{Cb}$ need not be close to 1. **We assume $`D_n(A, B) \le 0`$ and derive a contradiction.** $\eta$ and $\zeta$ are the loss rates of machines 1 and 2, $f$ and $f_2$ the indices of their first losses, and $P_A$, $P_B$ the probabilities when a machine has prior $A$ or $B$.

- (S1) If $v$ has a Beta distribution with first parameter $\beta$ and mean $z$, and $0 < \beta' \le \beta$, then $\mathrm{P}(v < x) \le 2(ex/z)^{\beta'}$. For $ex \le z$ this follows from (B1) in Step 14, and for $ex > z$ the bound exceeds 1.
- (S2) $P_A(\eta < x) \le C(sx)^b$, by (S1) with $z = b/s$, since $b^{-b} \le e$. $P_A(\eta \le x) \ge c\min(1, sx)^b$: for $x \le 1/s$ and $v \le x$, $(1 - v)^{a - 1} \ge e^{-1}$, and the constant of the density is $\frac{\Gamma(a + b)}{\Gamma(a)\Gamma(b)} \ge \frac{b}{2}s^b$, because $`\Gamma(a + b) \ge \frac{a}{s}s^b\,\Gamma(a)`$ (Wendel's inequality, $b < 1$) and $\Gamma(1 + b) \le 1$. For $\lambda b \le 1$ and $\lambda \le \Lambda$, apply both bounds to $(\lambda a, \lambda b, \lambda s)$. Since $sx \le \lambda sx \le \Lambda sx$, they hold for $P_B(\zeta < x)$ with exponent $\lambda b$ and the same $sx$.
- (S3) For $k \in [1, 3]$ and real $K \ge 1$, $`\mathrm{E}_A\left[(1 - \eta)^K\eta^k\right] = \frac{\Gamma(b + k)}{\Gamma(b)}\cdot\frac{\Gamma(a + b)}{\Gamma(a)}\cdot\frac{\Gamma(a + K)}{\Gamma(a + K + b + k)} \le C\,b\left(\frac{s}{a + K}\right)^b(a + K)^{-k}`$.
- (S4) $`\mathrm{E}_A[-\log\theta_1] = \psi(a + b) - \psi(a) \le b\,\psi'(a) \le Cb/s`$. For $K \ge 0$, weighting by $(1 - \eta)^K\eta$ turns $A$ into $\mathrm{Beta}(a + K, b + 1)$, so $`\mathrm{E}_A\left[-\log\theta_1\,(1 - \eta)^K\eta\right] \le \frac{Cb}{a + K}\big(\psi(a + K + b + 1) - \psi(a + K)\big) \le \frac{Cb}{(s + K)^2}`$.

Two lemmas of Step 14 are needed in a sharper form.

> **Lemma C′.** In the setting of Lemma C, $`0.15\,P\,\mathrm{P}(v \ge 2/K) \le m\,\mathrm{E}\left[1_W(u - v)^+\right] + \mathrm{P}\left(v < \frac{1}{K} + \frac{4}{mP}\right)`$. If $v$ has mean $z$ and first parameter at least $\beta'$, then $`\mathrm{E}\left[1_W(u - v)^+\right] \le 2(e/z)^{\beta'}\,\mathrm{E}\left[(1 - u)^K u^{1 + \beta'}\right]`$.

The first inequality is the proof of Lemma C without its last sentence. For the second, $\mathrm{P}(W \mid u) = (1 - u)^K$, $`(u - v)^+ \le u\,1\{v < u\}`$, and (S1) applies.

> **Lemma X′.** With $m$ pulls left, let $U$ and $V$ have independent Beta loss rates $u$ and $v$, and let $f_U$ be the index of $`U`$'s first loss. If $`m\,\mathrm{E}(v - u)^+ < \mathrm{E}\left[\min(f_U, m)(u - v)^+\right]`$, then $V$ is strictly the better first pull.

*Proof.* If $U$ is at least as good, the best strategy that pulls $U$ first, with the tie rule, stays on it through its first loss (Lemma W). So it makes $M \ge \min(f_U, m)$ pulls of $U$, and it earns $`\mathrm{E}[M(v - u)] \le m\,\mathrm{E}(v - u)^+ - \mathrm{E}[\min(f_U, m)(u - v)^+] < 0`$ more than pulling $V$ throughout. Pulling $U$ first is then worse. $\square$

### Machine 2 with much more data

> **Claim 1.** There are $\Lambda_0$ and $\varepsilon_1 > 0$ such that $\lambda \ge \Lambda_0$ and $\kappa \le \varepsilon_1$ are impossible for $b$ small.

*Proof.* Let $\pi$ be optimal among the strategies that pull machine 2 first, with the tie rule, and use (E1) with the stopping time $\min(f, n)$. $\pi$ makes at least $\min(f_2, n)$ pulls of machine 2.

- *Where $`f \le n`$,* the term is at least $`-\mathrm{E}[f\eta;\ f \le n] \ge -P_A(f \le n)`$, because $`\mathrm{E}[f \mid f \le n, \eta] \le 1/\eta`$.
- *Where $`f > n`$,* $`n - N`$ is the number of machine 2 pulls. The term is at least $`P_A(f > n)\,\mathrm{E}_B[\min(f_2, n)\,\zeta] - n\,\mathrm{E}_A[\eta(1 - \eta)^n]`$. The first expectation is $`P_B(f_2 \le n)`$, and $`n\,\mathrm{E}_A[\eta(1 - \eta)^n] = n\,P_A(f = n + 1) \le \frac{nb}{s + n} \le b`$.

So $`0 \ge D_n \ge P_A(f > n)\,P_B(f_2 \le n) - P_A(f \le n) - b`$. Here $P_A(f \le n) \le \sum_{k < n}\frac{b}{s + k} \le \frac{b}{s} + b\log(1 + T)$, so $P_A(f \le n) + b \le C_3\kappa$. And

$$P_B(f_2 \le n) = 1 - \prod_{k < n}\left(1 - \frac{\lambda b}{\lambda s + k}\right) \ge 1 - \exp\left(-\lambda b\log(1 + T/\lambda)\right).$$

$\lambda\log(1 + T/\lambda)$ rises with $\lambda$, and at $\lambda = \Lambda_0$ it is at least $\frac{1}{2}\Lambda_0\log T$ once $T \ge \Lambda_0^2$. So $P_B(f_2 \le n) \ge 1 - e^{-\Lambda_0\kappa/2} \ge \min(\Lambda_0\kappa/4, 1/2)$. Take $\Lambda_0 = 16C_3$ and $\varepsilon_1 = 1/(8C_3)$. Then $C_3\kappa \le 1/8$, and the lower bound for $D_n$ is at least $\frac{7}{8}\min(4C_3\kappa, \frac{1}{2}) - C_3\kappa > 0$. $\square$

> **Claim 2.** There is $\Lambda_1 \ge \max(4, 4/\varepsilon_1)$ such that $\lambda \ge \Lambda_1$ and $\kappa \ge \varepsilon_1$ are impossible for $b$ small.

*Proof.* Apply Lemma C′ at the start, with $m = n$, $U$ machine 1 and $V$ machine 2, so $z = b/s$. Use $\beta' = \Lambda_1 b \le \lambda b$, $\gamma = \Lambda_1 b/4$ and $K = \lceil sT^{1 - \gamma}\rceil$. For $b$ small, $\beta' \le 1$, $\gamma \le 1/4$ and $K \ge 2$, and $T^{-\gamma} = e^{-\Lambda_1\kappa/4} \le e^{-1}$ gives $K \le n/2$. Note $T^\gamma = e^{\Lambda_1\kappa/4}$, and $(C/b)^{\beta'} \le 2$ for $b$ small.

- *$`P`$.* By (S2), $`P \ge \frac{1}{4}P_A(\eta \le 1/K) \ge c\,T^{-b(1 - \gamma)} \ge c\,e^{-\kappa}`$.
- *Left side.* By (S1), $\mathrm{P}(v < 2/K) \le 2\left(\frac{2e}{bT^{1 - \gamma}}\right)^{\beta'} \le 4e^{-\frac{3}{4}\Lambda_1\kappa} \le \frac{1}{2}$, so the left side is at least $0.07P$.
- *First term on the right.* By (S3) with $k = 1 + \beta'$, it is at most $`C\,b\,\frac{n}{K}\left(\frac{s}{K}\right)^b\left(\frac{es}{bK}\right)^{\beta'} \le C\,b\,T^{\gamma}\,T^{-b(1 - \gamma)}\,e^{-\frac{3}{4}\Lambda_1\kappa} \le C\,b\,P`$.
- *Second term.* $\frac{1}{K} + \frac{4}{nP} \le \frac{C}{sT}\left(e^{\Lambda_1\kappa/4} + e^{\kappa}\right) \le \frac{C}{sT}e^{\Lambda_1\kappa/4}$, so by (S1) the term is at most $2\left(\frac{C}{bT}\right)^{\beta'}e^{\beta'\Lambda_1\kappa/4} \le 4e^{-\frac{3}{4}\Lambda_1\kappa}$. Since $P \ge ce^{-\kappa}$, this is at most $`C\,e^{-(\frac{3}{4}\Lambda_1 - 1)\kappa}P \le C\,e^{-\Lambda_1\varepsilon_1/2}P`$.

For $\Lambda_1$ large and then $b$ small, the right side is below $0.07P$, a contradiction. $\square$

Let $\Lambda = \max(\Lambda_0, \Lambda_1)$. **From here on $`1 < \lambda \le \Lambda`$**, and $b$ is small enough that $\Lambda b \le 1/8$ and $b \le 1/200$. We use the bound (M) of Step 14, with its strategies $\pi$ and $\bar\pi$, the stopping rule $\sigma$ and the gap $G$.

### The loss

> **Claim 3.** The loss in (M) is at most $`C\,\mu\,b\,T^{-r}`$.

Let $F = sT^{0.55}$. For $b$ small, $1 \le F \le n/8$.

**A live record looks good.** Let $y$ be a record with $l \ge 1$ losses and $m \ge n/3$ pulls left after it. If $D_m(A, B + y) \le 0$, then the mean loss rate $z$ of $B + y$ is at most $\frac{C}{m}T^{2b}$. Apply Lemma C′ with $U$ fresh, $V$ with belief $B + y$, $K = \lfloor m/2\rfloor$ and $\beta' = 1 \le \lambda b + l$. If $\mathrm{P}(v < 2/K) > 1/2$, then $z \le 8e/K$ by (S1). Otherwise, with $P \ge cT^{-b}$ from (S2), (S3) with $k = 2$ and (S1),

```math
c\,T^{-b} \le \frac{C\,b\,m}{z\,K^2} + \frac{C}{z}\left(\frac{1}{K} + \frac{C\,T^b}{m}\right) \le \frac{C\,T^b}{z\,m}.
```

Since $T^{2b} \le T^{0.01}$ and $m \ge sT/3$, such a record has $z \le T^{-0.95}/s$ for $b$ small.

**No return.** Let $x$ be a record of $f - 1$ wins and then a loss, with $f \le F$. Let $y$ be a record of $j$ pulls with $l \ge 1$ losses, such that the mean loss rate of $B + y$ is at most $T^{-0.95}/s$. Then $D_{m'}(A + y, B + x) > 0$ for every $m' \ge 1$ with $m' \le n$. To see this, use Lemma X′ with $U$ of belief $B + x$ and loss rate $u$, and $V$ of belief $A + y$ and loss rate $v$. The mean of $v$ is $`z' = \frac{b + l}{s + j} \le \lambda\,\frac{\lambda b + l}{\lambda s + j} \le \Lambda T^{-0.95}/s`$, and that of $u$ is $z_x = \frac{\lambda b + 1}{\lambda s + f} \ge \frac{T^{-0.55}}{2\Lambda s}$. Both first parameters are at least 1, so $\mathrm{E}v^2 \le 2z'^2$ and $\mathrm{E}u^2 \le 2z_x^2$.

- $`m'\,\mathrm{E}(v - u)^+ \le m'\,\mathrm{E}\left[v\,\mathrm{P}(u < v \mid v)\right] \le m'\,\frac{2e}{z_x}\,\mathrm{E}v^2 \le \frac{4e\,m'z'^2}{z_x}`$.
- $\mathrm{E}[\min(f_U, m') \mid u] = \frac{1 - (1 - u)^{m'}}{u} \ge \frac{1}{2}\min(m', 1/u)$. With probability at least $1/8$, $u \ge z_x/2$ (Paley and Zygmund), and with probability at least $1/2$, $v \le z_x/4$, by Markov's inequality, since $z'/z_x \le 2\Lambda^2T^{-0.4}$ is at most $1/8$ for $b$ small. So $\mathrm{E}\left[\min(f_U, m')(u - v)^+\right] \ge c\min(1, m'z_x)$.

If $m'z_x \le 1$, the first is smaller because $(z'/z_x)^2 \le CT^{-0.8}$. If $m'z_x > 1$, it is smaller because $m' \le sT$ gives $`\frac{m'z'^2}{z_x} \le C\,T^{1 - 1.9 + 0.55} = C\,T^{-0.35}`$.

**Typical records.** Call $y$ typical if, for each $j$ with $n/2 \le j < \sigma(y)$, the mean loss rate $z_j$ of $B + y_{1..j}$ is at most $x_1 = T^{-0.95}/s$. *A record from the prior $`B`$ fails this with probability at most $`CT^{-3}`$.* Let $h = \lceil n/2\rceil$ and $\sigma > h$. Then $z_h \le \frac{C}{n}T^{2b}$, by the bound for live records if there is a loss, and because $z_h \le 2\lambda b/n$ if there is none. For a fixed whole $k$, $\mathrm{E}[\zeta^k \mid y_{1..h}] \le \prod_{i < k}\left(z_h + \frac{2i}{n}\right) \le \left(\frac{C_kT^{0.01}}{n}\right)^k$, so by Markov's inequality with a large $k$, $\mathrm{P}(\zeta > x_1/8 \mid y_{1..h}) \le T^{-3}$. If $\zeta \le x_1/8$, the later results have at most $nx_1/16$ losses on average, and more than $nx_1/4$ with probability at most $e^{-cnx_1} = e^{-cT^{0.05}}$ (Chernoff). Otherwise $z_j \le z_h + \frac{nx_1/4}{n/2} \le x_1$ for each $j \ge h$.

**The paths.** Let $f \le F$ and let $y$ be typical. *Then $`G = 0`$ if $`\sigma \le n - f`$, and $`G \le f`$ otherwise.*

- $\bar\pi$ starts on machine 1, which it treats as belief $B$ against $A$, and stays through the first loss (Lemma W, since $D_n(A, B) \le 0$). Then the mean loss rate of $B + x_{1..f}$ is $z_x > T^{-0.95}/s$, so by the bound for live records $D_{n - f}(A, B + x_{1..f}) > 0$ and $\bar\pi$ leaves after exactly $f$ pulls.
- It stays on machine 2 through that machine's first loss (Lemma W). At each later $j < \min(\sigma, n - f)$, $D_{n - j}(A, B + y_{1..j}) \le 0$, so $z_j \le T^{-0.95}/s$, by the bound for live records if $j \le n/2$ and because $y$ is typical if not. As there is no return, $\bar\pi$ pulls machine 2 again. So its path runs from $(f, 0)$ straight to $(f, \min(\sigma, n - f))$.
- $\pi$ pulls machine 2 $\sigma$ times, then machine 1 through the loss at $f$ or to the end. If $\sigma \le n - f$, both paths pass $(f, \sigma)$ and meet. If not, $\bar\pi$ ends with $f$ pulls of machine 1.

**Machine 2 held almost to the end.** $`\mathrm{P}(\sigma > n - F) \le C\,T^{-r}`$ when $y$ comes from the prior $B$. This is Lemma U's argument again. Let $h = \lceil n/2\rceil$, let $H$ be the record $y_{1..h}$ with $\sigma > h$, and let $z$ be the mean of $\zeta$ given $H$. The variance of $\zeta$ is at most $2z/n$, below the $4z/n$ of Lemma U, so with Lemma U's test $T_z$ of machine 1 at the threshold $z/2$ its bound 38 still holds. If $\sigma > n - F$, then $N < F \le n/8$, so $T_z - N \ge n/4$ when the test runs to the end. (E2) gives as in Step 14

```math
c\,n\,z\,P_A(\eta \le z/4)\ \mathrm{P}(\sigma > n - F,\ \zeta \ge z/2 \mid H) \le 38, \qquad \mathrm{P}(\zeta < z/2 \mid H) \le \frac{8}{nz}.
```

By (S2), $\mathrm{P}(\sigma > n - F \mid H) \le \min\left(1, \frac{C}{nz\min(1, sz)^b}\right)$. By Markov's inequality and (S2), $\mathrm{P}(\sigma > h,\ z < x) \le 2P_B(\zeta < 2x) \le C(sx)^{\lambda b}$. Where $z < \delta$, use the bound 1. Where $2^i\delta \le z < 2^{i + 1}\delta$ and $sz \le 1$, $nz(sz)^b = T(sz)^{1 + b} \ge 2^i$. Where $sz > 1$, the bound is $C/T$. So

```math
\mathrm{P}(\sigma > n - F) \le C(s\delta)^{\lambda b} + C\sum_{i \ge 0}(2^{i + 1}s\delta)^{\lambda b}\,2^{-i} + \frac{C}{T} \le C(s\delta)^{\lambda b} + \frac{C}{T} \le C\,T^{-r},
```

because $\lambda b \le 1/8$.

*Proof of Claim 3.* As in Step 14, the loss is at most $`\tau\,\mathrm{E}_{AB}\left[-\log\theta_1\,(\theta_2 - \theta_1)^+\,G\right]`$, and $(\theta_2 - \theta_1)^+ \le \eta$. Recall $\tau = \mu s$, $n = sT$, and that $(x, \theta_1)$ and $(y, \theta_2)$ are independent.

- *$`f \le F`$ and $`y`$ typical.* $`G \le f\,1\{\sigma > n - F\}`$ and $\mathrm{E}[f\eta \mid \eta] = 1$, so by (S4) this part is at most $`\mu s \cdot \frac{Cb}{s} \cdot C\,T^{-r}`$.
- *$`f > F`$.* $G \le n$, so by (S4) this part is at most $`\mu s \cdot sT \cdot \frac{Cb}{(s + F - 1)^2} \le C\,\mu\,b\,T^{-0.1}`$.
- *$`y`$ not typical.* $G \le n$, so this part is at most $`\mu s \cdot sT \cdot CT^{-3}\,\mathrm{E}_A[-\log\theta_1\,\eta] \le C\,\mu\,b\,T^{-2}`$, using $`\mathrm{E}_A[-\log\theta_1\,\eta] \le Cb/s^2`$.

Since $r \le b \le 0.1$, the sum is at most $`C\,\mu\,b\,T^{-r}`$. $\square$

### The gain

> **Claim 4.** The gain in (M) is at least $`c\,\min(1, \kappa)\,\min(1, \mu(1 + \kappa))\,T^{-r}`$.

*Proof.* Let $\zeta_0 = 1/n$ if $b\kappa \le 1$ and $`\zeta_0 = \kappa_0 b\,\delta`$ if $b\kappa > 1$, with a small constant $\kappa_0 \le 1$. Either way $s\zeta_0 \le T^{-1/(1 + b)}$.

*If $`\zeta \le \zeta_0`$, then $`\mathrm{P}(\sigma = n \mid \zeta) \ge c`$.*

- *$`b\kappa \le 1`$.* All $n$ results of machine 2 are wins with probability at least $(1 - 1/n)^n \ge 1/4$, and then $\pi$ never leaves (Lemma W).
- *$`b\kappa > 1`$.* Let $K = \lceil 1/\zeta_0\rceil$, which is below $n$ for $b$ small because $T^{b/(1 + b)} \ge e^{1/(2b)}$. With probability at least $c$, the first $K$ results are wins and, for every $i$, the next $i$ results have at most $1 + 2\zeta_0 i$ losses (Lemma U's supermartingale). During the first $K$ wins $\pi$ stays by Lemma W. After $j \ge K$ pulls let $\zeta$ have mean $z_j$ and first parameter $\beta$, and let $m = n - j$. Then $\frac{\beta + 1}{\lambda s + j} \le C\zeta_0$, so $`\mathrm{E}\,\zeta^{1 + b} \le C\zeta_0^{1 + b}`$, by Hölder's inequality between the first two moments. Use Lemma X′ with $U$ machine 1 and $V$ machine 2. By (S2), $`m\,\mathrm{E}(\zeta - \eta)^+ \le m\,\mathrm{E}\left[\zeta P_A(\eta < \zeta)\right] \le C\,m\,s^b\zeta_0^{1 + b} = \frac{Cm}{sT}(\kappa_0b)^{1 + b} \le C\kappa_0b\,\frac{m}{sT}`$. With $m_1 = \min(m, \lceil s\rceil)$, $`\mathrm{E}\left[\min(f, m)(\eta - \zeta)^+\right] \ge \sum_{k < m_1}P_A(f > k)\left(\frac{b}{s + k} - z_j\right) \ge c\,b\min\left(\frac{m}{s}, 1\right)`$. The first step drops the terms with $k \ge m_1$, since $\min(f, m) \ge \min(f, m_1)$. The second uses $\frac{b}{s + k} \ge \frac{b}{2s} \ge 2z_j$ and $`P_A(f > k) \ge 1 - b(1 + 1/a_*) \ge \frac{1}{2}`$ for $k < \lceil s\rceil$. For $\kappa_0$ small the first is smaller, and machine 2 is strictly better.

*The region.* Let $`c_2 = \min(a_*, 1)/4`$, let $\theta_1$ be such that $\eta \in J = \left[\frac{T^{-1/2}}{s}, \frac{c_2}{s}\right]$, let $\zeta \le \zeta_0e^{-1/b}$, and let $\sigma(y) = n$. Then $\pi$ never pulls machine 1 and $\bar\pi$ stays on it through its first loss, so $G \ge \min(f, n)$. Also $\theta_2 - \theta_1 = \eta - \zeta \ge \eta/2$, and $`\mathrm{E}[\min(f, n)\,\eta \mid \eta] = 1 - (1 - \eta)^n \ge 1 - e^{-\sqrt T} \ge 1/2`$.

*The weight.* $g(\theta)$ is a constant times $\theta^{\mu a}(1 - \theta)^{\mu b}$, so

```math
\frac{g(\theta_2)}{g(\theta_1)} \le (1 - \eta)^{-\mu a}\left(\frac{\zeta}{\eta}\right)^{\mu b} \le e^{2\mu c_2}\left(e^{-1/b}\,s\zeta_0\,T^{1/2}\right)^{\mu b} \le e^{2\mu c_2 - \mu - \mu\kappa\left(\frac{1}{1 + b} - \frac{1}{2}\right)} \le e^{-\mu(1 + \kappa)/4}.
```

*Total.* Since $x$ and $y$ are independent, the gain is at least

```math
c\int_J g\,dA \cdot \left(1 - e^{-\mu(1 + \kappa)/4}\right) \cdot P_A(\zeta \le \zeta_0e^{-1/b}) \ge c\,P_B(J)\,\min(1, \mu(1 + \kappa))\,P_A(\zeta \le \zeta_0e^{-1/b}).
```

- By (S2), $`P_A(\zeta \le \zeta_0e^{-1/b}) \ge c\,e^{-1}(s\zeta_0)^b`$. If $b\kappa \le 1$, $(s\zeta_0)^b = T^{-b} = T^{-r}e^{-\kappa b/(1 + b)} \ge e^{-1}T^{-r}$. If $b\kappa > 1$, $`(s\zeta_0)^b = (\kappa_0b)^bT^{-r} \ge c\,T^{-r}`$.
- On $J$ the density of machine 1's loss rate under $B$ is at least $`c\,\lambda b\,s^{\lambda b}\eta^{\lambda b - 1}`$, as in (S2), because $(1 - \eta)^{\lambda a - 1} \ge e^{-2\Lambda c_2}$ there. So $P_B(J) \ge c\left(c_2^{\lambda b} - T^{-\lambda b/2}\right) \ge c\left(1 - e^{-\lambda\kappa/2 + \lambda b\log(1/c_2)}\right) \ge c\left(1 - e^{-\kappa/4}\right) \ge c\min(1, \kappa)$, because $\log T \ge 4\log(1/c_2)$ for $b$ small. The second step puts the factor $c_2^{\lambda b} \ge c_2^{1/8}$ into $c$. $\square$

### Conclusion

By (M) and Claims 3 and 4, under the assumption $D_n(A, B) \le 0$,

$$D_n(A, B) \ge \left[c\min(1, \kappa)\min(1, \mu(1 + \kappa)) - C\mu b\right]T^{-r}.$$

- If $\mu(1 + \kappa) \le 1$, then $\min(1, \kappa)(1 + \kappa) \ge \min(1, \kappa)$, and the bracket is at least $\mu\left[c\min(1, \kappa) - Cb\right]$.
- If $\mu(1 + \kappa) > 1$, the bracket is at least $c\min(1, \kappa) - C\Lambda b$.

Since $\kappa \ge b\log(3/b)$, $\min(1, \kappa)/b \ge \min(1/b, \log(3/b))$ tends to infinity as $b \to 0$. So both are positive for $b$ small, and $D_n(A, B) > 0$, a contradiction. With Claims 1 and 2 this covers every $\lambda > 1$. $\square$

The last display is not a lower bound for $D_n$ in general, because Claims 3 and 4 use the assumption. `long_horizons/few_failures.py` shows how $D_n$ compares with it.

**Why small $`b_1`$ helps.** With few pseudo-losses, machine 1's loss rate is spread over many orders of magnitude. The gain counts all the orders between $1/n$ and 1, about $\log T$ of them, and the loss only those near machine 1's prior mean and above, where extra data on machine 2 favours it. By the time $n$ passes $3s_1/b_1$, where Step 15 stops, $\log T$ is already large.

## Step 17. Few pseudo-losses and any amount of data

Step 16 needs $`a_1 \ge a_*`$. This step removes that condition as long as machine 1's mean stays away from 0.

> **Theorem.** For every $p_0 > 0$ there is a $`b_* > 0`$ such that, for every $A$ with mean $p \ge p_0$ and $`b_1 \le b_*`$, Berry's conjecture holds at every horizon $n$: $D_n(A, B) \ge 0$ for every machine 2 prior $B$ with $q \le p$ and $s_2 \ge s_1$, with strict inequality for $n \ge 2$ and $B \ne A$.
>
> **Proposition.** For every $p_0 > 0$ there is an $`s_* > 0`$ such that the same holds for every $A$ with $p \ge p_0$ and $`s_1 \le s_*`$.

*The proposition gives the theorem.* Take $`s_*`$ from the proposition and use Step 16 with $`a_* = p_0s_*`$. If $`s_1 \le s_*`$, the proposition applies. If not, $`a_1 = ps_1 \ge a_*`$, and Step 16 applies once $`b_1 \le b_*(a_*)`$. $\square$

In words, the conjecture is settled when you have almost no data on machine 1, and more generally when machine 1 has almost no pseudo-losses. As in Step 16, there is no usable value of $`b_*`$ or $`s_*`$.

The rest of this step proves the proposition. The notation is that of Step 16, with $1$ in place of $1/s$ as the unit of loss rates: $a, b, s$ belong to machine 1, $p = q$, $s_2 = \lambda s$, $\mu = \lambda - 1 > 0$, $e = s/b = 1/(1 - p)$, and

$$\kappa = b\log n, \qquad r = \frac{b}{1 + b}, \qquad \delta = n^{-1/(1 + b)}, \qquad \delta^b = n^{-r}, \qquad F = n^{0.55}.$$

By Step 15 we may assume $n > 3e$. Constants $c, C > 0$ depend only on $p_0$. They are chosen in the order $c_4$, $C_3$, $\Lambda_0$, $\varepsilon_1$ (Claim 1), $\Lambda_1$ (Claim 2), $\Lambda$, $\kappa_0$ (H2), $N_0$, and $`s_*`$ last. First come horizons $n \ge N_0$, with a constant $N_0$ fixed at the end of that part, and then the finitely many horizons below $N_0$. For fixed $A$ we use induction on $n$, for all machine 2 priors together.

### Long horizons: facts

Let $n \ge N_0$ and **suppose $`D_n(A, B) \le 0`$**. Assume $`s \le s_* \le 1`$, with $`s_*`$ small.

- (V1) The density of $\eta$ under $A$ is $`pb\gamma\,\eta^{b - 1}(1 - \eta)^{a - 1}`$ with $\gamma = \frac{\Gamma(1 + s)}{\Gamma(1 + a)\Gamma(1 + b)} \in [\frac{1}{2}, 2]$. So for $x \le \frac{1}{2}$, $P_A(\eta \le x) \ge cx^b$, $P_A(\eta \le x) \le Cx^b$, and $P_A(x \le \eta \le 2x)$ lies between $cbx^b$ and $Cbx^b$ for $x \le \frac{1}{4}$. Once $\lambda \le \Lambda$ and $\Lambda s \le 1/8$, the same holds for $P_B$ with $\lambda b$ in place of $b$ in the exponent. Also $c(1 - p) \le P_A(\eta > \frac{1}{2}) \le C(1 - p)$.
- (V2) $`\mathrm{E}_A\left[(1 - \eta)^K\eta^k\right] \le C\,b\,K^{-b - k}`$ for $k \in [1, 3]$ and $K \ge 1$.
- (V3) Let $L(\theta) = a\log\frac{1}{\theta} + b\log\frac{1}{1 - \theta}$. Then $g = dB/dA$ is $g_0e^{-\mu L}$, and $`\mathrm{E}_AL = 1 + O(ab)`$, from $`\mathrm{E}_A\log\frac{1}{\theta} = \psi(s) - \psi(a)`$ and its mirror image. $g_0 \ge 1$ because $L \ge 0$, and $g_0 \le e^{2\mu}$ by Jensen's inequality. Also $`\mathrm{E}_A\left[a\log\frac{1}{\theta};\ \eta > \frac{1}{2}\right] \le C(1 - p)`$.

**Live records.** Let $y$ be a record with at least one loss after which $m \ge n/3$ pulls are left, for any $\lambda > 1$. If $D_m(A, B + y) \le 0$, the mean loss rate of $B + y$ is at most $`C\,n^{-1 + 2b}`$. This is the proof in Step 16 with (V1) and (V2) in place of (S2) and (S3).

### Long horizons: machine 2 with much more data

> **Claim 1.** There are $\Lambda_0$ and $\varepsilon_1 > 0$ such that $\lambda \ge \Lambda_0$ and $\kappa \le \varepsilon_1$ are impossible.

*Proof.* Use (E1) with the stopping time $\min(f, n)$, as in Step 16. The best strategy $\pi$ that pulls machine 2 first pulls machine 1 at least $\min(f, n - \sigma)$ times.

- *Where $`f > n`$,* the term is at least $`P_A(f > n)P_B(f_2 \le n) - n\,\mathrm{E}_A[\eta(1 - \eta)^n] \ge P_A(f > n)P_B(f_2 \le n) - Cb`$.
- *Where $`f \le n`$,* the term is at least $`-\mathrm{E}[f\eta;\ f \le n,\ \sigma > n - f]`$. The part with $`f > F`$ is at least $`-\sum_{F < k \le n}k\,\mathrm{E}_A[\eta^2(1 - \eta)^{k - 1}] \ge -C\kappa`$ by (V2). The part with $`f \le F`$ is at least $`-P_A(f \le n)P_B(\sigma > n - F)`$, since $`\mathrm{E}[f\eta;\ f \le F \mid \eta] \le \mathrm{P}(f \le F \mid \eta)`$.

$P_A(f > n) = p\prod_{1 \le k < n}\left(1 - \frac{b}{s + k}\right) \ge p(1 - C\kappa)$. Write $x' = P_B(\sigma > n - F)$. Since $\sigma \ge \min(f_2, n)$, $P_B(f_2 > n) \le x'$, and

$$0 \ge D_n \ge p(1 - x') - (1 - p)x' - C\kappa = p - x' - C_3\kappa.$$

If machine 2's first result is a loss, then $\sigma = 1$: $B^-$ has a lower mean and more data than $A$, so $D_{n - 1}(A, B^-) > 0$ by induction. A first win has probability $p$, so $p - x'$ is the probability of a first win and $\sigma \le n - F$. *It is at least $`c_4\min(1, \Lambda_0\kappa)`$.* For this, look at a first loss at $f_2 = k \ge 2$. $\sigma \le k$ if the record $y_{1..k}$ is not live. Live records have a mean loss rate of at most $Cn^{-1 + 2b} \le n^{-0.9}$, and that of $B + y_{1..k}$ is $\frac{\lambda b + 1}{\lambda s + k}$.

- *$`\lambda s \le n^{0.6}`$.* For $k \le n^{0.55}$ the rate is at least $\frac{1}{2}n^{-0.6}$, so the record is not live. The probability of $2 \le f_2 \le n^{0.55}$ is $p\left[1 - \prod_k\left(1 - \frac{\lambda b}{\lambda s + k}\right)\right]$ over $1 \le k < \lfloor n^{0.55}\rfloor$. It rises with $\lambda$, and at $\lambda = \Lambda_0$, with $\Lambda_0s \le 1$, it is at least $p\left(1 - e^{-\Lambda_0\kappa/2}\right)$.
- *$`\lambda s > n^{0.6}`$ and $`e \le n^{0.5}`$.* For $k \le n^{0.55}$ the rate is at least $\frac{b}{2s} = \frac{1}{2e} \ge \frac{1}{2}n^{-0.5}$, so the record is not live, and $2 \le f_2 \le n^{0.55}$ has probability at least $p\left[1 - \left(1 - \frac{1}{2e}\right)^{n^{0.55} - 2}\right] \ge c$.
- *$`\lambda s > n^{0.6}`$ and $`e > n^{0.5}`$.* For $k \le \min(e, n^{0.55})$ the share of losses in $y_{1..k}$ is at least $1/e$, so $B + y_{1..k}$ has a mean of at most $p$ and more data than $A$, and by induction the record is not live. As before, the probability is at least $c\min(1, n^{0.5}/e)$. Since $\kappa = \frac{s}{e}\log n \le \frac{\log n}{e}$, this is at least $c\min\left(1, \frac{n^{0.5}}{\log n}\kappa\right)$.

Take $\Lambda_0 = 2C_3/c_4$ and $\varepsilon_1 = 1/\Lambda_0$. Then $p - x' - C_3\kappa \ge c_4\Lambda_0\kappa - C_3\kappa = C_3\kappa > 0$, a contradiction. $\square$

> **Claim 2.** There is a $`\Lambda_1 \ge \max(4, 4/\varepsilon_1)`$ such that $\lambda \ge \Lambda_1$ and $\kappa \ge \varepsilon_1$ are impossible.

*Proof.* This is the proof of Claim 2 in Step 16, with $n$ in place of $T$, $K = \lceil n^{1 - \gamma}\rceil$, and (V1), (V2) in place of (S2), (S3). It used the mean loss rate $z = b/s$ only through $(C/z)^{\Lambda_1b} \le (C/b)^{\Lambda_1b} \le 2$, which holds here because $s \le 1$. Lemma C′ needs $K \le n/2$: $`n^{-\gamma} = e^{-\Lambda_1\kappa/4} \le e^{-1}`$, so $K \le n/e + 1 \le n/2$ for $n \ge 8$. $\square$

Let $\Lambda = \max(\Lambda_0, \Lambda_1)$. **From here on $`\lambda \le \Lambda`$**, constants may depend on $\Lambda$, and $`s_*`$ is small enough that $\Lambda s \le 1/8$. So also $b \le 1/200$ after making $`s_*`$ smaller. By (V3),

$$|g(\theta_1) - g(\theta_2)| \le C\min\big(1,\ \mu(1 + L(\theta_1))(1 + L(\theta_2))\big). \tag{G}$$

### Long horizons: how long machine 2 is held

Let $h_0 = \lceil n/2\rceil$, $x_2 = n^{-0.95}$, and write $\epsilon_n$ for terms of the form $e^{-cn^{0.05}}$, which are smaller than any fixed power of $n$. The live-record bound and $n^{2b} \le n^{0.01}$ give a mean loss rate below $\frac{1}{2}x_2$ for live records with a loss, at least $h_0$ results and at least $n/3$ pulls left. A record of $h_0$ wins has a mean loss rate of at most $2\lambda b/n$, which is below $\frac{1}{2}x_2$ too.

**(H1) A machine with loss rate above $`x_2`$ is not held.** $\mathrm{P}(\sigma > h_0 \mid \zeta) \le \epsilon_n$ for $\zeta \ge cx_2$, and $\mathrm{P}(\sigma > h_0 \mid \zeta) \le \min(1 - \zeta, \epsilon_n)$ for $\zeta \ge \frac{1}{2}$. If $\sigma > h_0$, then $y_{1..h_0}$ is live, so it has at most $Cn^{0.02}$ losses, and its first result is a win, because one loss alone gives a mean loss rate of at least $\frac{1}{2}$. The number of losses is binomial, and $\mathrm{P}(\mathrm{Bin}(h_0, \zeta) \le Cn^{0.02}) \le n^{Cn^{0.02}}(1 - \zeta)^{h_0/2} \le \epsilon_n$.

**(H2) A near-perfect machine is held.** Let $\zeta_0 = \max(1/n,\ \kappa_0b\delta)$ with a small constant $\kappa_0$. For $\zeta \le \zeta_0$, $\mathrm{P}(\sigma = n \mid \zeta) \ge c$ and $\mathrm{P}(\sigma < n \mid \zeta) \le C\zeta/\zeta_0$. If $\zeta_0 = 1/n$, use the event that all results are wins and Lemma W. If not, let $K = \lceil 1/\zeta_0\rceil \le n$. Suppose the first $K$ results are wins and, for every $i$, the next $i$ have at most $1 + 2\zeta_0i$ losses. Then $\sigma = n$: after $j \ge K$ pulls, as in Step 16, $`m\,\mathrm{E}(\zeta - \eta)^+ \le Cm\zeta_0^{1 + b} \le C\kappa_0b`$, while $\mathrm{E}(\eta - \zeta)^+ \ge (1 - p) - z_j \ge \frac{b}{2s} \ge \frac{b}{2}$, and Lemma X applies. The first $K$ results contain a loss with probability at most $K\zeta \le 2\zeta/\zeta_0$. For $t = \zeta/\zeta_0 \le e^{-1}$ and $\vartheta = \log(1/t)$, the count $F_i$ of losses in the next $i$ results makes $e^{\vartheta(F_i - 2\zeta_0i)}$ a supermartingale, since $t(e^\vartheta - 1) \le 1 \le 2\vartheta$. So $F_i > 1 + 2\zeta_0i$ happens for some $i$ with probability at most $e^{-\vartheta} = t$. The lower bound $c$ is as in Step 16.

Note $cn^{-r} \le \zeta_0^b \le n^{-r}$ and $\log(\delta/\zeta_0) \le \ell$, where $\ell = \min\left(\kappa, \log\frac{1}{\kappa_0b}\right)$.

**(H3) Machine 2 is seldom left near the end.** Let $Y_1$ be the event $n - F < \sigma < n$. If $\zeta$ is drawn from $A$, then

```math
P_A(Y_1) \le C\,b(1 + \ell)\,n^{-r}, \qquad \mathrm{E}_A\left[(1 + L(\theta_2))\,1_{Y_1}\right] \le C(1 + \kappa)\,b(1 + \ell)\,n^{-r}.
```

- *$`\zeta \le \zeta_0`$.* By (H2) and (V1) the contribution to the second bound is at most $`C\int_0^{\zeta_0}bv^{b - 1}\left(1 + b\log\frac{1}{v}\right)\frac{v}{\zeta_0}dv \le C(1 + \kappa)\,b\,\zeta_0^b`$, and without the logarithm it is at most $Cb\zeta_0^b$.
- *$`\zeta_0 \le \zeta \le \delta`$.* The mass is at most $`Cb\,\delta^b\log(\delta/\zeta_0) \le Cb\,\ell\,n^{-r}`$, and $L \le C(1 + \kappa)$ for $1/n \le \zeta \le \frac{1}{2}$.
- *$`\delta \le \zeta \le x_2`$.* Below we show, for $x = 2^i\delta \le x_2$, that $`P_B(\sigma > n - F,\ x \le \zeta \le 2x) \le C\,b\,x^{\lambda b}2^{-i/2}`$. On $[x, 2x]$ the density of $A$ is at most $Cx^{-\mu b}$ times that of $B$, so the same event has $P_A$ at most $`C\,b\,x^b2^{-i/2}`$, and the sum over $i$ is at most $`C\,b\,\delta^b`$.
- *$`\zeta \ge x_2`$.* By (H1), the contribution is at most $`C\epsilon_n\,b\int_{x_2}^{1/2}v^{b - 1}(1 + \kappa)\,dv + Cb\int_0^{1/2}\theta^{a - 1}\min(\theta, \epsilon_n)\left(1 + a\log\frac{1}{\theta}\right)d\theta \le C\,b\,n^{-1}`$.

*Proof of the bound for $`[x, 2x]`$.* Here $y$ comes from the prior $B$. Let $H = y_{1..h_0}$ with $\sigma > h_0$, let $l$ be its number of losses and $z$ the mean of $\zeta$ given $H$, and let $\omega = nx^{1 + b} \ge 2^i$. Use Lemma U's test $T_z$ of machine 1 from $H$. As in Step 16, (E2) bounds $\mathrm{E}[(T_z - N)^+(\zeta - \eta)^+ \mid H]$ by 38, $N < F \le n/8$ if $\sigma > n - F$, and $T_z$ runs to the end with probability at least $1 - 1/e$ if $\eta \le z/4$. With $\eta \le \min(x, z)/4$ and $\zeta \ge x$, $\zeta - \eta \ge \frac{3}{4}x$. So

```math
\mathrm{P}(\sigma > n - F,\ \zeta \ge x \mid H) \le \frac{C}{n\,x\,\min(x, z)^b}.
```

- *$`l = 0`$.* Given $H$, $\zeta \sim \mathrm{Beta}(\lambda b, \lambda a + h_0)$, so $`\mathrm{P}(x \le \zeta \le 2x \mid H) \le C\,b\,(nx)^{\lambda b}e^{-cnx} \le \frac{Cb}{nx}`$. The probability of $l = 0$ is at most $Cn^{-\lambda b} \le Cx^{\lambda b}$. The product is at most $`C\,b\,x^{\lambda b}2^{-i}`$.
- *$`l \ge 1`$ and $`2^kx \le z < 2^{k + 1}x`$, for a whole number $`k`$ of either sign.* The first parameter of $\zeta$ given $H$ is at least 1, so $\frac{z}{4} \le \zeta \le 8z$ has probability at least $\frac{5}{32}$ (Paley and Zygmund, and Markov). $H$ is live, so $z \le x_2$ and $2^{k + 4}x \le 16x_2$, and (V1) applies. Hence such $H$ have total probability at most $`\frac{32}{5}P_B(2^{k - 2}x \le \zeta \le 2^{k + 4}x) \le C\,b\,(2^kx)^{\lambda b}`$. For $k \ge 0$, the probability of $x \le \zeta \le 2x$ and $\sigma > n - F$ given $H$ is at most $C\min(\omega^{-1}, 2^{-k})$, by the bound above and (S1) with $\beta' = 1$. For $k < 0$ it is at most $C\min(2^{|k|b}\omega^{-1}, 2^{-4|k|})$, by the bound above and the fourth moment (B3). Either way it is at most $C\omega^{-1/2}2^{-|k|/2}$, and the sum over $k$ is at most $`C\,b\,x^{\lambda b}\omega^{-1/2}`$. $\square$

**(H4) Typical records.** Call $y$ typical if $z_j \le x_2$ for each $j$ with $n/2 \le j < \sigma(y)$, where $z_j$ is the mean loss rate of $B + y_{1..j}$. If $\zeta$ is drawn from $A$, then $`\mathrm{E}_A\left[(1 + L(\theta_2))\,1\{y \text{ not typical}\}\right] \le C\,b\,n^{-3}`$. If $\sigma > h_0$, then $z_{h_0} \le \frac{1}{2}x_2$, so a record that is not typical has more than $M = nx_2/4$ losses among at most $n/2$ later results. That has probability at most $(2e\zeta/x_2)^M \le \frac{2e\zeta}{x_2}\epsilon_n$ for $\zeta \le x_2/(2e^2)$. For larger $\zeta$ use (H1). Integrate as in (H3).

### Long horizons: comparing the two priors

Let $\Delta(x) = P_A(\eta < x) - P_B(\eta < x)$.

**(D1)** There is a constant $x_0 \le \frac{1}{4}$ with $`\Delta(x) \ge c\,x^b\min\left(1, \mu b\log\frac{1}{x}\right)`$ for $x \le x_0$, and $|\Delta(x)| \le C\mu b\left(1 + \log\frac{1}{1 - x}\right)$ for $x_0 \le x < 1$. For the prior with mean $p$ and concentration $t \le 1$, substitute $v = xw$ in the integral of the density:

```math
\mathrm{P}_t(\eta < x) = p\,\gamma(t)\,x^{(1 - p)t}(1 + \rho(t, x)), \qquad \rho = (1 - p)t\int_0^1w^{(1 - p)t - 1}\left[(1 - xw)^{pt - 1} - 1\right]dw.
```

$\frac{d}{dt}\log\gamma(t)$ and $\frac{\partial\rho}{\partial t}$ are at most $C(1 - p)$ in absolute value for $x \le \frac{1}{2}$, because $\log\gamma(t) = \log\Gamma(1 + t) - \log\Gamma(1 + pt) - \log\Gamma(1 + (1 - p)t)$. So changing $t$ from $s$ to $\lambda s$ changes $\gamma(1 + \rho)$ by at most $C(1 - p)\mu s = C\mu b$, and $\Delta(x) \ge px^b\left[c(1 - x^{\mu b}) - C\mu b\right]$. For $x$ below a constant and $b$ small the first term wins. The second bound follows from the same formula for $x \le \frac{1}{2}$, and for $x \ge \frac{1}{2}$ from its mirror image $`\mathrm{P}_t(\theta < c) = (1 - p)\gamma(t)c^{pt}(1 + \tilde\rho)`$, whose logarithm changes by at most $Cp\mu s\left(1 + \log\frac{1}{c}\right)$.

**(D2)** Let $h(\theta) = \mathrm{P}(\sigma = n \mid \theta_2 = \theta)$. Then $`\mathrm{E}_Ah \ge c\,n^{-r}`$ and $`\mathrm{E}_Ah - \mathrm{E}_Bh \ge c\,n^{-r}\min(1, \mu\kappa)`$. The first is (H2) with $P_A(\zeta \le \zeta_0) \ge c\zeta_0^b$. For the second, $h$ is a nondecreasing polynomial (Step 13), so $`\mathrm{E}_Ah - \mathrm{E}_Bh = \int_0^1h'(\vartheta)\,\Delta(1 - \vartheta)\,d\vartheta`$. On $1 - x_2 \le \vartheta \le 1 - \zeta_0$, $h$ grows by at least $c - \epsilon_n$, by (H1) and (H2), and there $`\Delta(1 - \vartheta) \ge c\,\zeta_0^b\min(1, \mu\kappa)`$. On the rest of $\vartheta \ge 1 - x_0$ the integrand is nonnegative. On $\vartheta \le 1 - x_0$, (H1) gives $h(\vartheta) \le \min(\vartheta, \epsilon_n)$ up to $\vartheta = \frac12$ and $h(\vartheta) \le \epsilon_n$ beyond, so integrating by parts the integral is at least $`-C\mu b\,\epsilon_n`$. The first range outweighs this, because $\min(1, \mu\kappa) \ge \mu\min(1, \kappa)/\Lambda \ge \mu b/\Lambda$ and $\epsilon_n$ is far below $n^{-r}$.

**(D3)** Let $f$ be the index of machine 1's first loss, $F' = \lfloor F\rfloor$ and $u(\eta) = \mathrm{E}[f\eta;\ f \le F \mid \eta] = 1 - (1 - \eta)^{F'}(1 + F'\eta)$, which rises with $\eta$. In the same way $`\mathrm{E}_Bu - \mathrm{E}_Au = \int_0^1u'(x)\,\Delta(x)\,dx \ge c\,F^{-b}\min(1, \mu\kappa)`$, from $x$ of order $1/F$. Where $x \ge x_0$, $\Delta$ may be negative, but $u'(x) = F'(F' + 1)x(1 - x)^{F' - 1}$, so by (D1) that range adds at least $`-C\mu b\,\epsilon_n`$. With $\bar U = (1 - p) + \min(1, \kappa)$, $`c\,\bar U \le \mathrm{E}_Au`$ and $`\mathrm{E}_A\left[(1 + L(\theta_1))\,u\right] \le C\,\bar U`$, by (V1), (V3) and $u \le \min(1, F'^2\eta^2)$.

### Long horizons: the mirror bound

Use (M) of Step 14 with $\pi$, $\bar\pi$ and $G$. The path argument of Step 16 applies with $n$ in place of $T$ and the unit 1. In "No return", the mean loss rate of the record $x$ is now $z_x \ge \frac{1}{\Lambda s + F} \ge \frac{1}{2}n^{-0.55}$ and that of a typical record $y$ is at most $\Lambda x_2$. Their ratio is small for $n \ge N_0$. The bounds on $`z_x`$'s distribution need only a first parameter of at least 1, so $a$ may be as small as we like. Hence for $f \le F$ and $y$ typical, $\bar\pi$ leaves machine 1 after exactly $f$ pulls and does not return before $\min(\sigma, n - f)$. So $G = 0$ if $\sigma \le n - f$, $G \le f$ if $\sigma > n - f$, and $G = f$ if $\sigma = n$. On $f \le F$ compare $`(\theta_2 - \theta_1)G\,1\{\theta_1 < \theta_2\}`$ with $`f\eta\,1\{\sigma = n\}`$. The difference is at most

```math
f\zeta\,1\{\sigma = n\} + f\eta\,1_{Y_1} + n\eta\,1\{y \text{ not typical}\}. \tag{R}
```

For typical $y$ and $\sigma = n$ it is $f\zeta$ if $\theta_1 < \theta_2$, and at most $f\eta \le f\zeta$ if not. On $f > F$ keep only the loss part of (M). Since $x$ and $y$ are independent, the product term is exact, and

```math
D_n \ge M_0 - R_1 - R_2 - R_3 - R_4, \qquad M_0 = \mathrm{E}_Bu\,\mathrm{E}_Ah - \mathrm{E}_Au\,\mathrm{E}_Bh = \mathrm{E}_Ah\,(\mathrm{E}_Bu - \mathrm{E}_Au) + \mathrm{E}_Au\,(\mathrm{E}_Ah - \mathrm{E}_Bh).
```

- *Main term.* By (D2) and (D3), $`M_0 \ge c\,n^{-r}\min(1, \mu\kappa)\left(F^{-b} + \bar U\right)`$, where $F^{-b} \ge e^{-1}$ if $\kappa \le 1$ and $\bar U \ge 1$ if $\kappa \ge 1$.
- *$`R_1`$, from $`f\zeta\,1\{\sigma = n\}`$.* By (G) it is at most $`C\mu\,\mathrm{E}_A[(1 + L)f;\ f \le F]\,\mathrm{E}_A[(1 + L)\zeta\,1\{\sigma = n\}] \le C\mu \cdot F\log n \cdot b\,x_2\log n \le C\mu b\,n^{-0.1}`$. The second factor uses (V1) for $\zeta \le x_2$ and (H1) beyond.
- *$`R_2`$, from $`f\eta\,1_{Y_1}`$.* By (G), (D3) and (H3) it is at most $`C\,\bar U\,b(1 + \ell)\,n^{-r}\min(1, \mu(1 + \kappa))`$.
- *$`R_3`$, from records that are not typical.* By (G) and (H4) it is at most $`C\mu\,n \cdot b\,n^{-3}`$.
- *$`R_4`$, from $`f > F`$.* $L$ is smallest at $\theta = p$. So where $\theta_1 < \theta_2$ and $g(\theta_1) < g(\theta_2)$, $\theta_1 < p$ and $`g(\theta_2) - g(\theta_1) \le C\mu(L(\theta_1) - L(p)) \le C\mu\,a\log\frac{1}{\theta_1}`$. Hence $`R_4 \le C\mu\,n\,\mathrm{E}_A\left[a\log\frac{1}{\theta_1}\,\eta(1 - \eta)^{F'}\right]`$. Where $\eta \le \frac{1}{2}$, $\log\frac{1}{\theta_1} \le 2\eta$ and (V2) gives $`C\mu\,n\,ab\,F^{-2}`$. Where $\eta > \frac{1}{2}$, the density of $\theta_1$ is at most $`Cb\,\theta^{a - 1}`$ and $(1 - \eta)^{F'} = \theta_1^{F'}$, which gives $`C\mu\,n\,ab\,2^{-F'}`$. So $`R_4 \le C\mu b\,n^{-0.1}`$.

*Conclusion for $`n \ge N_0`$.* Note $n^{-0.1} \le n^{-r}$, and $\min(1, \mu\kappa) \ge \mu\min(1, \kappa)/\Lambda$.

- If $\kappa \le 1$, then $\bar U \le 2$, $\ell \le 1$ and $\kappa = b\log n$, so $`D_n \ge \mu b\,n^{-r}\left[c\log n - C\right]`$, which is positive for $n \ge N_0$ with $N_0$ large.
- If $\kappa > 1$, then $`D_n \ge \bar U\,n^{-r}\min(1, \mu\kappa)\left[c - Cb(1 + \ell) - Cb\right]`$, and $b(1 + \ell) \le b\left(1 + \log\frac{1}{\kappa_0b}\right)$ is small for $`s_*`$ small.

Both contradict $D_n \le 0$. This fixes $N_0$, which depends only on $p_0$.

### Horizons below $N_0$

Let $2 \le n < N_0$. Since $n > 3e$, $1 - p > 3/N_0$, so $p$ lies in the compact set $\mathcal{P} = [p_0, 1 - 3/N_0]$. There are finitely many such $n$, so it is enough to find for each one an $`s_*`$. Write $X_t = \mathrm{Beta}(pt, (1 - p)t)$, so $A = X_{s_1}$ and $B = X_{s_2}$. $X_0$ is a machine that always wins (probability $p$) or always loses, and $X_\infty$ wins with known probability $p$. After a record of $w$ wins and $l$ losses the predicted chance of a win is $\frac{pt + w}{t + w + l}$, which is continuous in $t \in [0, \infty]$ for each record and smooth near $t = 0$ if $w + l \ge 1$. Values are maxima of finitely many polynomials in these chances.

**Machine 2 has at least $`S_0`$ data**, for a fixed $S_0 > 0$. *$`D_n(X_0, X_{s_2}) > 0`$ for $`s_2 \in [S_0, \infty]`$.* Pulling machine 1 first shows what it is, so $Q_1 = pn + (1 - p)(n - 1)p$. For a strategy that pulls machine 2 first, let $M_1$ and $M_2 = n - M_1 \ge 1$ be its pull counts. If machine 1 always wins, the strategy earns $n - 1 + p - \mathrm{E}[(1 - \theta_2)(M_2 - 1)]$ on average, and if it always loses, $np - \mathrm{E}[\theta_2M_1]$. Weighting by $p$ and $1 - p$, the terms without $M_1$ and $M_2$ add up to $Q_1$. So

```math
D_n(X_0, X_{s_2}) = p\,\mathrm{E}\left[(1 - \theta_2)(M_2 - 1)\right] + (1 - p)\,\mathrm{E}\left[\theta_2M_1\right]
```

for the best such strategy. Its second pull is chosen before it knows anything about machine 1, so with positive probability $M_1 \ge 1$ in the second case or $M_2 \ge 2$ in the first. Since $0 < \theta_2 < 1$, the sum is positive. $D_n(X_{s_1}, X_{s_2})$ is continuous in $(p, s_1, s_2)$ on $\mathcal{P} \times [0, 1] \times [S_0, \infty]$, which is compact, so it is positive there for all small $s_1$.

**Machine 2 has less than $`S_0`$ data.** *For $`S_0`$ small and $`0 \le s_1 < s_2 \le S_0`$,*

$$D_n(X_{s_1}, X_{s_2}) \ge (s_2 - s_1)\left[p(1 - p)\big(pH_{n - 1} + 1 - p\big) - C_nS_0\right], \qquad H_{n - 1} = \sum_{k = 1}^{n - 1}\frac{1}{k}.$$

At concentration 0 a machine that has won is perfect and one that has lost is worthless, so by continuity, for $S_0$ small, you stay on a machine that has only won, and you leave a machine whose first pull lost for a fresh one. If both machines have lost their first pull, the state is the same whichever came first. With $V_m$ for the best value with $m$ pulls left,

$$D_n = p\left[V_{n - 1}(A^+, B) - V_{n - 1}(A, B^+)\right] - p(1 - p)\left[V_{n - 2}(A^+, B^-) - V_{n - 2}(A^-, B^+)\right].$$

A machine $X_t$ with one win has its first loss after exactly $k$ wins in all with probability $t\rho_k(t)$, where $\rho_k$ is smooth and $\rho_k(0) = \frac{1 - p}{k}$. So $`V_{n - 1}(X_t^+, X_u) = (n - 1) - t\,R(t, u)`$ and $`V_{n - 2}(X_t^+, X_u^-) = (n - 2) - t\,R'(t, u)`$ with

$$R(t, u) = \sum_{k = 1}^{n - 1}\rho_k(t)\left[n - k - V_{n - 1 - k}(X_t^{k, 1}, X_u)\right], \qquad R'(t, u) = \sum_{k = 1}^{n - 2}\rho_k(t)\left[n - 1 - k - V_{n - 2 - k}(X_t^{k, 1}, X_u^-)\right],$$

where $X_t^{k, 1}$ is $X_t$ after $k$ wins and one loss. $R$ and $R'$ are bounded and Lipschitz, uniformly in $p \in \mathcal{P}$. For such a function, $s_2R(s_2, s_1) - s_1R(s_1, s_2) = (s_2 - s_1)R(s_2, s_1) + s_1[R(s_2, s_1) - R(s_1, s_2)]$ differs from $(s_2 - s_1)R(0, 0)$ by at most $C(s_2 - s_1)S_0$. So

```math
D_n \ge (s_2 - s_1)\left[p\,R(0, 0) - p(1 - p)\,R'(0, 0) - C_nS_0\right].
```

At concentration 0, $X_0^{k, 1} = \mathrm{Beta}(k, 1)$ has mean $\frac{k}{k + 1}$.

- *$`R'(0, 0) = (1 - p)(n - 2)`$.* The other machine is worthless, so $V_{n - 2 - k} = \frac{(n - 2 - k)k}{k + 1}$, the bracket is $\frac{n - 1}{k + 1}$, and $\sum_{k = 1}^{n - 2}\frac{n - 1}{k(k + 1)} = n - 2$.
- *$`R(0, 0) \ge (1 - p)\left[pH_{n - 1} + (1 - p)(n - 1)\right]`$.* The other machine is fresh. Knowing what it is cannot hurt, so with $m = n - 1 - k$, $V_m \le pm + (1 - p)\frac{mk}{k + 1}$, the bracket is at least $p + (1 - p)\frac{n}{k + 1}$, and $\sum_{k = 1}^{n - 1}\frac{n}{k(k + 1)} = n - 1$.

The difference $`p\,R(0, 0) - p(1 - p)R'(0, 0)`$ is at least $p(1 - p)\left[pH_{n - 1} + 1 - p\right]$, which has a positive minimum on $\mathcal{P}$. Choose $S_0$ with $C_nS_0$ below half of it. Then $D_n > 0$ for $s_1 < s_2 \le S_0$, and the first part, with this $S_0$, gives $`s_*`$. $\square$

**One horizon for a whole range of priors.** The theorem and Step 14 combine. Fix $p_0 > 0$ and $S$. Priors with $p \ge p_0$, $s_1 \le S$ and $`b_1 \le b_*(p_0)`$ satisfy the conjecture at every horizon. The others have $`b_1 \ge b_*`$, so $`s_1 \ge b_*`$ and $`1 - p \ge b_*/S`$, and they form a compact set. By Step 14 there is one $N(p_0, S)$ such that the conjecture holds for every $n \ge N(p_0, S)$, every $A$ with $p \ge p_0$ and $s_1 \le S$, and every $B$.

**The first-order formula.** The last part shows more. As $s_1, s_2 \to 0$ at a fixed $n$, $`D_n = (s_2 - s_1)\left[p\,R(0, 0) - p(1 - p)R'(0, 0) + o(1)\right]`$. So the first pull of a nearly unknown machine is worth more in proportion to how much less you know about it, and the factor grows at least like $p^2(1 - p)\log n$.

## Step 18. Machine 1 with a small mean

When $p$ is small and $s_1$ stays in a fixed range, the steps so far reach only $n \le 11$ (Step 9), $n \le s_2 - s_1 + 6$ (Step 10) and an unknown $N(A)$ upward (Step 14). This step covers the horizons in between up to any fixed multiple of $1/p$.

> **Theorem.** Let $0 < s_- \le s_+$ and $X \ge 1$. There is a $`p_* > 0`$ such that, for every $A$ with $s_- \le s_1 \le s_+$ and mean $`p \le p_*`$, Berry's conjecture holds at every horizon $n \le X/p$: $D_n(A, B) \ge 0$ for every machine 2 prior $B$ with $q \le p$ and $s_2 \ge s_1$, with strict inequality for $n \ge 2$ and $B \ne A$.

In $X/p$ pulls of a machine with win rate $p$ you expect $X$ wins. So the theorem covers runs as long as you like, measured in expected wins, once wins are rare enough. The proof gives no usable value of $`p_*`$.

```mermaid
flowchart TD
    S["Small mean p,<br/>n ≤ X/p"] --> B1["λ large"]
    S --> B2["λ bounded"]
    B1 -->|"first pull:<br/>a win on machine 1<br/>is worth more"| D["D_n > 0"]
    B2 --> M["Mirror bound:<br/>a loss needs<br/>θ1 < p"]
    M --> F["Then machine 1<br/>almost surely loses first"]
    F -->|"no early return"| G["G = 1 if σ = n,<br/>else 0"]
    G --> D
```

**Notation.** Write $a, b, s$ for $a_1, b_1, s_1$, so $a = ps$ and $p \le 1/2$ gives $b \in [s_-/2, s_+]$. As in Step 15 it is enough to treat $p = q$ and $s_2 = \lambda s$ with $\lambda > 1$. Let $\mu = \lambda - 1$. Constants $c, C > 0$ depend only on $s_-$, $s_+$ and $X$, and after the first part also on a constant $\Lambda$ chosen there. "For $a$ small" means $`a \le a_*`$ with $`a_*`$ depending on the same quantities. Note $pn \le X$ and $an \le s_+X$. We use induction on $n$ for fixed $A$ and all $B$ together, so the theorem holds at smaller horizons. **We assume $`D_n(A, B) \le 0`$ with $`n \ge 2`$ and derive a contradiction.** A machine written as a prior $F$ has mean $m_F$, and $F^+$, $F^-$ are its beliefs after a win and a loss.

### Two tools

> **Lemma K.** With $h \ge 1$ pulls left, for any two machines $S$ and $F$ with independent Beta win rates,
> ```math
> D_h(S, F) \ge m_S - m_F - m_F\,(h - 1)\,\mathrm{E}(\theta_{F^+} - \theta_S)^+.
> ```

*Proof.* Let $V_h(S, F)$ be the best expected total. Pulling $F$ first gives $m_F + m_FV_{h-1}(S, F^+) + (1 - m_F)V_{h-1}(S, F^-)$. Three facts:

- $`V_{h-1}(S, F^+) \le (h - 1)m_S + (h - 1)\,\mathrm{E}(\theta_{F^+} - \theta_S)^+ \le V_{h-1}(S, F) + (h - 1)\,\mathrm{E}(\theta_{F^+} - \theta_S)^+`$, because moving a pull from $S$ to the other machine gains at most $(\theta_{F^+} - \theta_S)^+$, and $S$ alone earns $(h - 1)m_S$.
- $V_{h-1}(S, F^-) \le V_{h-1}(S, F)$. If $F = \mathrm{Beta}(\alpha, \beta)$ and $\kappa \sim \mathrm{Beta}(\alpha + \beta, 1)$ is independent, then $`\kappa\,\theta_F \sim \mathrm{Beta}(\alpha, \beta + 1)`$. So you can simulate $F^-$ on $F$: draw $\kappa$, and count each win only with probability $\kappa$. The real reward is at least the simulated one.
- Pulling $S$ first gives $`m_S + \mathrm{E}\,V_{h-1}(S', F) \ge m_S + V_{h-1}(S, F)`$, because you may ignore the first result.

Subtract. $\square$

> **Lemma O.** Let $h \ge 1$, $0 \le t \le 1$ and $`c_h(F, t) = t - m_F - m_F(h - 1)\,\mathrm{E}(\theta_{F^+} - t)^+`$. If $c_h(F, t) \ge 0$, then $\mathrm{E}[N(t - \theta_F)] \ge c_h(F, t)$ for every stopping time $N$ of $`F`$'s results with $1 \le N \le h$.

*Proof.* Induction on $h$. For $h = 1$, $N = 1$ and both sides equal $t - m_F$. For $h \ge 2$ split off the first pull: $`\mathrm{E}[N(t - \theta_F)] = (t - m_F) + m_F\,\mathrm{E}_{F^+}[N'(t - \theta)] + (1 - m_F)\,\mathrm{E}_{F^-}[N'(t - \theta)]`$ with $N' = N - 1 \le h - 1$. The second term is at least $`-m_F(h - 1)\,\mathrm{E}(\theta_{F^+} - t)^+`$. In the third, the first result decides whether $N' = 0$, and then the term is 0, or $N' \ge 1$. In that case it is at least $`(1 - m_F)\,c_{h-1}(F^-, t)`$ by induction, since $c_{h-1}(F^-, t) \ge c_h(F, t) \ge 0$: $F^-$ has a smaller mean, and $F^{-+}$ is stochastically smaller than $F^+$. $\square$

In both uses of Lemma O, $F$ is one of two machines, the results of the other machine are fixed, and $N$ is the number of pulls of $F$ by some strategy. Whether that strategy makes a $`k`$-th pull of $F$ depends on the first $k - 1$ results of $F$ and the fixed results, so $N$ is a stopping time.

We also use (E1) of Step 11. For machines $U$ and $V$ with $h$ pulls left, let $N$ count the $U$ pulls of the best strategy that pulls $V$ first. Then $D_h(U, V) \ge \mathrm{E}[(T - N)^+(\theta_U - \theta_V)]$ for each stopping time $T$ of $`U`$'s results with $1 \le T \le h$. Here $N \le h - 1$. With $T = 1$, $D_h(U, V) \ge -m_V$.

### Machine 2 with much more data

> **Claim 1.** There is a $\Lambda$ such that $\lambda \ge \Lambda$ is impossible for $a$ small.

*Proof.* *$`D_{n-1}(A^+, B) \ge c`$ for every $`\lambda > 1`$.* Let $h = n - 1$ and $t_0 = 1 - \frac{1}{4(X + 1)}$. For $t \ge t_0$ and $a$ small, $c_h(B, t) \ge t - p - X(1 - t) \ge \frac{1}{2}$. Use (E1) with $U = A^+$, $V = B$, and $T$ the index of $`U`$'s first loss if it is at most $\min(K, h)$, and $T = h$ if not, with a constant $K$.

- *First loss at $`T \le \min(K, h)`$.* The term is at least $-K\theta_2$, and these sum to at least $-Kp$.
- *The first $`\min(K, h)`$ results are wins.* $T = h$, and $T - N = N_B \ge 1$ is the number of $B$ pulls. Given $\theta_1 = t$ and $`U`$'s results, $\mathrm{E}[N_B(t - \theta_2)]$ is at least $\frac{1}{2}$ for $t \ge t_0$ by Lemma O, and at least $-hp$ for every $t$.

If $h \le K$, the total is at least $`\frac{1}{2}\mathrm{E}_{A^+}[\theta^K;\ \theta \ge t_0] - 2Kp`$. If $h > K$, it is at least $`\frac{1}{2}\mathrm{E}_{A^+}[\theta^K;\ \theta \ge t_0] - X\,t_0^K - Kp`$. The expectation is at least $cK^{-s_+}$ for $K \ge 1/(1 - t_0)$, since $A^+ = \mathrm{Beta}(a + 1, b)$ with $b \le s_+$. So take $K$ large and then $a$ small.

*Conclusion.* $D_{n-1}(A, B^-) \ge 0$ by induction. So the identity of Step 2 gives $`D_n(A, B) \ge p\,D_{n-1}(A^+, B) - p\,D_{n-1}(A, B^+)^-`$, and $D_{n-1}(A, B^+)^- \le m_{B^+} = \frac{\lambda a + 1}{\lambda s + 1} \le p + \frac{1}{\lambda s_-}$ by (E1) with $T = 1$. For $\lambda \ge \Lambda$ with $\Lambda$ large and $a$ small, $D_n(A, B) \ge p\left(c - p - \frac{1}{\lambda s_-}\right) > 0$. $\square$

**From here on $`1 < \lambda \le \Lambda`$.**

### The mirror bound at a small mean

Let $L(\theta) = a\log\frac{1}{\theta} + b\log\frac{1}{1 - \theta}$ and $g = dB/dA = g_0e^{-\mu L}$. Here $g_0 = \frac{\mathrm{B}(a, b)}{\mathrm{B}(\lambda a, \lambda b)}$ with Euler's Beta function, and $`a\,\mathrm{B}(a, b) \to 1`$ as $a \to 0$, so $g_0 \le 2\Lambda$ for $a$ small. Hence

```math
|g(\theta_1) - g(\theta_2)| \le C\mu\,\big(L(\theta_1) + L(\theta_2)\big). \tag{G}
```

The density of $A$ is at most $`2a\,\theta^{a - 1}(1 - \theta)^{b - 1}`$, and $`\mathrm{E}_A[\theta\,\varphi(\theta)] = p\,\mathrm{E}_{A^+}[\varphi(\theta)]`$. So for $a$ small and $0 < y \le \frac{1}{2}$,

- (A1) $`\mathrm{E}_A[1 + L] \le C`$ and $`\mathrm{E}_A[\theta(1 + L)] \le Cp`$,
- (A2) $`\mathrm{E}_A[\theta(1 + L);\ \theta < y] \le C\,a\,y`$,
- (A3) $`\mathrm{E}_A[1 + L;\ \theta \ge p] \le C\,a\log\frac{1}{a}`$.

Use $\pi$, $\bar\pi$, $\sigma$, $G$ and the bound (M) of Step 14. On $\theta_1 < \theta_2$ with $\theta_1 \ge p$ the integrand of (M) is nonnegative, because $g$ falls on $(p, 1)$ and $G \ge 0$. So

```math
D_n(A, B) \ge \mathrm{E}_{AA}\left[(g(\theta_1) - g(\theta_2))(\theta_2 - \theta_1)\,G;\ \theta_1 < p,\ \theta_1 < \theta_2\right]. \tag{M′}
```

**If $`x_1`$ is a win.** $G \le n$. By (G), (A1) and (A2) this part is at least $`-C\mu\,n \cdot ap \cdot p = -C\mu p\,(an)\,p \ge -C\mu p^2`$.

**If $`x_1`$ is a loss.** $D_{n-1}(A, B^-) > 0$ by induction, since $B^-$ has a mean below $p$ and more data than $A$. For $n = 2$ it is the difference of the two means. So $\bar\pi$, which treats machine 1 as belief $B$ against $A$, leaves machine 1 after this one pull. If $y_1$ is a loss too, $\pi$ leaves machine 2 after one pull, both paths pass $(1, 1)$, and $G = 0$. If $y_1$ is a win, call it an *early return* when there is a $j$ with $1 \le j < \sigma(y)$, $j \le n - 2$ and $D_{n-1-j}(A + y_{1..j}, B^-) < 0$. This event depends only on $y$. Without an early return, $\bar\pi$ stays on machine 2 from $(1, 0)$ to $(1, \min(\sigma, n - 1))$. If $\sigma < n$, $\pi$ passes $(1, \sigma)$ too and $G = 0$. If $\sigma = n$, $G = 1$. So on $x_1 = \text{loss}$,

```math
G = 1\{\sigma(y) = n\} \quad\text{unless there is an early return.}
```

### The main term

Let $f_n(\theta) = \mathrm{P}(\sigma = n \mid \theta_2 = \theta)$. It is a nondecreasing polynomial (Step 13, and the formula with ties in Step 15), and $f_n(\theta) \le \theta$, because $\sigma = 1 < n$ if $y_1$ is a loss.

> **Claim 2.** $`M = \mathrm{E}_{AA}\left[(g(\theta_1) - g(\theta_2))(\theta_2 - \theta_1)(1 - \theta_1)f_n(\theta_2);\ \theta_1 < p,\ \theta_1 < \theta_2\right] \ge c_0\,p\,\mu`$ for $a$ small, with $c_0 > 0$ independent of $n$. This uses the standing assumption $`D_n(A, B) \le 0`$, without which $M$ can be 0.

*Proof.* Compare $M$ with $`M_1 = \mathrm{E}_{AA}\left[(g(\theta_1) - g(\theta_2))\,\theta_2f_n(\theta_2)\right] = \mathrm{E}_A\left[\theta(1 - g(\theta))f_n(\theta)\right]`$, which uses $`\mathrm{E}_Ag = 1`$. The factors $`(\theta_2 - \theta_1)(1 - \theta_1)1\{\theta_1 < p,\ \theta_1 < \theta_2\}`$ and $\theta_2$ differ by at most $`\theta_2\,1\{\theta_1 \ge p\} + 2\theta_1\,1\{\theta_1 < p\}`$. By (G), $f_n(\theta) \le \theta$ and (A1) to (A3), $`|M - M_1| \le C\mu\left(p\,a\log\frac{1}{a} + p\cdot ap\right) \le C\mu p\,a\log\frac{1}{a}`$.

For $M_1$, write $`f_n(\theta) = \int_0^\theta f_n'(c)\,dc`$. This is allowed because $f_n(0) = 0$. So $`M_1 = \int_0^1f_n'(c)H(c)\,dc`$ with

```math
H(c) = \mathrm{E}_A[\theta;\ \theta > c] - \mathrm{E}_B[\theta;\ \theta > c] = p\left[P_1(c) - P_\lambda(c)\right] = -p\int_1^\lambda\partial_tP_t(c)\,dt, \qquad P_t(c) = \mathrm{P}\big(\mathrm{Beta}(ta + 1, tb) > c\big).
```

At $a = 0$, $P_t(c) = (1 - c)^{tb}$ and $`-\partial_tP_t(c) = b\log\frac{1}{1 - c}\,(1 - c)^{tb} \ge 0`$. For fixed $b$, $\partial_tP_t(c)$ is Lipschitz in $a \in [0, 1]$, uniformly in $c \in [0, 1]$, $t \in [1, \Lambda]$ and $b \in [s_-/2, s_+]$, because its $`a`$-derivative is bounded by moments of $\log\theta$ and $\log(1 - \theta)$. So $H(c) \ge -C\mu pa$ for every $c$, and for each $\epsilon_0 > 0$ there is a $c_1(\epsilon_0) > 0$ with $`H \ge c_1(\epsilon_0)\,\mu p`$ on $\left[\frac{1}{4}, 1 - \epsilon_0\right]$ for $a$ small.

*$`f_n(1 - \epsilon_0) \ge \frac{1}{2}`$ for some constant $`\epsilon_0 > 0`$.* Let $\epsilon = \frac{1}{4(X + 1)}$. If $B + y_{1..j}$ has a mean of at least $1 - \epsilon$, Lemma K with $\mathrm{E}(\theta_{A^+} - \theta_2)^+ \le 1 - m_{B + y_{1..j}} \le \epsilon$ gives $D_{n-j}(A, B + y_{1..j}) \le -(1 - \epsilon) + p + X\epsilon < 0$. Let $K = \lceil 2\Lambda s_+/\epsilon\rceil$ and let machine 2 have loss rate $\epsilon_0 = \min\left(\frac{1}{8K}, \frac{\epsilon}{16}\right)$. With probability at least $\frac{7}{8}$ the first $K$ results are wins. The share of losses in the first $j$ results is a reversed martingale in $j$, so by Doob's inequality it stays below $\epsilon/2$ for every $j \ge 1$ with probability at least $\frac{7}{8}$. On both events $\pi$ stays on machine 2 through the first $K$ wins by Lemma W, and after $j \ge K$ results the mean loss rate of $B + y_{1..j}$ is at most $\frac{\Lambda s_+}{j} + \frac{\epsilon}{2} \le \epsilon$. So $\sigma = n$ with probability at least $\frac{3}{4}$.

Since $f_n(\frac{1}{4}) \le \frac{1}{4}$, $f_n$ grows by at least $\frac{1}{4}$ on $\left[\frac{1}{4}, 1 - \epsilon_0\right]$. Hence $`M_1 \ge \frac{1}{4}c_1(\epsilon_0)\,\mu p - C\mu pa`$, and the claim follows for $a$ small. $\square$

### No early return while many pulls are left

> **Lemma N′.** Let $\varepsilon_1 > 0$, $\lambda \le \Lambda$ and $n \le X/p$, and let the theorem hold at smaller horizons. For $a$ small (depending also on $\varepsilon_1$) the following holds. Let $y$ be a record of $j$ results that starts with a win, and let $h = n - 1 - j \ge \varepsilon_1/a$. If $D_{h+1}(A, B + y) \le 0$, then $D_h(A + y, B^-) \ge 0$.

In words: if machine 2 with the results $y$ is worth keeping against a fresh machine 1, then a machine 1 with the same results beats a machine 2 that has just lost. In this proof constants may depend on $\varepsilon_1$. *If $`y`$ has no loss*, use $D_{n-1}(A, B^-) > 0$ and Lemma W. So let $y$ have $w \ge 1$ wins and $l \ge 1$ losses. Write $S = B + y$, $S' = A + y$, $F = B^-$, and suppose that $D_{h+1}(A, S) \le 0$ and $D_h(S', F) < 0$.

**Thresholds.** Let $u = ah \in [\varepsilon_1, s_+X]$, and

$$\vartheta(t) = t - \frac{u}{b(b + 1)}(1 - t)^{b + 1}, \qquad \vartheta_-(t) = t - \frac{\lambda u}{(\lambda b + 1)(\lambda b + 2)}(1 - t)^{\lambda b + 2}.$$

As $a \to 0$, $c_{h+1}(A, t) \to \vartheta(t)$ and $c_h(F, t) \to \vartheta_-(t)$, uniformly in $t \in [0, 1]$, $b \in [s_-/2, s_+]$, $\lambda \in [1, \Lambda]$ and $u$, because $ph = u/s$, $m_Fh = \frac{\lambda u}{\lambda s + 1}$, and $\mathrm{E}(v - t)^+ = \frac{(1 - t)^{\beta + 1}}{\beta + 1}$ for $v \sim \mathrm{Beta}(1, \beta)$. Both functions have slope at least 1, are negative at 0 and equal 1 at 1. Let $t_A$ and $t_-$ be their zeros. They lie in a compact subset of $(0, 1)$. Since $\frac{\lambda b(b + 1)}{(\lambda b + 1)(\lambda b + 2)} \le \frac{b + 1}{b + 2}$, $\vartheta_-(t_A) \ge t_A - \frac{b + 1}{b + 2}t_A = \frac{t_A}{b + 2}$. The slope of $\vartheta_-$ is bounded, so $t_A - t_- \ge 8\varepsilon$ for a constant $\varepsilon > 0$, which we also take small enough that $t_- + 2\varepsilon$ and $t_A$ are at most $1 - 2\varepsilon$. Let $t_1 = t_- + 2\varepsilon$, $t^\sharp = t_A - \varepsilon$ and $t_2 = t_A - 2\varepsilon$. Then $t_2 - t_1 \ge 4\varepsilon$.

**(i) A live record keeps some chance of a high rate:** $`\mathrm{P}(\theta_S > t_2) \ge c\,a`$.

Use (E1) with $U = A$, $V = S$ and $h + 1$ pulls left. Let $T = 1$ if $x_1$ is a loss. If $x_1$ is a win, let $T$ be the optimal stopping time for collecting $\theta_1 - t^\sharp$ per pull, up to $h + 1$ pulls in all, that continues whenever this is at least as good as stopping. So for $1 \le k < T$, $\mathrm{E}[(T - k)(\theta_1 - t^\sharp) \mid x_{1..k}] \ge 0$. Fix the results of $S$ and $\theta_S = t \le t^\sharp$. Whether $N = k$ depends then only on $x_{1..k}$.

- *If $`N \ge 1`$ (whether this holds depends on the results of $`S`$ alone),* then by the property of $`T`$, $`\mathrm{E}[(T - N)^+(\theta_1 - t)] \ge (t^\sharp - t)\,\mathrm{E}(T - N)^+ \ge (t^\sharp - t)\,\mathrm{P}(T = h + 1)`$, since $`N \le h`$.
- *If $`N = 0`$,* $`\mathrm{E}[T(\theta_1 - t)] \ge p - t^\sharp + p\,w_*`$, where $`w_*`$ is the value of the optimal stopping problem after a first win. One way to play it is to make $`K_0`$ more pulls and to go on to the end if and only if the posterior mean is then at least $`t^\sharp`$. A wrong decision there costs at most $`h`$ times the distance between $`\theta_1`$ and the posterior mean, so $`w_* \ge h\left[\mathrm{E}(\theta_{A^+} - t^\sharp)^+ - CK_0^{-1/2}\right] - 2K_0`$. Hence $`p - t^\sharp + pw_* \ge -c_{h+1}(A, t^\sharp) - CK_0^{-1/2} - 2pK_0`$. Here $`-c_{h+1}(A, t^\sharp) \ge -\vartheta(t^\sharp) - o(1) \ge \varepsilon - o(1)`$, so for $`K_0`$ large and then $`a`$ small the total is at least $`\varepsilon/2`$.

*$`\mathrm{P}(T = h + 1) \ge cp`$.* After a first win, continuing is at least as good as stopping when the posterior mean of machine 1 is at least $t^\sharp$. It is also at least as good after any $k \le K_1$ results, for a constant $K_1$ and $a$ small: the play above, started from there with a $K_0$ that depends on $K_1$, has a value of at least $c(K_1)h - C(K_1) > 0$. With probability at least $c$ under $A^+$, $\theta_1 \ge t^\sharp + \varepsilon/2$ and the posterior mean stays above $t^\sharp$ from $K_1$ results on, for $K_1$ large.

So for $t \le t_2$ the conditional expectation is at least $`c\,p`$. For $t > t_2$ it is at least $`-\mathrm{E}\,T \ge -(1 + ph) \ge -(1 + X)`$. Therefore $`0 \ge D_{h+1}(A, S) \ge c\,p\,\mathrm{P}(\theta_S \le t_2) - C\,\mathrm{P}(\theta_S > t_2)`$, which gives (i), since $p \ge a/s_+$.

**(ii) A machine 1 that loses to $`B^-`$ has little chance of a high rate:** $`\mathrm{P}(\theta_{S'} \ge t_1) \le C\,a\log\frac{1}{a}`$.

Use (E1) with $U = S'$, $V = F$ and $h$ pulls left. Let $K = \lceil C_1\log\frac{1}{a}\rceil$, which is below $h$. Let $T = h$ if the share of wins in the next $K$ results of $S'$ is at least $t_- + \frac{3}{2}\varepsilon$, and $T = K$ if not.

- *$`T = K`$.* The term is at least $-K\theta_F$, and these sum to at least $-Km_F \ge -CKa$.
- *$`T = h`$.* $T - N = N_F \ge 1$ is the number of $F$ pulls. Given $\theta_{S'} = t$ and the results of $S'$, Lemma O gives $\mathrm{E}[N_F(t - \theta_F)] \ge c_h(F, t) \ge \frac{\varepsilon}{2}$ for $t \ge t_- + \varepsilon$ and $a$ small. For $t < t_- + \varepsilon$ it is at least $-h$, and there $T = h$ has probability at most $e^{-K\varepsilon^2/2} \le a^2$ (Hoeffding) for $C_1$ large. For $t \ge t_1$, $T = h$ has probability at least $\frac{1}{2}$.

So $0 > D_h(S', F) \ge \frac{\varepsilon}{4}\mathrm{P}(\theta_{S'} \ge t_1) - CKa - ha^2$, which gives (ii).

**(iii) The two are incompatible.** Let $\alpha' = a + w \ge 1$ and $\beta' = b + l \ge 1$ be the parameters of $S'$, and $J = \alpha' + \beta' = s + j$.

- *From $`S`$ to $`S'`$.* The density of $S$ is that of $S'$ times $`\varphi/\mathrm{E}_{S'}\varphi`$ with $\varphi(\theta) = \theta^{\mu a}(1 - \theta)^{\mu b}$. By Jensen's inequality $`\mathrm{E}_{S'}\theta^{\mu a} \ge 1 - \mu a\,\mathrm{E}_{S'}\log\frac{1}{\theta} \ge 1 - Ca\log\frac{1}{a}`$, because $\alpha' \ge 1$ and $J \le C/a$. With (ii), $`\mathrm{E}_{S'}[\theta^{\mu a};\ \theta \le t_2] \ge \frac{1}{2}`$ for $a$ small. So $`\mathrm{E}_{S'}\varphi \ge \frac{1}{2}(1 - t_2)^{\mu b}`$, and $`\mathrm{P}(\theta_S > t_2) \le 2\,\mathrm{P}(\theta_{S'} > t_2)`$.
- *Decay.* The density $e^{\chi}$ of $S'$ is log-concave. If its mean were at least $t_1$, then $\mathrm{P}(\theta_{S'} \ge t_1) \ge 1/e$, against (ii). This is Grünbaum's inequality (1960) for log-concave densities: the logarithm of the tail is concave and its mean under the distribution itself is $-1$, so by Jensen's inequality it is at least $-1$ at the mean. So $\alpha' < t_1J$. For $\theta \ge t_1 + \varepsilon$, $\chi'(\theta) = \frac{\alpha' - 1}{\theta} - \frac{\beta' - 1}{1 - \theta} \le \frac{\alpha' - J\theta}{\theta(1 - \theta)} + \frac{1}{1 - \theta} \le -\frac{J\varepsilon - 1}{1 - \theta}$, which is at most $-(J\varepsilon - 1)$ if $J\varepsilon \ge 1$. If $J\varepsilon < 1$, $J$ is bounded and the next point is not needed. If not, shift by $2\varepsilon$: $`\mathrm{P}(\theta_{S'} > t_2) \le e^{-2\varepsilon(J\varepsilon - 1)}\,\mathrm{P}(\theta_{S'} > t_1)`$.
- *So $`J`$ is small.* By (i) and (ii), $`c\,a \le 2e^{-2\varepsilon(J\varepsilon - 1)}\,C\,a\log\frac{1}{a}`$, and hence $J \le C\log\log\frac{1}{a}$.
- *But then (ii) fails.* $\mathrm{B}(\alpha', \beta') \le 1$, so $`\mathrm{P}(\theta_{S'} \ge t_1) \ge \int_{t_1}^{(1 + t_1)/2}\theta^{\alpha' - 1}(1 - \theta)^{\beta' - 1}d\theta \ge c\,e^{-CJ} \ge \left(\log\frac{1}{a}\right)^{-C}`$, which exceeds $`C\,a\log\frac{1}{a}`$ for $a$ small. $\square$

### The cost of early returns

> **Claim 3.** For every $\epsilon_2 > 0$ and $a$ small, replacing $G$ by $`1\{\sigma(y) = n\}`$ on $x_1 = \text{loss}$ in (M′) changes the right side by at most $`\epsilon_2\,\mu p`$.

*Proof.* The change is at most $`C\mu\,\mathrm{E}_{AA}\left[(1 + L(\theta_1) + L(\theta_2))(1 + G);\ \theta_1 < p,\ x_1 \text{ a loss},\ y_1 \text{ a win, early return}\right]`$, and $G$ is at most the number $k \ge 1$ of machine 1 pulls of $\bar\pi$.

*A record whose mean falls low.* For $0 < \bar m \le \frac{1}{4}$ and $y$ from the prior $A$,

```math
\mathrm{E}_A\left[1 + L(\theta_2);\ y_1 \text{ a win},\ A + y_{1..j} \text{ has mean at most } \bar m \text{ for some } j \ge 1\right] \le C\,p\,\bar m. \tag{L}
```

Stop at the first such $j$. Given the record, $\theta_2 \le 2\bar m$ has probability at least $\frac{1}{2}$ by Markov's inequality, so the event has probability at most $`2\,\mathrm{E}_A[\theta;\ \theta \le 2\bar m] \le C\,a\,\bar m`$ by (A2). Given the record, $`\mathrm{E}\,L \le C`$, because the mean is at most $\frac{1}{4}$, the second parameter is at least $b$, the first at least 1, and $a\log n \le C$. For $\bar m > \frac{1}{4}$, (L) follows from (A1).

*Early returns are rare.* Let $`R = \mathrm{E}_A[1 + L(\theta_2);\ y_1 \text{ a win, early return}]`$. By Lemma N′ an early return needs $h = n - 1 - j < \varepsilon_1/a$. By Lemma K, $D_h(A + y_{1..j}, B^-) < 0$ needs $`m_{A + y_{1..j}} \le m_{B^-}\left(1 + h\,m_{B^{-+}}\right) \le C(a + \varepsilon_1)`$. So $`R \le C\,p\,(a + \varepsilon_1)`$ by (L).

*Machine 1 wins again.* Given $\theta_1$, $x_{2..n}$ contains a win with probability at most $n\theta_1$, and $k \le n$. By (A2) this part of the change is at most $`C\mu\,n^2 \cdot ap \cdot R = C\mu\,(an)(pn)\,R \le C\mu R`$.

*Machine 1 only loses.* If $k \ge q + 1$ with $q \ge 1$, then $\bar\pi$ pulls machine 1 at some point $(q, j)$ with $j \ge 1$, after $q$ losses there. So $D_{h'}(A + y_{1..j}, B + q\text{ losses}) \le 0$ with $h' = n - q - j$, and Lemma K gives

```math
m_{A + y_{1..j}} \le \frac{\lambda a}{\lambda s + q}\left(1 + h'\,\frac{\lambda a + 1}{\lambda s + q + 1}\right) \le \bar m_q := C\left(\frac{a}{q} + \frac{1}{q^2}\right).
```

By (A1), (L) and the bound for $R$, this part is at most $`C\mu\left[R + \sum_{q = 1}^n\min(R, C\,p\,\bar m_q)\right] \le C\mu\left[(Q + 1)R + C\,p\left(a\log n + \frac{1}{Q}\right)\right]`$ for each $Q \ge 1$. Choose $Q$ large, then $\varepsilon_1$ small, then $a$ small. $\square$

### Conclusion

The constants are chosen in the order $\Lambda$, $c_0$, $Q$, $\varepsilon_1$, and $`a_*`$ last, with $`p_* = \min\left(\frac{1}{2}, \frac{a_*}{s_+}\right)`$. By (M′), the bound for $x_1$ a win, Claim 2 and Claim 3 with $\epsilon_2 = c_0/4$, for $a$ small

$$D_n(A, B) \ge \mu p\left[c_0 - Cp - \tfrac{1}{4}c_0\right] > 0,$$

against the assumption. With Claim 1 this covers every $\lambda > 1$. $\square$

**What makes this case work.** The integrand of the mirror bound can be negative only where machine 1 is worse than its prior mean. With $p$ small such a machine loses its first pull almost surely, and then the two paths differ by at most one pull, apart from rare early returns. The missing half of Claim P in this range is Lemma N′: a fresh machine 1 is worth more than a machine 2 that has just lost by a factor that stays away from 1, since one loss is a fixed share of machine 2's $\lambda b_1 \le \Lambda s_+$ pseudo-losses.

**Where it stops.** The constants depend on $X$. For $n$ far above $1/p$ the main term should fall like $`p\,(np)^{-r}`$ with $r = b_1/(1 + b_1)$, a heuristic rate that this step does not prove, and records with a first win on machine 1 are no longer negligible.

**Checks.** `swap_bound_check` in [`invariants.py`](invariants.py) confirms Lemma K in exact rational arithmetic at 400 random pairs of machines with up to 5 pulls left. Four planted errors each made it fail. [`long_horizons/small_means.py`](long_horizons/small_means.py) computes $D_n/(p\mu)$ at $np = 0.5$, 2 and 5 for $n$ up to 240 ([`results/small-means.txt`](results/small-means.txt)). It stays between 0.09 and 0.49 and settles as $p$ falls, as the theorem requires. The script also prints a heuristic estimate that counts only runs in which the first pull wins. For $s_2/s_1 \le 1.5$ it lies 2 to 10 percent below $D_n/(p\mu)$ at $n = 240$. At $s_2/s_1 = 4$ the gap reaches a factor of 2, because there machine 1 can stay the better pull after a loss, which adds to $D_n$. In a one-off run with $n = 8$ to 48 and $np = 0.5$ and 2, no live record gave an early return. These runs are not part of the proof.

## Step 19. Small means at every horizon

Step 18 stops at $n \le X/p$. This step covers the longer horizons. So for $s_1$ in a fixed range, a small mean is settled in full.

> **Theorem.** Let $0 < s_- \le s_+$. There is a $`p_* > 0`$ such that, for every $A$ with $s_- \le s_1 \le s_+$ and mean $`p \le p_*`$, Berry's conjecture holds at every horizon $n$: $D_n(A, B) \ge 0$ for every machine 2 prior $B$ with $q \le p$ and $s_2 \ge s_1$, with strict inequality for $n \ge 2$ and $B \ne A$.
>
> **Corollary.** There is one $N(s_-, s_+)$ such that the conjecture holds for every $n \ge N(s_-, s_+)$, every $A$ with $s_- \le s_1 \le s_+$, whatever its mean, and every $B$.

*The corollary.* For $`p \le p_*`$ use the theorem, and for $`p \ge p_*`$ the horizon $`N(p_*, s_+)`$ at the end of Step 17. $\square$

```mermaid
flowchart TD
    H["Lemma H<br/>a held machine<br/>may still be<br/>near-perfect"] --> Q["Lemma Q<br/>no early return<br/>against one loss"]
    T["Lemma C′<br/>testing bound"] --> Q
    H --> E["Machine 2 is<br/>seldom held"]
    Q --> LA["Loss when<br/>x1 is a loss"]
    E --> LA
    T --> LB["Loss when<br/>x1 is a win"]
    H --> LB
    LA --> D["D_n > 0<br/>for n ≥ X/p"]
    LB --> D
    G["Gain ≥ c a δ^b<br/>min(1, μ log T)"] --> D
    D --> C["Every n, small p"]
    S["Step 18<br/>n ≤ X/p"] --> C
```

**Notation.** As in Step 18: $p = q$, $a, b, s$ belong to machine 1, $s_2 = \lambda s$, $\mu = \lambda - 1 > 0$. Let

$$T = na, \qquad \delta = T^{-1/(1 + b)}, \qquad r = \frac{b}{1 + b}, \qquad \delta^b = T^{-r}.$$

$\eta, \zeta$ are the loss rates of machines 1 and 2. Constants $c, C > 0$ depend only on $s_-$ and $s_+$. "For $T$ large" means $T \ge X_2$ with a constant $X_2$, and "for $a$ small" means $`a \le a_*`$, where $`a_*`$ may depend on $X_2$. The theorem follows from Step 18 with $X = X_2/s_-$ once $D_n(A, B) > 0$ is shown for $T \ge X_2$ and $a$ small. We use induction on $n$ for fixed $A$ and all $B$ together, **assume $`D_n(A, B) \le 0`$ with $`T \ge X_2`$, and derive a contradiction.** By induction $D_{n - 1}(A, B^-) > 0$, because $B^-$ has a lower mean than $A$ and more data.

For $a$ small and all $0 < x < 1$,

- (F1) $`c\,a\,x^b \le P_A(\eta < x)`$ for $x \le \frac{1}{2}$, and $`P_A(\eta < x) \le \frac{C\,a\,x^b}{1 - x}`$. The same holds for $B$ with $\lambda b$ in place of $b$, and for $B^-$ with $\lambda b + 1$, as long as $\lambda \le 4$. For $A^+$ it holds without the factor $a$.
- (F2) If $v \sim \mathrm{Beta}(\beta, \alpha)$ is a loss rate and $W_K$ says that the next $K$ results are wins, then given $W_K$, $v \sim \mathrm{Beta}(\beta, \alpha + K)$. For $\beta \ge s_-/2$, $K \ge 3$ and $k \in [1, 2 + 4s_+]$, $\mathrm{E}\left[\frac{v^k}{1 - v} \mid W_K\right] \le C(\beta/K)^k$ if $\beta \le K$. Without $W_K$, $\mathrm{E}\left[\frac{v^k}{1 - v}\right] \le C z^k$ for the mean $z$ of $v$, if $\alpha \ge 3$ and $z \le \frac{1}{2}$. If $\alpha \ge 1$, $\mathrm{P}(v \le x) \ge x^\beta$, because $v$ falls stochastically as $\alpha$ grows.

(B1) and (B3) are those of Step 14.

### A testing bound

> **Lemma C′.** With $h$ pulls left let $U$ and $V$ have independent Beta loss rates $v$ and $u$, and let $1 \le K \le h/2$. Let $P = \mathrm{P}(W_K)$ for the first $K$ results of $U$, and $`v_0 = 2\,\mathrm{E}[v \mid W_K]`$. Let $\sigma \ge 1$ be the number of $V$ pulls that the best strategy starting with $V$, with the tie rule of Step 14, makes before its first $U$ pull. Then
> ```math
> D_h(U, V) \ge \tfrac{1}{4}P\,\mathrm{E}\left[\sigma(u - v_0)^+\right] - h\,\mathrm{E}\left[1_{W_K}(v - u)^+\right] - \mathrm{P}\left(u < v_0 + \frac{8}{hP}\right).
> ```
> If $D_h(U, V) \le 0$ and $2v_0 \ge 1/h$, the first term is at least $`0.07\,P\,\mathrm{P}(u \ge 2v_0)`$.

*Proof.* This is the proof of Lemma C with another split. Let $f$ be the index of $`U`$'s first loss, $T_0 = f$ if $f \le K$ and $T_0 = h$ on $W_K$, and let $N$ count the $U$ pulls of that best strategy. By (E1), $D_h(U, V) \ge \mathrm{E}[(T_0 - N)^+(u - v)]$. After a switch to $U$ the strategy stays through $`U`$'s first loss, so $N \ge \min(f, h - \sigma)$. Let $Q$ be the event $\sigma > h - K$. It depends on $`V`$'s results only. Where $f \le K$, the term is at least $`-fv\,1_Q`$, which has mean at least $-\mathrm{P}(Q)$. On $W_K$, $T_0 - N$ is the number of $V$ pulls, between $\sigma$ and $h$, so the term is at least $\sigma(u - v)^+ - h(v - u)^+$. By Markov's inequality $\mathrm{P}(v \le v_0 \mid W_K) \ge \frac{1}{2}$, so the first part has mean at least $`\frac{1}{2}P\,\mathrm{E}[\sigma(u - v_0)^+]`$. Keep one half of it. On $Q$, $\sigma \ge h/2$, so the other half and $-\mathrm{P}(Q)$ add up to at least $-\mathrm{E}\left[1_Q\left(1 - \frac{hP}{8}(u - v_0)^+\right)\right] \ge -\mathrm{P}\left(u < v_0 + \frac{8}{hP}\right)$. If $D_h(U, V) \le 0$, then $\sigma \ge \min(f_V, h)$ by Lemma W, and $\mathrm{E}[\min(f_V, h) \mid u] \ge (1 - e^{-1})/u$ for $u \ge 1/h$. $\square$

### A held machine

> **Lemma H.** There are $C_1, X_1$ such that the following holds for $a$ small. Let $h$ pulls be left with $ha \ge X_1$, let $\delta_h = (ha)^{-1/(1 + b)}$, and let $S$ be any machine with a Beta loss rate $v$. If $D_h(A, S) \le 0$, then $`\mathrm{P}(v < C_1\delta_h) \ge c\,a\,\delta_h^b`$.

*Proof.* Let $z_0 = \frac{1}{2}C_1\delta_h$. After a first win of machine 1, with belief $A^+$ and $h - 1$ pulls left, let $T'$ be the optimal stopping time for collecting $z_0 - \eta$ per pull, $0 \le T' \le h - 1$, which goes on whenever that is at least as good as stopping. Let $`w_*`$ be its value. In (E1), with $S$ pulled first by the best strategy and $N$ its number of pulls of machine 1, use the stopping time $1$ if $x_1$ is a loss and $1 + T'$ if it is a win.

*The value.* With $K = \lceil(2b + 2)/z_0\rceil$, stop at a first loss within $K$ pulls and otherwise go on to the end. $K \le h - 1$ for $a$ small, because $`K \le C(ha)^{1/(1 + b)} \le C\,ha`$. The first part costs at most $\mathrm{E}[f\eta] \le 1$. Given $W_K$, $\eta$ has mean at most $z_0/2$. So $`w_* \ge (h - 1)\frac{z_0}{2}P_{A^+}(W_K) - 1 \ge c\,h\,z_0^{1 + b} - 1`$. Since $`h\,\delta_h^{1 + b} = 1/a`$, $`p\,w_* \ge c\,C_1^{1 + b} - 1 \ge 3`$ for $C_1$ large. Fix $C_1$.

*The length.* $`w_* \ge 0`$ gives $`\mathrm{E}_{A^+}[T'(\eta - z_0)^+] \le \mathrm{E}_{A^+}[T'(z_0 - \eta)^+] \le h\,z_0\,P_{A^+}(\eta < z_0) \le C\,h\,z_0^{1 + b}`$. Hence $`\mathrm{E}_{A^+}T' \le h\,P_{A^+}(\eta \le 2z_0) + z_0^{-1}\mathrm{E}_{A^+}[T'(\eta - z_0)^+] \le C\,h\,z_0^b`$, and $`p\,z_0\,\mathrm{E}_{A^+}T' \le C`$.

*The chance of going to the end.* $`P_* = P_{A^+}(T' = h - 1) \ge c\,z_0^b`$. If going on is right and the next result is a win, going on is still right. By induction on the pulls left, the value of going on rises when the belief about $\eta$ improves in the likelihood-ratio order, and a win gives a better belief than a loss. Suppose going on is wrong after the win. Then it is wrong after a loss too, so going on is worth $z_0$ minus the current mean loss rate. That is at most the same quantity after a win, which is negative. So $T'$ runs through a string of wins. It also goes on whenever the mean loss rate is at most $z_0$. Take $\eta \le z_0/16$, which has probability at least $`c\,z_0^b`$. With probability at least $c$ the first $K' = \lceil 4b/z_0\rceil$ results are wins, and by Doob's inequality for the reversed martingale of averages the share of losses in the later results stays below $z_0/2$ with probability at least $\frac{7}{8}$. On both events the mean loss rate stays below $z_0$ after the first $K'$ results.

*Fix $`v`$ and the results of $`S`$.* They determine whether $N = 0$, and then whether $N = k$ depends on $x_{1..k}$.

- *$`v \ge 2z_0`$, $`N = 0`$.* The term has mean at least $`-1 + p\left[w_* + (v - z_0)\mathrm{E}_{A^+}T'\right] \ge p\,\frac{v}{2}(h - 1)P_*`$.
- *$`v \ge 2z_0`$, $`N \ge 1`$.* Only $`x_1 = `$ win counts. For $`k < T'`$, $`\mathrm{E}[(T' - k)(z_0 - \eta) \mid x_{2..k + 1}] \ge 0`$, so the mean is at least $`p\,(v - z_0)\mathrm{E}_{A^+}(T' - N + 1)^+`$. If $`T' = h - 1`$, $`T' - N + 1`$ is the number of pulls of $`S`$, at least $`\min(f_S, h)`$ by Lemma W, where $`f_S`$ is the index of the first loss of $`S`$. So the mean is at least $`p\,\frac{v}{2}\min(f_S, h)P_*`$.
- *$`v < 2z_0`$.* The same steps give at least $`-1 - p\,z_0\,\mathrm{E}_{A^+}T' \ge -C`$.

Average over the results of $S$. Since $\mathrm{E}[\min(f_S, h) \mid v] \ge (1 - e^{-1})/v$, the first two cases give at least $`c\,p\,P_*`$. So $`0 \ge D_h(A, S) \ge c\,p\,z_0^b\,\mathrm{P}(v \ge 2z_0) - C\,\mathrm{P}(v < 2z_0)`$, which is the claim. $\square$

**Live records.** Call a record $y$ of $j$ results *live* if $D_{n - j}(A, B + y) \le 0$, and *stopped* if not. Let $h_0 = \lceil n/2\rceil$, and let $\sigma$ be as in Step 14: the number of machine 2 pulls that the best strategy starting with machine 2 makes before its first pull of machine 1. If $j < \sigma$, then $y_{1..j}$ and all its prefixes are live.

> **(H1)** For every $\lambda > 1$, a live record $y_{1..h_0}$ has mean loss rate at most $4C_1'\delta$, with $C_1' = 3C_1$. Hence $P_B(\sigma > h_0) \le 2P_B(\zeta \le 8C_1'\delta)$, which is at most $`C\,a\,\delta^{\lambda b}`$ for $\lambda \le 4$.

*Proof.* Let $z$ be the mean loss rate. The first parameter of $\zeta$ is at least $zn/2$. If $z > 4C_1'\delta$, (B1) gives $\mathrm{P}(\zeta \le C_1'\delta) \le 2(e/4)^{zn/2}$. Lemma H with $n - h_0 \ge n/3$ pulls left makes this at least $`c\,a\,\delta^b`$, so $z \le \frac{C}{n}\log\frac{T}{a} = \frac{Ca}{T}\log\frac{T}{a}$, which is below $\delta$ for $T$ large and $a$ small. For the second part, given such a record $\zeta \le 2z$ has probability at least $\frac{1}{2}$. $\square$

### Machine 2 with at least four times the data

Let $\lambda \ge 4$. As in Claim 1 of Step 18, $D_n(A, B) \ge p\left[D_{n - 1}(A^+, B) - D_{n - 1}(A, B^+)^-\right]$.

*The second term.* (E1) with stopping time 1 gives $D_{n - 1}(A, B^+)^- \le \mathrm{P}(\sigma = n \mid y_1 = \text{win})$. By (H1) and (B1), since $\zeta$ has mean $\frac{\lambda b}{\lambda s + 1} \ge c$ under $B^+$, this is at most $`2P_{B^+}(\zeta \le 8C_1'\delta) \le 4(C\delta)^{\lambda b} \le C\,\delta^{4b}`$ for $T$ large, with $C$ free of $\lambda$.

*The first term.* Use Lemma C′ with $U = A^+$, $V = B$, $h = n - 1$ and $K = \lceil 1/\delta\rceil$. For $a$ small $K \le 2T = 2na \le h/2$, as the lemma needs. Then $`P \ge c\,\delta^b`$, $v_0 \le C\delta$, and $\sigma \ge 1$ gives a first term of at least $\frac{1}{16}P$. For $x \le \frac{1}{2}$, $`P_B(\zeta < x) \le 2\mathrm{E}_B[\theta_2;\ \zeta < x] = 2p\,P_{B^+}(\zeta < x) \le C\,p\,x^{4b}`$. Here (B1) gives $2(C_0'x)^{\lambda b} \le 2(C_0'x)^{4b}$ if $C_0'x \le 1$, and if not, a probability is at most $1 \le (C_0'x)^{4b}$, with $C_0'$ free of $\lambda$. And for $x > \frac{1}{2}$ it is at most $\frac{p}{1 - x}$. So by (F2) the second term is at most $`h\,P \cdot Cp\,\delta^{1 + 4b} \le C\,P\,\delta^{3b}`$. Since $hP \ge c/(a\delta)$, the third is at most $`C\,p\,\delta^{4b}`$. Hence $`D_{n - 1}(A^+, B) \ge c\,\delta^b`$ for $T$ large.

Together $`D_n(A, B) \ge p\left[c\,\delta^b - C\,\delta^{4b}\right] > 0`$ for $T$ large, a contradiction. **From here on $`1 < \lambda \le 4`$.**

### No early return against one loss

> **Lemma Q.** For $T$ large and $a$ small the following holds. Let $y$ be a live record of $j$ results that starts with a win, and let $h = n - 1 - j$ with $ha \ge X_1$. Then $D_h(A + y, B^-) \ge 0$.

*Proof.* In this proof write $T$ for $ha$ and $\delta$ for $\delta_h$, and let $X_1$ be large. If $y$ has no loss, use $D_{n - 1}(A, B^-) > 0$ and Lemma W. Otherwise let $y$ have $w \ge 1$ wins and $l \ge 1$ losses, $S = B + y$, $S' = A + y$ and $V = B^-$, and suppose $D_h(S', V) < 0$. Let $\beta = b + l$, $\beta_S = \lambda b + l$, and let $z'$ and $z$ be the mean loss rates of $S'$ and $S$, which differ by a factor of at most $4$. Let $`y_* = T^{-1/(2 + \lambda b)}`$. Then $`y_*/\delta \ge T^{e_0}`$ with $e_0 = \frac{1}{1 + b} - \frac{1}{2 + b} > 0$.

*Case $`z' \le c_2y_*`$.* Since $\beta \ge 1$ and $z'$ is small, the second parameter of $S'$ is at least 3. So (F1) for $B^-$ and (F2) give $`h\,\mathrm{E}(v - u)^+ \le C\,T\,z'^{2 + \lambda b} \le Cc_2^2 < \frac{1}{4}`$ for a small constant $c_2$, while $\mathrm{E}(u - v)^+ \ge \frac{1}{2}$. By Lemma X, $S'$ is strictly better, a contradiction.

*Case $`z' > c_2y_*`$.* Let $`K = \lceil C_6\beta/y_*\rceil`$ with a large constant $C_6$, and $P = P_{S'}(W_K)$.

- *$`K \le h/2`$.* By Lemma H and (B1), $`c\,a\,\delta^b \le P_S(v < 2C_1\delta) \le 2(C\delta/y_*)^{\beta_S} \le 2e^{-\beta_S}`$, so $\beta \le C\log\frac{T}{a}$ and $`K \le C\,T^{1/2}\log\frac{T}{a} \le \frac{T}{2a}`$.
- *Upper bound for $`P`$.* Lemma C′ with $U = S'$ has $`v_0 \le 2\beta/K \le 2y_*/C_6`$. Its last sentence applies, because $`\frac{1}{2v_0} = \frac{s + j + K}{4\beta} \le \frac{1}{4z'} + \frac{K}{4\beta} \le \frac{C}{y_*} \le C\,T^{1/2} \le h`$. By (F1) and (F2), $`h\,\mathrm{E}[1_{W_K}(v - u)^+] \le C\,T\,P\,(\beta/K)^{2 + \lambda b} \le C\,C_6^{-2}P \le 0.01P`$. Also $\mathrm{P}(u \ge 2v_0) \ge \frac{1}{2}$. So $`0.02\,P \le \mathrm{P}\left(u < v_0 + \frac{8}{hP}\right)`$. If $\frac{8}{hP} \ge \frac{1}{4}$, then $P \le \frac{32a}{T}$. If not, (F1) gives $`P \le C\,a\left(v_0 + \frac{8}{hP}\right)^{1 + \lambda b}`$, so $`P \le C\,a\,y_*^{1 + \lambda b}`$ or $`P^{2 + \lambda b} \le C\,a\,h^{-1 - \lambda b} = C\,a^{2 + \lambda b}\,T^{-1 - \lambda b}`$. In every case $`P \le C\,a\,T^{-\frac{1 + \lambda b}{2 + \lambda b}}`$.
- *From $`S'`$ to $`S`$.* $`\frac{P_{S'}(W_K)}{P_S(W_K)} = \prod_{i < K}\frac{a + w + i}{\lambda a + w + i}\cdot\frac{\lambda s + j + i}{s + j + i} \ge \prod_{i < K}\left(1 - \frac{\mu a}{w + i}\right) \ge c\,K^{-6a} \ge c\,T^{-6a}`$, because $K \le T/a$ and $a^a$ is bounded below.
- *Lower bound for $`P_S(W_K)`$.* Lemma H applies to $y$ with $h + 1$ pulls left, and $\delta_{h + 1} \le \delta_h \le 2\delta_{h + 1}$, so we use it with $x_0 = 2C_1\delta$. Let $K_0 = \lceil\beta_S/(2x_0)\rceil$, which exceeds $K$ for $T$ large. Since $`\mathrm{P}(v \le x_0) \le (1 - x_0)^{-K_0}\,\mathrm{E}(1 - v)^{K_0}`$ and the parameters of $S$ add up to $\beta_S/z$,
```math
\frac{P_S(v \le x_0)}{P_S(W_K)} \le (1 - x_0)^{-K_0}\prod_{i = K}^{K_0 - 1}\left(1 - \frac{\beta_S}{\beta_S/z + i}\right) \le \exp\left(1.1\,\beta_S - \beta_S\log\frac{\beta_S/z + K_0}{\beta_S/z + K}\right).
```
With $`z \ge c\,y_*`$ the last fraction is at least $`c\,y_*/x_0 \ge c\,T^{e_0}`$, which exceeds $e^2$ for $T$ large. So $`P_S(W_K) \ge P_S(v \le x_0) \ge c\,a\,T^{-\frac{b}{1 + b}}`$ by Lemma H.

Hence $`c\,a\,T^{-6a - \frac{b}{1 + b}} \le C\,a\,T^{-\frac{1 + \lambda b}{2 + \lambda b}}`$. The exponents satisfy $\frac{1 + \lambda b}{2 + \lambda b} - \frac{b}{1 + b} \ge \frac{1 + b}{2 + b} - \frac{b}{1 + b} = e_0$. So $T^{e_0 - 6a} \le C$, which is false for $T$ large and $a$ small. $\square$

### The mirror bound

Use $\pi$, $\bar\pi$, $\sigma$, $G$ and (M) of Step 14, with $L$ and $g = g_0e^{-\mu L}$ of Step 18. $L$ is smallest at $p$, $g_0 \ge 1$, and on the loss part of (M) $\theta_1 < p$ and

```math
g(\theta_2) - g(\theta_1) \le \mu\,g(\theta_2)\,a\log\frac{p}{\theta_1}, \tag{L1}
```

because $L(\theta_1) - L(\theta_2) \le L(\theta_1) - L(p) \le a\log\frac{p}{\theta_1}$. The factor $g(\theta_2)$ turns $`\mathrm{E}_{AA}`$ into $`\mathrm{E}_{AB}`$. For each whole $w \ge 0$, $`\mathrm{E}_A\left[a\log\frac{p}{\theta_1}\,\theta_1^w;\ \theta_1 < p\right] \le \frac{2a^2p^w}{(w + a)^2}`$, which is at most $C$ for $w = 0$ and at most $2a^2p^w$ for $w \ge 1$.

**The gain** is at least $`c\,a\,\delta^b\min(1, \mu\log T)`$. Take $\zeta \le \kappa\delta$ with a small constant $\kappa$, which has $P_A$ at least $`c\,a\,\delta^b`$, and $\theta_1 \le \frac{1}{4}$ with $L(\theta_1) \le C$, which has $P_A$ at least $\frac{1}{2}$ because $`\mathrm{E}_AL \le C`$. Then $g(\theta_1) \ge c$ and $L(\theta_2) - L(\theta_1) \ge b\log\frac{1}{\kappa\delta} - C \ge \frac{r}{2}\log T$, so $g(\theta_1) - g(\theta_2) \ge c\min(1, \mu\log T)$. If $\sigma = n$, then $G \ge 1$, and $\mathrm{P}(\sigma = n \mid \zeta) \ge c$ as in the gain claim of Step 14: after $K = \lceil 1/(\kappa\delta)\rceil$ wins and later losses at a rate of at most $2\kappa\delta$, the mean loss rate of machine 2 is at most $C\kappa\delta$, so $`n\,\mathrm{E}(\zeta - \eta)^+ \le C\,T(\kappa\delta)^{1 + b} = C\kappa^{1 + b}`$ by (F1) and the second part of (F2), whose $\alpha$ is at least $K$ here, and Lemma X applies.

**The loss when $`x_1`$ is a loss** is at most $`C\,\mu\,a\,\delta^{\lambda b} + \mu\,a\,T^{-2}`$. $\bar\pi$ leaves machine 1 after this pull, since $D_{n - 1}(A, B^-) > 0$. If $y_1$ is a loss too, both paths pass $(1, 1)$ and $G = 0$. If $y_1$ is a win, then as in Step 18 $`G = 1\{\sigma = n\}`$, unless there is a $j < \sigma$ with $h = n - 1 - j \ge 1$ and $D_h(A + y_{1..j}, B^-) < 0$. By Lemma Q this needs $ha < X_1$, so $j \ge h_0$ for $T \ge 3X_1$. Let $\kappa_1 = c/X_1$. If the mean loss rate of $A + y_{1..j}$ is at most $\kappa_1$, Lemma K gives $D_h \ge 1 - \kappa_1 - Ca - CX_1\kappa_1 > 0$. So the mean loss rate has to rise above $\kappa_1$ after $h_0$ live results, where it was at most $C\delta$. By Chernoff bounds for $\zeta$ given $y_{1..h_0}$ and for the later results, this has probability at most $e^{-cn}$ with $c$ depending on $X_1$, and then $G \le n$. With (L1) and (H1) the loss is at most $`C\mu\left[P_B(\sigma = n) + n\,e^{-cn}\right]`$, as claimed.

**The loss when $`x_1`$ is a win.** Call this part $\Lambda_W$. We show, for each $\epsilon > 0$, $T$ large and $a$ small,

```math
\Lambda_W \le \epsilon\,\mu\,a\,\delta^b + \tfrac{1}{2}\,\text{gain}. \tag{W}
```

*Short horizons, $`T \le a^{-1/3}`$.* $G \le n = T/a$, so $`\Lambda_W \le 2\mu\,a^2p \cdot T/a \le C\mu\,a^2\,T`$. Since $\delta^b \ge T^{-1}$ and $`a\,T^2 \le a^{1/3}`$, (W) holds. Below $T \ge a^{-1/3}$, so $\log n \le 4\log T$ and $`a\,\delta^b \ge T^{-4}`$.

*Long horizons, $`T \ge a^{-C_0}`$.* Fix a constant $\varepsilon > 0$ with $\varepsilon < e_0$ and $`(3 + 4b)\,\varepsilon < \frac{1}{1 + b}`$ for each $b$ in range, and then $C_0 \ge 1/\varepsilon$. Then $a^{-1} \le T^{1/C_0}$. Let $f \ge 2$ be the index of machine 1's first loss and $\ell = 10\log n$. $f > \ell$ has probability at most $p^{\ell - 1} \le n^{-9}$ for $\theta_1 < p$, so assume $f \le \ell$. Let $x^\circ = x_{1..f}$.

- *$`x^\circ`$ is stopped.* If not, Lemma H and (B1) give $`c\,a\,\delta^b \le (C\ell\delta)^{\lambda b + 1}`$, against $a \ge T^{-1/C_0}$. So $\bar\pi$ leaves machine 1 after exactly $f$ pulls.
- *$`\bar\pi`$ does not return before $`\min(\sigma, n - f)`$.* Let $`y`$ consist of machine 2's first $`j`$ results, $`1 \le j < \sigma`$, and let $`V = B + x^\circ`$ and $`h = n - f - j \ge 1`$. $`y`$ is live, and it starts with a win, because a first loss is stopped. If $`y`$ has no loss, use Lemma W. $`V`$'s loss rate $`u`$ satisfies $`\mathrm{P}(u < x) \le (C\ell x)^{1 + \lambda b}`$ and has mean at least $`c/\ell`$. *For $`j \ge h_0`$,* the mean loss rate of $`y`$ stays below $`\delta T^\varepsilon`$ except with probability at most $`e^{-T^c}`$, as above. Then $`h\,\mathrm{E}(v - u)^+ \le \frac{T}{a}(C\ell)^C(\delta T^\varepsilon)^{2 + \lambda b}`$ is at most a negative power of $`T`$ by the choice of $`\varepsilon`$, and Lemma X says that $`A + y`$ is strictly better than $`V`$. *For $`j < h_0`$,* repeat the proof of Lemma Q with $`y_* = T^{-\frac{1}{2 + \lambda b} - \varepsilon}`$. The bounds $K \le h/2$ and $`2v_0 \ge 1/h`$ still hold, because $`\frac{1}{2 + \lambda b} + \varepsilon < \frac{1}{1 + b}`$. In the first case $`h\,\mathrm{E}(v - u)^+ \le T^{1 + 1/C_0}(C\ell)^C\,y_*^{2 + \lambda b} \le (C\ell)^C\,T^{-\varepsilon}`$, below $`\mathrm{E}(u - v)^+ \ge c/\ell`$. In the second case the same bound makes the term $`h\,\mathrm{E}[1_{W_K}(v - u)^+]`$ at most $`0.01P`$, and Lemma C′ gives $`P \le (C\ell)^C\,T^{-\frac{1 + \lambda b}{2 + \lambda b}}`$. The lower bound is $`P \ge c\,T^{-6a}\,a\,\delta^b \ge c\,T^{-6a - \frac{1}{C_0} - \frac{b}{1 + b}}`$. These contradict each other for $`C_0`$ large and $`T`$ large.
- *$`\pi`$.* When $\pi$ leaves machine 2 it moves to machine 1 and stays through its first loss, by Lemma W.

So $G = 0$ if $\sigma \le n - f$, and $G \le f$ if not. $\mathrm{E}[f \mid \theta_1, x_1 = \text{win}] \le 3$, so by (H1) $`\Lambda_W \le C\mu\,a^2p \cdot a\,\delta^{\lambda b} + \mu\,n^{-7}`$, and (W) holds.

*Middle horizons, $`a^{-1/3} \le T \le a^{-C_0}`$.* Here $a$, $\delta$ and $1/n$ are powers of each other. The constants below are chosen in the order $`l_*`$, $C_8$, $C_7$, $C_9$, $\varepsilon_3$, $`l_{**}`$, $\varepsilon_9$, $`w_*`$, where $`l_*`$ serves every $\varepsilon_3 \le \frac{1}{8(1 + b)}$. $\varepsilon_3$ also satisfies $`C_8\varepsilon_3 < \frac{1}{C_0}`$ and $`C_9\varepsilon_3 < \frac{1}{2}`$, which Lemma C′ needs below.

**(i) $`y_1`$ is a loss.** Then $G = 0$ except with probability $e^{-cn}$. $\bar\pi$ goes from $(\sigma(x), 0)$ to $(\sigma(x), 1)$. $\pi$ leaves machine 2 at $(0, 1)$ and stays on machine 1 while $D_{n - 1 - i}(A + x_{1..i}, B^-) \ge 0$. By Lemma Q, with $x$ in the role of $y$, this holds for each $i < \sigma(x)$. Here $\sigma(x) \le h_0$ except with probability $e^{-cn}$, because a live $x_{1..h_0}$ is almost all wins by (H1) and $\theta_1 < p$.

**(ii) $`y_1`$ is a win and $`\zeta \ge T^{-\varepsilon_3}`$.** Again $G = 0$, except with probability at most $n^{-9}$. Both loss rates are at least $T^{-\varepsilon_3}$, so except with that probability no run of wins is longer than $T^{2\varepsilon_3}$. Then a record with $l$ losses has at most $(l + 1)(T^{2\varepsilon_3} + 1)$ results.

- *Records stop early.* If a record with $l$ losses is live, Lemma H and (B1) give $`T^{-4} \le C\,(C\,T^{2\varepsilon_3}\delta)^{\lambda b + l}`$, so $`l \le l_*`$ for a constant $`l_*`$. Hence $\sigma(x)$ and $\sigma(y)$ are at most $T^{3\varepsilon_3}$.
- *Live against stopped.* Let $a = \delta^\omega$, so $\omega$ lies between two positive constants. Let $\xi$ be a live record with $w \ge 1$ wins and $l$ losses, and $\xi'$ a stopped one with $w' \ge 1$ wins and $`l' \le l_* + 1`$ losses, both of at most $T^{3\varepsilon_3}$ results. The records used below meet this: both first results are wins, and $\xi'$ is a first stopped record, so without its last result it is live and has at most $`l_*`$ losses. Then $l \le l'$. For $\xi$, Lemma H and (B1) give $`c\,\delta^{\omega + b} \le (C\,T^{3\varepsilon_3}\delta)^{\lambda b + l}`$, so $l + \mu b \le \omega + C\varepsilon_3$. For $\xi'$ we show $l' + \mu b \ge \omega - C_7\varepsilon_3$. If not, use Lemma C′ with $U = B + \xi'$, $V = A$ and $K = \lceil T^{C_8\varepsilon_3}/\delta\rceil$, supposing $D(U, V) \le 0$. Lemma C′ needs $K \le h/2$ for the $h$ pulls left. This holds for $T$ large, because $`K \le 2\,T^{1 + C_8\varepsilon_3}`$, while $`h \ge \frac{n}{2} = \frac{T}{2a} \ge \frac{1}{2}T^{1 + 1/C_0}`$ in the middle range. Here $`P \ge c\,K^{-\lambda b - l'}`$, and $2v_0 \ge \frac{c}{K + T^{3\varepsilon_3}} \ge \frac{1}{h}$, so the last sentence of Lemma C′ applies. The second term of Lemma C′ is at most $`C\,T\,K^{-1 - b}P \le C\,T^{-C_8\varepsilon_3}P`$. For the third, $\lambda b + l' < b + \omega - C_7\varepsilon_3$ gives $hP \ge 1/\delta$ for $C_7$ and $T$ large, so $`v_0 + \frac{8}{hP} \le \frac{1}{2}`$ and (F1) applies. It is at most $`C\,a\left(K^{-b} + (hP)^{-b}\right)`$, and both parts are below a negative power of $T$ times $P$ if $C_7$ is large against $C_8$: in powers of $1/\delta$, $P/(aK^{-b})$ has exponent at least $\omega - \mu b - l' - C\varepsilon_3$, and $P^{1 + b}h^b/a$ has exponent at least $(1 + b)(\omega - \mu b - l' - C\varepsilon_3)$. So $D(U, V) > 0$ and $\xi'$ is live, a contradiction. Together $l \le l' + C\varepsilon_3$, and for $\varepsilon_3$ small $l \le l'$.
- *The live record wins:* $D_m(A + \xi, B + \xi') \ge 0$ with $m = n - |\xi| - |\xi'|$. Suppose first that $l = l'$. If $w \le w'$, Lemma W, used $w' - w$ times, turns $D_{n - |\xi|}(A, B + \xi) \le 0$ into $D_{n - |\xi'|}(A, B + \xi') \le 0$, against $\xi'$ being stopped. So $w \ge w' + 1$. Then $a + w \ge \lambda a + w'$ and $b + l \le \lambda b + l'$, and Berry's dominance theorem (Step 4) applies. Now let $l \le l' - 1$. Use Lemma C′ with $U = A + \xi$, $V = B + \xi'$, $\beta = b + l$, $\beta_V = \lambda b + l' \ge \beta + 1$ and $`K = \lceil m^{1/(1 + \beta_V)}\,T^{C_9\varepsilon_3}\rceil`$. Since $`\beta_V \ge 1`$, $m \ge T$ and $`C_9\varepsilon_3 < \frac{1}{2}`$, $K \le m/2$ for $T$ large. By (B1) $`\mathrm{P}(u < x) \le (C\,T^{3\varepsilon_3}x)^{\beta_V}`$, and $`P \ge c\,K^{-\beta}`$. Again $2v_0 \ge \frac{1}{m}$. By (B3) the second term is at most $`m\,P\,T^{C\varepsilon_3}K^{-1 - \beta_V}`$, which is small against $P$ for $C_9$ large. The third is at most $T^{C\varepsilon_3}\left(K^{-\beta_V} + (mP)^{-\beta_V}\right)$. Here $`K^{-\beta_V} \le C\,K^{-1}P`$, and $`P^{1 + \beta_V}m^{\beta_V} \ge c\,m^{\beta_V - \beta}\,T^{-C\varepsilon_3} \ge c\,m\,T^{-C\varepsilon_3}`$. So both are small against $P$ for $\varepsilon_3$ small, and $D_m(U, V) > 0$.
- *The paths meet.* $\bar\pi$ moves from $(\sigma(x), 0)$ to $(\sigma(x), \sigma(y))$ without a return, by the last point with $\xi = y_{1..j}$ and $\xi' = x_{1..\sigma(x)}$. $\pi$ moves from $(0, \sigma(y))$ to the same point, with $\xi = x_{1..i}$ and $\xi' = y_{1..\sigma(y)}$. If $i = 0$ or $j = 0$, the other record is stopped, which is the claim itself. So $G = 0$.

**(iii) $`y_1`$ is a win and $`\zeta < T^{-\varepsilon_3}`$.** Here $G$ may be positive, and gains with the same results outweigh the loss. Let $M_0 = \lceil T^{\varepsilon_9}\rceil$ and $\theta^\circ = T^{-2\varepsilon_9}$, with $\varepsilon_9$ so small that $p/\theta^\circ \le a^{1/2}$.

*For $`\theta_1 \le \theta^\circ`$ both paths pull machine 1 at most $`M_0`$ times, except with probability at most $`n^{-6}`$.* Except with that probability, $`x_{1..M_0}`$ has at most $`w_*`$ wins, a constant, since the expected number is $`T^{-\varepsilon_9}`$. In the same sense $`y`$ has at most $`l_{**}`$ losses in its first $`(\log n)^2`$ results, since $`n \le T^4`$ and $`\left((\log n)^2T^{-\varepsilon_3}\right)^{l_{**} + 1} \le n^{-7}`$ for a constant $`l_{**}`$ that depends on $`\varepsilon_3`$, and a share of losses of at most $`\frac{1}{8}`$ in its first $`j`$ results for each $`j \ge (\log n)^2`$. Let $`F`$ be machine 1 after $`x_{1..M_0}`$, from either prior. Then $`m_F \le C/M_0`$ and $`\mathrm{P}(\theta_F \ge \frac{1}{4}) \le e^{-cM_0}`$. In particular $`x_{1..M_0}`$ is not live: Lemma H would need a chance of at least $`c\,T^{-4}`$ for a loss rate near 0, and it is at most $`e^{-cM_0}`$. So machine 2 has been pulled by then. Let $`S`$ be machine 2 after $`j \ge 1`$ results, from either prior, with $`h`$ pulls left.

- *$`j \ge (\log n)^2`$.* $\mathrm{P}(\theta_S < \frac{1}{2}) \le e^{-c(\log n)^2}$, so $`h\,\mathrm{E}(\theta_F - \theta_S)^+ < \frac{1}{4} \le \mathrm{E}(\theta_S - \theta_F)^+`$ and Lemma X says that $S$ is strictly better.
- *$`j < (\log n)^2`$.* $S$ has a win and at most $`l_{**}`$ losses, so $m_S \ge c$ and $\mathrm{P}(\theta_S \ge \frac{3}{4}) \ge c$. Let $K_1 = \lceil C\log n\rceil$. If $h \le K_1$, Lemma K gives $D_h(S, F) \ge m_S - m_F(1 + h) > 0$. If $h > K_1$, use (E1) with $U = S$, $V = F$ and the stopping time $h$ if at least $\frac{5}{8}$ of the next $K_1$ results of $S$ are wins, and $K_1$ if not. In the second case the term is at least $-K_1\theta_F$, with mean at least $-CK_1/M_0$. In the first, $T_0 - N \ge 1$ is the number of $F$ pulls. The term is at least $\frac{1}{4}$ if $\theta_S \ge \frac{1}{2}$ and $\theta_F \le \frac{1}{4}$, and the other cases cost at most $h(n^{-5} + e^{-cM_0})$. So $D_h(S, F) \ge c - o(1) > 0$.

*Comparison.* The gain below may overlap the main gain. (W) spends half of the whole gain, once. Let $\mathcal{E}$ be the event that both paths pull machine 1 at most $M_0$ times. $\mathcal{E}$, and $G$ on $\mathcal{E}$, depend only on $x_{1..M_0}$ and $y$. Fix $y$, $\theta_2$ and a string $x_{1..M_0}$ with $w \ge 1$ wins. By (L1) its loss weight is at most $`\mu\,g(\theta_2) \cdot 2a^2p^w`$. For $\theta_1 \in [\theta^\circ/2, \theta^\circ]$ it brings a gain: $`L(\theta_2) - L(\theta_1) \ge b\,\varepsilon_3\log T - C \ge 1`$, so $(g(\theta_1) - g(\theta_2))(\theta_2 - \theta_1) \ge \frac{\mu}{2}g(\theta_2)$, and since $M_0\theta^\circ \le 1$ its weight is at least $`\mu\,g(\theta_2) \cdot c\,a\,(\theta^\circ/2)^w`$. The ratio is at most $`C\,a\,(2p/\theta^\circ)^w`$, which is small. So this part of $\Lambda_W$ is at most $`\frac{1}{2}\,\text{gain} + \mu\,n^{-5}`$.

Parts (i) to (iii) give (W), since $`\mu\,n^{-5}`$ is small against $`\mu\,a\,\delta^b \ge \mu\,a/T \ge \mu/n`$. $\square$

### Conclusion

By (M), the bounds for the gain and the first loss, and (W) with a small $\epsilon$,

```math
D_n(A, B) \ge a\,\delta^b\left[c\min(1, \mu\log T) - C\mu\,T^{-r\mu} - 2\epsilon\mu\right].
```

If $\mu\log T \le 1$, the bracket is at least $\mu(c\log T - C - 2\epsilon) > 0$ for $T$ large. If $\mu\log T > 1$, then $`\mu\,T^{-r\mu} \le \frac{1}{e\,r\log T}`$, and the bracket is at least $c - \frac{C}{\log T} - 6\epsilon > 0$ for $\epsilon$ small and $T$ large. Both contradict $D_n(A, B) \le 0$. The constants are fixed in the order $\epsilon$ (from the $c$ of the gain), $X_1$, $X_2$ and $`a_*`$. Step 18 with $X = X_2/s_-$ covers $n < X_2/a$. So the theorem holds with $`p_*`$ the least of $\frac{1}{2}$, $`a_*/s_+`$ and the bound that Step 18 gives for this $X$. $\square$

**Why it works.** Machine 1 is worth testing because it may turn out near-perfect, with a chance of order $`a\,\delta^b`$. Lemma H says that machine 2 is held only while its own chance of being near-perfect is at least of that order. A single loss lowers that chance by a power of $T$, so a machine with one loss does not come back against a held one. What is left is the comparison of Step 14: extra data on machine 2 makes a near-perfect machine 2 rarer by the factor $T^{-r\mu}$.

**What it leaves.** For $s_1$ in a fixed range, one $N(s_-, s_+)$ serves every mean. The proof gives no usable value of $`p_*`$ or $N$. For means between $`p_*`$ and 1, the horizons from 12 up to $N$ stay open, apart from the cases of Steps 10, 15, 16 and 17. This step gives no single $N$ at two edges: $s_1$ and $p$ near 0 together, which Step 20 settles, and $s_1$ very large with $b_1$ not small.

**Checks.** [`long_horizons/held_records.py`](long_horizons/held_records.py) computes the sizes this step uses, for $b_1 = 0.5$, 1 and 2.5, $p$ from 0.02 to 0.1, $n \le 180$ and three ratios $s_2/s_1$, which gives $T$ from 3 to 50 ([`results/held-records.txt`](results/held-records.txt)). $`D_n/(a\,\delta^b\min(1, \mu\log T))`$ stayed between 0.18 and 1.73. Over live records with at least $n/4$ pulls left, the ratio $`\mathrm{P}(v < 2\delta_h)/(a\,\delta_h^b)`$ of Lemma H was at least 9, and the smallest $D_h(A + y, B^-)$ of Lemma Q was 0.016. In one-off float runs, Lemma C′ held for 17,697 random pairs of machines, with a positive bound in 2,186 of them, and (M) held within sampling error for 12 pairs of priors with $n = 40$ and $p$ up to 0.44. These horizons are far below the ones the proof needs, so the runs agree with the theorem and are not part of the proof.

## Step 20. Almost no data on machine 1

Steps 17 and 19 leave one edge at small $s_1$: a mean $p$ and an amount of data $s_1$ that go to 0 together. This step covers it. The result has no condition on $p$.

> **Theorem.** There is an $s_0 > 0$ such that, for every $A$ with $s_1 \le s_0$, Berry's conjecture holds at every horizon $n$: $D_n(A, B) \ge 0$ for every machine 2 prior $B$ with $q \le p$ and $s_2 \ge s_1$, with strict inequality for $n \ge 2$ and $B \ne A$.
>
> **Corollary.** For every $S$ there is one $N(S)$ such that the conjecture holds for every $n \ge N(S)$, every $A$ with $s_1 \le S$ and every $B$. If $s_1 \le S$ and $s_2 - s_1 \ge N(S) - 6$, it holds at every horizon.
>
> **Proposition.** There are $`p_* > 0`$ and $`s_* > 0`$ such that the statement of the theorem holds for every $A$ with $`p \le p_*`$ and $`s_1 \le s_*`$.

*From the proposition to the rest.* Take $`p_*, s_*`$ from the proposition and let $`s_*'`$ be the bound that the proposition of Step 17 gives for $`p_0 = p_*`$. Then $`s_0 = \min(s_*, s_*')`$ proves the theorem. For the corollary use the theorem if $s_1 \le s_0$, and the corollary of Step 19 with $s_- = s_0$, $s_+ = S$ if not. If also $s_2 - s_1 \ge N(S) - 6$, Steps 9 and 10 cover the horizons below $N(S)$. $\square$

In words, if you know almost nothing about machine 1, you should pull it first whenever its mean is at least as high. As before, there is no usable value of $s_0$.

```mermaid
flowchart TD
    P["Proposition<br/>p and s1 small"] --> T["Every n,<br/>every mean,<br/>if s1 ≤ s0"]
    S17["Step 17<br/>p ≥ p0,<br/>s1 small"] --> T
    T --> C["One N(S) for<br/>all s1 ≤ S"]
    S19["Step 19<br/>s1 in a<br/>fixed range"] --> C
```

The rest of this step proves the proposition. The plan is that of Steps 18 and 19. Two things change. The chance that machine 1 is near-perfect is now $p$ and no longer of order $a_1$, so the unit of time is $1/p$. And every error has to carry a factor $s_1$, because $D_n$ is only of order $`p\,(s_2 - s_1)`$ at short horizons. An exact form of the main term supplies that factor.

**Reduction.** If $s_2 = s_1$ and $B \ne A$, then $q < p$ and strict dominance (Step 4) applies. If $s_2 > s_1$ and $q < p$, the reduction of Step 5 moves machine 2 to mean $p$ without raising $D_n$ or changing $s_2$. So at each horizon it is enough to treat $q = p$ and $s_2 > s_1$, and the result then covers every $B$ with $q \le p$ at that horizon. The induction below needs that, since $B^-$ has a mean below $p$.

**Notation.** $a, b, s$ belong to machine 1, $p = q$, $s_2 = \lambda s$, $\mu = \lambda - 1 > 0$, $`p \le p_* \le \frac{1}{8}`$, $`s \le s_* \le \frac{1}{8}`$, and

$$T = np, \qquad \delta = T^{-1/(1 + b)}, \qquad r = \frac{b}{1 + b} \le \frac{1}{9}, \qquad \kappa = b\log T.$$

$X_t$ is the prior with mean $p$ and concentration $t$, so $A = X_s$ and $B = X_{\lambda s}$. Constants $c, C > 0$ are absolute, except that they may depend on an upper bound $\Lambda$ for $s_2$ once one is fixed. We use induction on $n$ for fixed $A$ and all $B$, **assume $`D_n(A, B) \le 0`$ with $`n \ge 2`$ and derive a contradiction.** By induction $D_{n - 1}(A, B^-) > 0$. "For $p$ small" means $`p \le p_*`$ with $`p_*`$ chosen last.

### Facts that hold down to $s = 0$

Let $t \le \Lambda$ and $0 < x < 1$. The density of the loss rate under $X_t$ is $`p(1 - p)t\,\gamma(t)\,\eta^{(1 - p)t - 1}(1 - \eta)^{pt - 1}`$ with $\gamma(t) = \frac{\Gamma(1 + t)}{\Gamma(1 + pt)\Gamma(1 + (1 - p)t)}$ between two positive constants. So

- (E1′) $`P_{X_t}(\eta < x) \le \frac{C\,p\,x^{(1 - p)t}}{1 - x}`$, and $`P_{X_t}(\eta < x) \ge c\,p\,x^{(1 - p)t}`$ for $x \le \frac{1}{2}$.
- (E2′) $`P_{X_t^-}(\eta < x) \le \frac{C\,pt\,x^{1 + (1 - p)t}}{1 - x}`$ and $`P_{X_t^+}(\eta < x) \le C\,x^{(1 - p)t}`$, with $`P_{X_t^+}(\eta < x) \ge c\,x^{(1 - p)t}`$. For $k \in [1, 5]$ and $K \ge 3$, $`\mathrm{E}_{A^+}\left[\frac{\eta^k}{1 - \eta} \mid W_K\right] \le C\,b\,K^{-k}`$.
- (E3′) $`\mathrm{E}_{X_t}[\theta\,\varphi(\theta)] = p\,\mathrm{E}_{X_t^+}\varphi`$, and $`\mathrm{E}_{X_t}[\theta;\ \theta \le y] \le C\,pt\,y`$ for $y \le \frac{1}{2}$.
- (E4′) With $L$ and $g = dB/dA = g_0e^{-\mu L}$ of Step 18, $`\mathrm{E}_A[1 + L] \le C`$ and $`\mathrm{E}_A[\theta(1 + L)] \le Cp`$. Also $`\mathrm{E}_{X_t}[\theta\eta(1 + L)] \le C\,pt`$, because $`\mathrm{E}_{X_t}[\theta\eta] = \frac{p(1 - p)t}{1 + t}`$ and the weight $\theta\eta$ raises both Beta parameters by 1. For functions $\varphi_1, \varphi_2 \ge 0$, $`\mathrm{E}_{AA}\left[|g(\theta_1) - g(\theta_2)|\,\varphi_1(\theta_1)\varphi_2(\theta_2)\right]`$ is at most $`\mathrm{E}_B\varphi_1\mathrm{E}_A\varphi_2 + \mathrm{E}_A\varphi_1\mathrm{E}_B\varphi_2`$, and for $\lambda \le 4$ also at most $`C\mu\,\mathrm{E}_A[(1 + L)\varphi_1]\,\mathrm{E}_A[(1 + L)\varphi_2]`$, since $1 \le g_0 \le C$ there.

> **Lemma V.** Let $Q_t(x) = P_{X_t^+}(\eta < x)$. For $s \le \lambda s \le \Lambda$ and $0 < x < 1$, $`Q_s(x) - Q_{\lambda s}(x) \ge -C\,p\,\mu b`$, and there is a constant $C'$ such that $`Q_s(x) - Q_{\lambda s}(x) \ge c\,x^b\min\left(1, \mu b\log\frac{1}{x}\right)`$ if $\log\frac{1}{x} \ge C'p$.

*Proof.* Substituting $v = xw$ in the integral of the density, $`Q_t(x) = \gamma(t)\,x^{(1 - p)t}(1 + \rho(t, x))`$ with $\rho = (1 - p)t\int_0^1w^{(1 - p)t - 1}\left[(1 - xw)^{pt} - 1\right]dw$. At $p = 0$, $\gamma = 1$ and $\rho = 0$ for every $t$. Both $\frac{d}{dt}\log\gamma$ and $\frac{d}{dt}\log(1 + \rho)$ are at most $Cp$ in absolute value, because $|(1 - xw)^{pt} - 1| \le pt\log\frac{1}{1 - w}$, which is integrable and at most $`C\,pt\,w`$ for $w \le \frac{1}{2}$. So $\log Q_s(x) - \log Q_{\lambda s}(x) \ge \mu s\left[(1 - p)\log\frac{1}{x} - Cp\right]$, and both claims follow. $\square$

**Lemmas H, Q and N′.** They hold for $`s \le s_*`$ and $\lambda s \le \Lambda$ in the following form, with the same proofs.

- *Lemma H, for every machine $`S`$:* there are absolute $C_1, X_1$ such that $hp \ge X_1$ and $D_h(A, S) \le 0$ imply $`\mathrm{P}(v < C_1\delta_h) \ge c\,p\,\delta_h^b`$, where $\delta_h = (hp)^{-1/(1 + b)}$. The proof uses machine 1 only through $p$ and $`c\,x^b \le P_{A^+}(\eta < x) \le C\,x^b`$, which is (E2′), and the mean $\frac{b}{s + 1 + K}$ of $\eta$ given $W_K$. It needs $`h\,\delta_h^{1 + b} = 1/p`$, which is the definition of $\delta_h$.
- *(H1), for every $`\lambda > 1`$, $`T`$ large and $`p`$ small:* a live record $y_{1..h_0}$ with $h_0 = \lceil n/2\rceil$ has mean loss rate $z \le 4C_1'\delta$. The last lines of the old proof need more care, because $b$ may be small against $\frac{1}{\log T}$. If $z > 4C_1'\delta$, (B1) and Lemma H give $`c\,p\,T^{-r} \le 2(e/4)^{zn/2}`$, so $zn \le C\left(1 + \log\frac{1}{p} + r\log T\right)$. Since $\delta = T^{r - 1}$ and $n = T/p$, $`\frac{z}{\delta} \le C\,p\left(1 + \log\frac{1}{p} + r\log T\right)T^{-r} \le C\,p\left(1 + \log\frac{1}{p}\right)`$, a contradiction for $p$ small. As $z \le 1 - p$, the record has at most $zh_0$ losses, so a Chernoff bound gives $\mathrm{P}(\sigma > h_0 \mid \zeta) \le e^{-cn\zeta}$ for $\zeta \ge C_3\delta$ with $C_3 \ge 8C_1'$, free of $\lambda$, and $`P_B(\sigma > h_0) \le C\,p\,\delta^{\lambda b}`$ if $\lambda s \le \Lambda$.
- *Lemma Q:* there is an $X_Q \ge X_1$, which depends on $\Lambda$, such that a live record $y$ of $j$ results that starts with a win has $D_h(A + y, B^-) \ge 0$ with $h = n - 1 - j$ if $hp \ge X_Q$. In the proof write $T = hp$. Since $l \ge 1$, the mean loss rates $z$ and $z'$ differ by a factor of at most $1 + \Lambda$, and (F2) is used with $k \le 2 + \Lambda$ and first parameters of at least 1. By (E2′) the chance of a small loss rate for $V = B^-$ is at most $`C\,p\,x^{1 + \lambda b}/(1 - x)`$, so $`P \le C\,p\,T^{-\frac{1 + \lambda b}{2 + \lambda b}}`$. The ratio of $P_{S'}(W_K)$ to $P_S(W_K)$ is at least $`c\,K^{-C\mu a} \ge c\,T^{-C\Lambda p}`$, since $\mu a \le \Lambda p$ and $K \le T/p$. Lemma H gives $`P_S(W_K) \ge c\,p\,T^{-r}`$. As $\frac{1 + \lambda b}{2 + \lambda b} \ge \frac{1}{2}$ and $r \le \frac{1}{9}$, these contradict each other for $T \ge X_Q$ and $p$ small.
- *Lemma N′:* for $X \ge \varepsilon_1 > 0$ and $p$ small, depending on $X$, $\varepsilon_1$ and $\Lambda$, the same conclusion holds if $\varepsilon_1 \le hp$ and $np \le X$. With $u = hp$ the limits of the two thresholds are the zeros of
$$\vartheta(t) = t - \frac{u}{1 + b}(1 - t)^{1 + b}, \qquad \vartheta_-(t) = t - \frac{\lambda s}{1 + \lambda s}\cdot\frac{u}{2 + \lambda b}(1 - t)^{2 + \lambda b},$$
uniformly in $0 \le b \le \frac{1}{8}$ and $\lambda s \le \Lambda$, and $\vartheta_-(t_A) \ge t_A\left(1 - \frac{1 + b}{2 + \lambda b}\right) \ge \frac{7}{16}t_A$. So they stay apart. Here $t_-$ may be close to 0. The proof uses only that $t_A$ stays in a compact subset of $(0, 1)$ and that $t_1 \ge 2\varepsilon$, and both hold. The other parts of the proof hold with $p$ in place of $a$: (i) gives $`\mathrm{P}(\theta_S > t_2) \ge c\,p`$, (ii) gives $`\mathrm{P}(\theta_{S'} \ge t_1) \le C\,p\log\frac{1}{p}`$ because $B^-$ has mean at most $p$, and (iii) uses $\mu a \le \Lambda p$, $\mu b \le \Lambda$ and $J \le C/p$.

### Machine 2 with much data

As in Steps 18 and 19, $D_n(A, B) \ge p\left[D_{n - 1}(A^+, B) - D_{n - 1}(A, B^+)^-\right]$.

> **Claim 1.** There is an absolute $X_0$ such that $\lambda s \ge 4$ is impossible for $T \ge X_0$ and $p$ small. For each $X$ there is a $\Lambda(X)$ such that $\lambda s \ge \Lambda(X)$ is impossible for $T \le X$ and $p$ small.

*Proof.* *Long horizons.* Now $\lambda b \ge 3$. By (H1) and (B1), $D_{n - 1}(A, B^+)^- \le 2P_{B^+}(\zeta \le C\delta) \le 4(C\delta)^{\lambda b} \le C\delta^3$ for $T$ large, with $C$ free of $\lambda$. For $D_{n - 1}(A^+, B)$ use Lemma C′ with $U = A^+$, $V = B$ and $K = \lceil 1/\delta\rceil$. Then $`P \ge c\,\delta^b`$ and the first term is at least $\frac{1}{16}P$. As in Step 19, $`P_B(\zeta < x) \le \frac{C\,p\,x^3}{1 - x}`$ with $C$ free of $\lambda$. So by (E2′) the second term is at most $`C\,np\,P\,\delta^4 \le C\,P\,\delta^2`$, and since $`hP \ge c/(p\,\delta)`$ the third is at most $`C\,p\,\delta^3`$. Hence $`D_{n - 1}(A^+, B) \ge c\,\delta^b`$, and $`D_n(A, B) \ge p\left[c\,\delta^b - C\,\delta^3\right] > 0`$ for $T$ large.

*Short horizons.* This is Claim 1 of Step 18. Its proof gives $D_{n - 1}(A^+, B) \ge c$ for every $\lambda$, with $c$ depending on $X$, because $`\mathrm{E}_{A^+}[\theta^K;\ \theta \ge t_0] \ge c\,K^{-b}`$ for $b \le \frac{1}{8}$, and $D_{n - 1}(A, B^+)^- \le p + \frac{1}{\lambda s}$. $\square$

The constants are chosen in this order: $\Lambda = 4$ gives $X_Q$ and $X_2 \ge \max(X_0, 3X_Q)$ for the long horizons $T \ge X_2$. Then $\Lambda = \max(4, \Lambda(X_2))$ serves the short horizons $T \le X_2$. From here on $\lambda s \le \Lambda$ in both ranges.

### An exact main term

Let $\Phi = (g(\theta_1) - g(\theta_2))(\theta_2 - \theta_1)$. By (M) and the symmetry of $\Phi$ and $G$, $`D_n(A, B) \ge \frac{1}{2}\mathrm{E}_{AA}[\Phi\,G]`$. If $x_1$ and $y_1$ are both losses, both paths pass $(1, 1)$ and $G = 0$. By symmetry again,

```math
D_n(A, B) \ge \mathrm{E}_{AA}\left[\Phi\,G;\ x_1 \text{ a loss},\ y_1 \text{ a win}\right] + \tfrac{1}{2}\mathrm{E}_{AA}\left[\Phi\,G;\ x_1, y_1 \text{ both wins}\right]. \tag{S}
```

In the first term, $`G = 1\{\sigma = n\}`$ unless there is an early return: a $j < \sigma(y)$ with $h = n - 1 - j \ge 1$ and $D_h(A + y_{1..j}, B^-) < 0$ (Step 18). With $f(\theta) = \mathrm{P}(\sigma = n \mid \theta_2 = \theta)$ let

```math
M = \mathrm{E}_{AA}\left[\Phi\,(1 - \theta_1)\,f(\theta_2)\right] = (1 - p)\,\Delta_1 - v_B\,\Delta_0 - (v_B - v_A)\,\mathrm{E}_Bf,
```

where $`\Delta_1 = \mathrm{E}_A[\theta f] - \mathrm{E}_B[\theta f]`$, $`\Delta_0 = \mathrm{E}_Af - \mathrm{E}_Bf`$ and $`v_A = \mathrm{E}_A[\theta(1 - \theta)] = \frac{p(1 - p)s}{1 + s}`$, $v_B = \frac{p(1 - p)\lambda s}{1 + \lambda s}$. Multiply out and use $`\mathrm{E}_Ag = 1`$ and $`\mathrm{E}_A[g\varphi] = \mathrm{E}_B\varphi`$.

> **Claim 2.** For $p$ small, $`M \ge c\,p\,\mu b`$ if $T \le X_2$, and $`M \ge c\,p\,\delta^b\min(1, \mu\kappa)`$ if $T \ge X_2$.

*Proof.* $f$ is a nondecreasing polynomial with $f(\theta) \le \theta$, so by (E3′)

$$\Delta_1 = p\int_0^1f'(c)\left[Q_s(1 - c) - Q_{\lambda s}(1 - c)\right]dc.$$

- *$`T \le X_2`$.* $f(\frac{1}{4}) \le \frac{1}{4}$ and $f(1 - \epsilon_0) \ge \frac{1}{2}$, as in Claim 2 of Step 18. On $\left[\frac{1}{4}, 1 - \epsilon_0\right]$ the bracket is at least $`c\,\mu b`$ by Lemma V, since $\mu b \le \Lambda$, and elsewhere it is at least $`-Cp\,\mu b`$. So $`\Delta_1 \ge c\,p\,\mu b`$.
- *$`T \ge X_2`$.* $f(1 - \kappa_0\delta) \ge c_5$ for a small constant $\kappa_0$, as in the gain of Step 19. There the bound on $`n\,\mathrm{E}(\zeta - \eta)^+`$ used (F2) for $\zeta$, whose first parameter may now be close to 0. By Hölder's inequality $`\mathrm{E}\,\zeta^{1 + b} \le (\mathrm{E}\,\zeta)^{1 - b}\left(\mathrm{E}\,\zeta^2\right)^b \le (C\kappa_0\delta)^{1 + b}`$ instead, because the parameters of $\zeta$ add up to at least $\frac{1}{\kappa_0\delta}$. A factor $\frac{1}{1 - \zeta}$ only lowers the second parameter by 1 and costs a constant of at most 2. Also $f(1 - C_3\delta) \le \frac{1}{2}c_5$ by (H1). For $x \in [\kappa_0\delta, C_3\delta]$ the bracket is at least $`c\,\delta^b\min(1, \mu\kappa)`$. It is negative only for $`c \le C\,p`$, and there $f \le e^{-cn}$ by (H1). So $`\Delta_1 \ge c\,p\,\delta^b\min(1, \mu\kappa) - C\,p^2\mu b\,e^{-cn}`$, and the last term is negligible.

*The other two terms.* Write $v_B\Delta_0 = v_B\Delta_1 + v_B(\Delta_0 - \Delta_1)$. The first part only turns the factor of $\Delta_1$ into $1 - p - v_B \ge \frac{3}{4}$. Here $`\Delta_0 - \Delta_1 = \mathrm{E}_A[\eta f] - \mathrm{E}_B[\eta f]`$, with $\eta = 1 - \theta$. By (E4′), $f \le \theta$ and (H1) it is at most $`C\,p\,\mu b`$ in absolute value, and at most $`C\,p\,\mu b\,(1 + \kappa)\,\delta`$ if $T \ge X_2$. For $\lambda \ge 4$ use $\lambda b \le 2\mu b$ here. Since $v_B \le p$, $v_B|\Delta_0 - \Delta_1|$ is at most $Cp$ times the bound claimed for $M$. The same holds for $`(v_B - v_A)\mathrm{E}_Bf \le p\,\mu s \cdot C\,p\,\delta^{\lambda b}`$, because $`\mu b\,\delta^{\mu b} \le C\min(1, \mu\kappa)`$ for $T \ge X_2$, and $\delta^{\lambda b}$ is replaced by 1 for $T \le X_2$. $\square$

### Early returns

> **Claim 3.** For every $\epsilon > 0$ and $p$ small, early returns lower the first term of (S) below $M$ by at most $\epsilon$ times the bound of Claim 2.

*Proof.* On an early return, $`\Phi G - \Phi 1\{\sigma = n\} \ge -\Phi^-G - |\Phi|`$. Where $\theta_1 < \theta_2$ and $\Phi < 0$, $\theta_1 < p$, $`\Phi^- \le \mu\,g(\theta_2)\,a\log\frac{p}{\theta_1}`$ as in (L1), and also $\Phi^- \le g(\theta_2)$. The same holds with the machines swapped.

*$`T \ge X_2`$.* By Lemma Q an early return needs $hp < X_Q$, so $j \ge h_0$, and then, as in Step 19, the mean loss rate of the record rises above a constant after $h_0$ live results. Together with a first win this has probability at most $`C\zeta\,e^{-cn}`$ for $\zeta \le \frac{1}{2}$, because it needs a loss, and at most $\min(\theta_2, e^{-cn})$ for $\zeta > \frac{1}{2}$. With $G \le n$, the last two parts of (E4′) and the density near $\theta_2 = 0$, the total is at most $`C\,n^2\,p\,\mu b\,e^{-cn}`$, which is small against $`p\,\delta^b\min(1, \mu\kappa)`$, since $n = T/p$ and $\delta^b \ge T^{-1/9}$.

*$`T \le X_2`$.* By Lemma N′ an early return needs $hp < \varepsilon_1$. By Lemma K, $D_h(A + y_{1..j}, B^-) < 0$ needs a mean of $A + y_{1..j}$ of at most $\lambda a(1 + h) \le \lambda s(p + \varepsilon_1)$. By (E3′) and the argument for (L) in Step 18, a record that starts with a win and whose mean falls to $\bar m \le \frac{1}{4}$ or below has weight $`\mathrm{E}_{X_t}[1 + L(\theta_2);\ \cdot\ ] \le C\,pt\,\bar m`$, for $t = s$ and $t = \lambda s$. A record $y$ with a win has a mean under $B + y$ of at most $1 + \lambda a$ times its mean under $A + y$. So with $\varepsilon_2 = p + \varepsilon_1$ early returns have weight at most $`C\,ps\,\varepsilon_2`$ under $A$ and $`C\,p\lambda s\,\varepsilon_2`$ under $B$. By (E4′) the part with $|\Phi|$ is at most $`C\,p\,\mu b\,\varepsilon_2`$, for $\lambda \le 4$ and for $\lambda \ge 4$. For the part with $\Phi^-G$:

- *$`\theta_2 < p`$, $`\theta_2 < \theta_1`$.* $G \le n$, and $`\mathrm{E}_A\left[a\log\frac{p}{\theta_2}\,\theta_2;\ \theta_2 < p\right] \le C\,a^2p`$. This gives at most $`C\mu\,a^2p\,n \le C\,X_2\,\mu\,p^2s^2`$.
- *$`\theta_1 < p`$, $`\theta_1 < \theta_2`$, and machine 1 wins again.* This has probability at most $n\theta_1$ given $\theta_1$, and $G \le n$. The part is at most $`C\mu\,n^2 \cdot a^2p \cdot C\,p\lambda s\,\varepsilon_2 \le C\,\mu\,p\,s^2\varepsilon_2`$.
- *$`\theta_1 < p`$, $`\theta_1 < \theta_2`$, and machine 1 only loses.* As in Step 18, $G \ge q + 1$ needs a record of machine 2 with mean at most $\bar m_q = C\left(\frac{\lambda a}{q} + \frac{\lambda s}{q^2}\right)$. Since $`\mathrm{E}_A\left[a\log\frac{p}{\theta_1};\ \theta_1 < p\right] \le C`$, and $\Phi^- \le g(\theta_2)$, the part is at most $`C\min(1, \mu)\,p\lambda s\left[(Q + 1)\varepsilon_2 + p\log n + \frac{1}{Q}\right]`$ for each $Q$ large enough that $\bar m_q \le \frac{1}{4}$ for $q > Q$.

Here $\min(1, \mu)\lambda s \le C\mu b$. Choose $Q$ large, then $\varepsilon_1$ small, then $p$ small. $\square$

### Both machines start with a win

> **Claim 4.** For every $\epsilon > 0$ and $p$ small, the second term of (S) is at least $-\epsilon$ times the bound of Claim 2.

*Proof.* By symmetry its negative part is at most $`\Lambda_W = \mu\,\mathrm{E}_{AB}\left[a\log\frac{p}{\theta_1}\,G;\ \theta_1 < p,\ \theta_1 < \theta_2,\ x_1, y_1 \text{ wins}\right]`$. The weight of machine 1 is $`\mathrm{E}_A\left[a\log\frac{p}{\theta_1}\,\theta_1^w;\ \theta_1 < p\right] \le C\,a^2p^w`$ for $w \ge 1$.

*$`T \le p^{-1/2}`$.* $G \le n$ gives $`\Lambda_W \le C\mu\,a^2p\,n = C\mu\,p^2s^2\,T`$. The bound of Claim 2 is at least $`c\,p\,\mu b\max(1, T)^{-1/9}`$, so the ratio is at most $`C\,p\max(1, T)^{10/9} \le C\,p^{4/9}`$.

*$`T \ge p^{-1/2}`$.* This is the proof of (W) in Step 19 for long and middle horizons, with the following changes. The long horizons are $T \ge p^{-C_0}$, and in the middle range $p = \delta^\omega$. Lemma H gives a chance of at least $`c\,p\,\delta^b`$, and $`p\,\delta^b \ge T^{-4}`$ and $n \le T^4$ hold as before. (E1′) replaces (F1) for $A$, with the factor $p$ in place of $a$. Step 19 had $\lambda \le 4$, and here only $\lambda b \le 4$. So the condition $`(3 + 4b)\,\varepsilon < \frac{1}{1 + b}`$ becomes $7\varepsilon < \frac{8}{9}$, $T^{-6a}$ becomes $T^{-Cp}$, the mean loss rates of $S$ and $S'$ differ by a factor of at most 5, and (F2) is used with $k \le 6$ and first parameters of at least 1. $\varepsilon_9$ is chosen so that $p/\theta^\circ \le p^{1/2}$, and the case $l = l'$ uses $\mu a \le 1$. Part (i) of the middle range is not needed, since $y_1$ is a win. A live record without a loss beats a stopped one by Lemma W, so in part (ii) $l \ge 1$ and the first parameters are at least 1. The exceptional events cost at most $`C\mu\,a^2p\,n^{-5}`$, because the weight of machine 1 stays in front. The case $\sigma > n - f$ of the long horizons costs at most $`C\mu\,a^2p \cdot p\,\delta^{\lambda b}`$. Both are small against $`p\,\delta^b\min(1, \mu\kappa)`$.

In part (iii) compare again string by string. The loss of a string with $w \ge 1$ wins is at most $`\mu\,g(\theta_2) \cdot C\,a^2p^w`$. For $\theta_1 \in [\theta^\circ/2, \theta^\circ]$,
```math
L(\theta_2) - L(\theta_1) \ge b\,\varepsilon_3\log T - a\log\frac{2}{\theta^\circ} - 2b\,\theta^\circ \ge \tfrac{1}{2}\varepsilon_3\,b\log T,
```
because $a \le 2pb$. So the gain of the string is at least $`\mu\,g(\theta_2) \cdot c\,\varepsilon_3\,b\log T \cdot a\,(\theta^\circ/2)^w`$, and the ratio of loss to gain is at most $`\frac{C\,p}{\varepsilon_3\log T}\left(\frac{2p}{\theta^\circ}\right)^w < 1`$. These gains belong to the second term of (S), so nothing is counted twice. $\square$

### Conclusion

By (S) and Claims 2, 3 and 4 with $\epsilon = \frac{1}{4}$, $D_n(A, B)$ is at least half of the bound of Claim 2, which is positive for $\mu > 0$. This contradicts $D_n(A, B) \le 0$ and proves the proposition with $`s_* = \frac{1}{8}`$. The constants are fixed in this order: $\epsilon$, then with $\Lambda = 4$ the constants $C_3$, $\kappa_0$, $c_5$, $X_Q$ and $X_2$, then $\Lambda(X_2)$, $\epsilon_0$ and the other constants for short horizons, $Q$, $\varepsilon_1$, and $`p_*`$ last. The constants of Claim 4 depend only on $\Lambda = 4$ and on each other, and come before $`p_*`$ in the order of Step 19: $\varepsilon$, $C_0$, $`l_*`$, $C_8$, $C_7$, $C_9$, $\varepsilon_3$, $`l_{**}`$, $\varepsilon_9$, $`w_*`$. Here $b$ has no lower bound, so $`K \le h/2`$ in part (ii) rests on $`C_8\varepsilon_3 < \frac{1}{C_0}`$ and on $`\frac{1}{p} \ge T^{1/C_0}`$. $\square$

**Why no factor of $`s_1`$ is lost.** With $s_1$ and $s_2$ near 0 the first pull of either machine nearly settles what it is: win once, and that machine is near-perfect. At short horizons $D_n$ is then only of order $`p\,(s_2 - s_1)`$, while a crude bound on the errors is of order $p$. The exact form of $M$ supplies the factor: $\Delta_1$ compares one probability under two priors, and at short horizons those differ by a relative amount of order $s_2 - s_1$.

**What is left.** One $N(S)$ now serves every machine 1 prior with $s_1 \le S$. The only edge where no single $N$ is known is $s_1$ very large with $b_1$ not small. For $s_1 \ge s_0$ and means between the small ones of Step 19 and those near 1 of Step 16, the horizons from 12 up to $N$ stay open, apart from the cases of Steps 10 and 15.

**Checks.** `mirror_check` in [`invariants.py`](invariants.py) confirms (S), the rule for $G$ and the formula for $M$ in exact rational arithmetic at 60 random pairs of priors with $n \le 4$ and $s_1 \ge 0.3$. Of eight planted errors, seven made it fail, and the eighth changes nothing. The rest are one-off float runs. $`D_n/(p\,\mu b)`$ stayed between 0.22 and 4.14 on a grid with $n = 2$, 3, 10, 30 and 60 and with $p$ and $s_1$ down to $10^{-4}$ ($p$ down to 0.02 at $n = 60$). In about 285,000 random cases with $p$ and $s_1$ down to $10^{-6}$, the ratio of the two sides in the second claim of Lemma V stayed above 0.26 with $C' = 1$ and $\Lambda = 4$ or 20; a few cases that overflowed were skipped. Among 6.4 million live records with $n \le 90$, $np \le 11$ and $s_2 \le 12$ none broke the conclusion of Lemma Q or Lemma N′. These runs do not reach the horizons the proof needs, so they agree with the theorem and are not part of the proof.

## Step 21. Machine 2 with much more data: an explicit bound

Steps 14 and 16 to 20 give no usable constants. This step and the next have explicit ones and put no condition on $A$, but they need machine 2 to have many times the data of machine 1.

> **Theorem.** Let $q \le p$, $n \ge 2$ and
> ```math
> s_2 \ge \frac{45\,(s_1 + 1)\log n}{\left(p(1 - p)\right)^2}.
> ```
> Then $D_n(A, B) \ge 0$, with strict inequality for $n \ge 11$.

Step 10 needs $s_2 \ge s_1 + n - 6$, which grows with $n$ and not with $\log n$. The constant 45 is far from sharp, so this bound is the weaker one until $n$ is large: at $p = \frac{1}{2}$ it wins from about $n = 13{,}700$ on for $s_1 = 1$, and from about $n = 90{,}000$ on for $s_1 = 10$.

```mermaid
flowchart LR
    J["Lemma J<br/>machine 1<br/>against a known<br/>rate c > p"] --> E["Exchange lemma<br/>for each record<br/>of machine 2"]
    T["Tail bound<br/>mean of<br/>machine 2 is<br/>rarely above c"] --> E
    E --> S21["Step 21<br/>horizon n, if s2 ≥<br/>C(p) (s1 + 1)<br/>× log n"]
    S21 --> S22["Step 22<br/>every n, if s2 ≥<br/>C(p) (s1 + 1)<br/>× log(s1 + 2)"]
    E --> S22
```

**Reduction and notation.** The condition gives $s_2 > s_1$, so Step 9 covers $n \le 10$. Let $n \ge 11$. By the reduction of Step 5 we may assume $q = p$, since it raises machine 2's mean to $p$ without raising $D_n$ or changing $s_2$. Write $s = s_1$ and $P = p(1 - p)$. Let $m_k$ be machine 1's mean after its first $k$ results. It is a martingale.

### Machine 1 against a known rate

For a rate $c$ let $w_m(c)$ be the largest value of $\mathrm{E}[T(\theta_1 - c)]$ over stopping times $0 \le T \le m$ of machine 1's results.

> **Lemma J.** Let $p \le c < 1$, $1 \le h < n - 1$, $\vartheta = \frac{n - 1 - h}{h}$ and $Y = (m_h - c)^+$. If $`\vartheta\,\mathrm{E}\,Y > c - p`$, there is a stopping time $T$ with $1 \le T \le n$ and
> ```math
> \mathrm{E}[T(\theta_1 - c)] \ge w_{n - 1}(c) + g_0, \qquad g_0 = \frac{\vartheta\,\mathrm{E}\,Y - (c - p)}{1 + \vartheta}.
> ```

*Proof.* Let $`T^*`$ be the best stopping time for $w_{n - 1}(c)$ that goes on whenever this is at least as good as stopping. It goes on after $k < n - 1$ results if $m_k \ge c$. Let $`a = \mathrm{E}[Y;\ T^* < h]`$.

*The plan.* From time $k < h$ you can pull until time $h$ and then make the other $n - 1 - h$ pulls only if $m_h \ge c$. This is worth $`(h - k)(m_k - c) + (n - 1 - h)\,\mathrm{E}[Y \mid x_{1..k}]`$ more than stopping at $k$. At $k = 0$ that is $`h\left(\vartheta\,\mathrm{E}\,Y - (c - p)\right) > 0`$, so $`T^* \ge 1`$. On $`T^* = k`$ it is negative, so

```math
\mathrm{E}[c - m_{T^*};\ T^* < h] \ge \vartheta a. \tag{1}
```

*The last pull.* Let $`T = T^*`$ if $`T^* < n - 1`$. If $`T^* = n - 1`$, let $T = n$ if $m_{n - 1} \ge c$ and $T = n - 1$ if not. Then $\mathrm{E}[T(\theta_1 - c)] = w_{n - 1}(c) + g$ with $`g = \mathrm{E}[(m_{n - 1} - c)^+;\ T^* = n - 1]`$. There are two lower bounds for $g$, both by optional stopping, since $`m_{T^*} < c`$ whenever $`T^* < n - 1`$.

- From the start: $`g \ge \mathrm{E}[m_{n - 1} - c;\ T^* = n - 1] = p - c + \mathrm{E}[c - m_{T^*};\ T^* < n - 1] \ge \vartheta a - (c - p)`$ by (1).
- From time $h$, if $`T^* \ge h`$ and $m_h \ge c$: $`g \ge \mathrm{E}[Y;\ T^* \ge h] = \mathrm{E}\,Y - a`$.

Add the first and $\vartheta$ times the second: $`(1 + \vartheta)\,g \ge \vartheta\,\mathrm{E}\,Y - (c - p)`$. $\square$

### From a known rate to machine 2

Let $M$ be machine 2's mean after its first $n$ results $y_{1..n}$. In the setting of Lemma J, for every $B$ with $q = p$,

```math
D_n(A, B) \ge g_0 - n\,\mathrm{E}(M - c)^+. \tag{2}
```

*Proof.* Take $T$ from Lemma J, and let $\pi$ be a best strategy among those that pull machine 2 first, with $N$ its number of machine 1 pulls. (E1) gives $D_n(A, B) \ge \mathrm{E}\left[(T - N)^+(\theta_1 - \theta_2)\right]$. $(T - N)^+$ depends only on $y_{1..n}$ and on machine 1's results, so $\theta_2$ can be replaced by $M$. Fix $y_{1..n}$. Then $T \wedge N$ is a stopping time of machine 1's results, because $y_{1..n}$ and $x_{1..k}$ determine whether $\pi$ pulls machine 1 again after $k$ pulls of it. Also $N \le n - 1$. So $\mathrm{E}\left[(T \wedge N)(\theta_1 - c)\right] \le w_{n - 1}(c)$. Since $(T - N)^+ = T - T \wedge N$, $\mathrm{E}\left[(T - N)^+(\theta_1 - c) \mid y_{1..n}\right] \ge g_0$. Replacing $c$ by $M$ costs at most $n(M - c)^+$. $\square$

### Proof of the theorem

Let $h = \lfloor n/2\rfloor$, so $\frac{5}{6} \le \vartheta \le 1$, and

```math
\rho^2 = \mathrm{Var}(m_h) = \frac{P\,h}{(s + 1)(s + h)}, \qquad x = \tfrac{1}{9}\sqrt{P}\,\rho, \qquad c = p + x.
```

Since $\rho^2 \le P$, $x \le \frac{P}{9} < 1 - p$ and $c < 1$.

*The size of $`\mathrm{E}\,Y`$.* Let $K$ be the kurtosis $\mathrm{E}(m_h - p)^4/\rho^4$. By Hölder's inequality $\mathrm{E}|m_h - p| \ge \rho/\sqrt{K}$, so $`\mathrm{E}\,Y \ge \frac{1}{2}\mathrm{E}|m_h - p| - x \ge \frac{\rho}{2\sqrt{K}} - x`$. The number of wins in $h$ pulls has a Beta-binomial distribution, whose kurtosis is $K = \frac{\alpha}{P} + \beta$ with

$$\alpha = \frac{(s + 1)(s^2 - s + 6hs + 6h^2)}{h(s + 2)(s + 3)(s + h)}, \qquad \beta = \frac{3(s + 1)\left(s^2(h - 2) + sh^2 - 6sh - 6h^2\right)}{h(s + 2)(s + 3)(s + h)}.$$

Multiplying out,
```math
4\alpha + \beta = \frac{(s + 1)\left(3h(s + h) - 2s\right)}{h(s + 3)(s + h)} \le 3 \qquad\text{and}\qquad \alpha - 1 = \frac{(h - 1)\,s(1 - s)(s + h + 1)}{h(s + 2)(s + 3)(s + h)} \le \frac{1}{24}.
```
For the second bound, $(h - 1)(s + h + 1) \le h(s + h)$, and $s(1 - s) \le \frac{1}{4}$. Since $\frac{1}{P} \ge 4$, $K = \alpha\left(\frac{1}{P} - 4\right) + 4\alpha + \beta \le \frac{25}{24}\left(\frac{1}{P} - 4\right) + 3 \le \frac{25}{24P}$. Hence $`\frac{\rho}{2\sqrt{K}} \ge 0.489\sqrt{P}\,\rho \ge 4.4\,x`$ and $`\mathrm{E}\,Y \ge 3.4\,x`$. So $`\vartheta\,\mathrm{E}\,Y > x`$ and $`g_0 \ge \frac{3.4\,\vartheta - 1}{1 + \vartheta}\,x \ge x`$, because $`3.4\,\vartheta - 1 \ge 1 + \vartheta`$ for $\vartheta \ge \frac{5}{6}$.

*How far machine 2's mean moves.* $M - p$ is a sum of $n$ martingale differences, and given the past the $`j`$-th one lies in an interval of length $\frac{1}{s_2 + j}$. By the Hoeffding and Azuma inequality $\mathrm{P}(M - p \ge u) \le e^{-2u^2/V}$ with $V = \sum_{j = 1}^n\frac{1}{(s_2 + j)^2} \le \frac{1}{s_2} - \frac{1}{s_2 + n} = \frac{n}{s_2(s_2 + n)}$. So

```math
n\,\mathrm{E}(M - c)^+ \le n\int_x^\infty e^{-2u^2/V}du \le \frac{nV}{4x}\,e^{-2x^2/V} = x \cdot \frac{n\,e^{-y}}{2y}, \qquad y = \frac{2x^2}{V}. \tag{3}
```

*The condition.* $y \ge \frac{2P^2}{81} \cdot \frac{h}{n} \cdot \frac{s_2}{s + 1} \cdot \frac{s_2 + n}{s + h}$. Here $\frac{h}{n} \ge \frac{5}{11}$, and $\frac{s_2 + n}{s + h} \ge 2$ because $s_2 \ge 2s$ and $n \ge 2h$. So $y \ge \frac{20P^2s_2}{891(s + 1)} \ge \frac{P^2s_2}{45(s + 1)} \ge \log n$. Since $2\log 11 > 4$, (3) is at most $\frac{x}{4}$, and (2) gives $D_n(A, B) \ge \frac{3}{4}x > 0$. $\square$

**Why it works.** After some pulls machine 1 may look better than the rate $c$, and that chance is worth at least $\sqrt{P}/9$ standard deviations of its mean after $n/2$ pulls. Machine 2's mean moves on a scale that is smaller by about $\sqrt{(s_1 + 1)/(s_2 + 1)}$. The $\log n$ pays for the factor $n$ in (2), the largest number of pulls that a wrong mean of machine 2 can cost.

**Checks.** `known_rate_check` in [`invariants.py`](invariants.py) tests the variance and kurtosis formulas, the kurtosis bound, Lemma J and (2) in exact rational arithmetic at 200 random cases with $n \le 12$. The bound in (2) was positive in 166 of them. Eight of ten planted errors made it fail. The other two only weaken (2) within its slack.

## Step 22. Every horizon, if machine 2 has enough data

Step 21 loses a factor $\log n$ because it compares machine 1 with a rate $c$ close to $p$. At long horizons machine 1 is worth testing even against a much higher rate, which machine 2 is far less likely to reach.

> **Theorem.** Let $q \le p$, $P = p(1 - p)$ and
> ```math
> s_2 \ge \frac{1440\,(s_1 + 1)}{P^2(1 - p)}\,\log\frac{s_1 + 2}{P}.
> ```
> Then $D_n(A, B) \ge 0$ at every horizon $n$, with strict inequality for $n \ge 11$.

So for each machine 1 prior, Berry's conjecture holds at every horizon for every machine 2 prior beyond an explicit amount of data. Steps 4, 10 and 14 already give such an amount, $s_1 + N(A) - 6$, but no value for it. The amount here grows like $s_1\log s_1$ at a fixed mean. It is large: about 229,000 at $p = \frac{1}{2}$ and $s_1 = 1$. There this step goes beyond Step 21 only for $n > 10^{69}$, so at horizons you can compute, Step 21 and the exact bound behind (2) say more.

> **Proposition.** Let $q = p$, $n \ge 11$, $S = \max(s_1, 1)$, $c > p$ and $v > 0$ with $c + 2v < 1$, and let $\mathrm{kl}(r) = p\log\frac{p}{r} + (1 - p)\log\frac{1 - p}{1 - r}$. If
> ```math
> n\,P\,v^3 \ge 12\,S\,e^{S\,\mathrm{kl}(c + 2v)} \qquad\text{and}\qquad s_2\,\mathrm{kl}(c) \ge 2\log n,
> ```
> then $D_n(A, B) > 0$.

$\mathrm{kl}(r)$ is the relative entropy between win rates $p$ and $r$. It is 0 at $r = p$ and rises on $(p, 1)$.

### Two tail bounds

> **Lemma Y.** For $\theta_2 \sim B$ with mean $p$ and $c > p$, $\mathrm{P}(\theta_2 \ge c) \le e^{-s_2\mathrm{kl}(c)}$.

*Proof.* Write $\theta_2 = \frac{G_1}{G_1 + G_2}$ with independent Gamma variables of shapes $ps_2$ and $(1 - p)s_2$ and scale 1. Then $\theta_2 \ge c$ means $(1 - c)G_1 - cG_2 \ge 0$. For $t = \frac{c - p}{c(1 - c)}$, Markov's inequality gives $`\mathrm{P}(\theta_2 \ge c) \le \mathrm{E}\,e^{t((1 - c)G_1 - cG_2)} = (1 - t(1 - c))^{-ps_2}(1 + tc)^{-(1 - p)s_2}`$. Here $1 - t(1 - c) = \frac{p}{c}$ and $1 + tc = \frac{1 - p}{1 - c}$. $\square$

> **Lemma Z.** With $c$, $v$ and $S$ as in the proposition and $h = \lceil 2S/v\rceil$, $`\mathrm{E}(m_h - c)^+ \ge P\,v^2\,e^{-S\,\mathrm{kl}(c + 2v)}`$.

*Proof.* *It is enough to treat $`s \ge 1`$.* Let $w$ be the number of wins in $h$ pulls. Then $(m_h - c)^+ = \left(\frac{w - ph}{s + h} - (c - p)\right)^+$. For a convex function $\phi$ of $w$, $\mathrm{E}[\phi(w) \mid \theta_1]$ is a convex function of $\theta_1$. Beta distributions with a common mean are less spread out in the convex order as their data grow: by part (ii) of the proof of Lemma T (Step 13) the ratio of their tails crosses 1 once, and the tails have equal integrals. So raising $s$ to $S$ lowers the expectation of a convex function of $w$, and since $c \ge p$ the smaller factor $\frac{1}{S + h}$ lowers it further. Now let $s = S \ge 1$.

*The density.* The density of $\theta_1$ is $`\frac{1}{Z(S)} \cdot \frac{e^{-S\,\mathrm{kl}(\theta)}}{\theta(1 - \theta)}`$ with $`Z(S) = \int_0^1\frac{e^{-S\,\mathrm{kl}(\theta)}}{\theta(1 - \theta)}d\theta`$. $Z$ falls as $S$ grows, and $`Z(1) = \frac{\Gamma(p)\,\Gamma(1 - p)}{p^p(1 - p)^{1 - p}} \le \frac{2}{P}`$, because $`\Gamma(1 + p)\,\Gamma(2 - p) \le 1`$ and the entropy of a win rate is at most $\log 2$. As $\theta(1 - \theta) \le \frac{1}{4}$ and $\mathrm{kl}$ rises, $`\mathrm{P}(c + v \le \theta_1 \le c + 2v) \ge 2P\,v\,e^{-S\,\mathrm{kl}(c + 2v)}`$.

*The mean.* Given $\theta_1 \ge c + v$, $m_h$ has mean $\theta_1 - \frac{S}{S + h}(\theta_1 - p) \ge c + v - \frac{v}{2}$. By Jensen's inequality $\mathrm{E}\left[(m_h - c)^+ \mid \theta_1\right] \ge \frac{v}{2}$. Multiply the two. $\square$

*Proof of the proposition.* Use (2) with $h = \lceil 2S/v\rceil \le \frac{3S}{v}$. The first condition and Lemma Z give $`\mathrm{E}\,Y \ge P\,v^2\,e^{-S\,\mathrm{kl}(c + 2v)} \ge \frac{12S}{nv}`$. It also gives $h \le \frac{1}{4}nPv^2 \le \frac{n}{64}$, since $P \le \frac{1}{4}$ and $v \le \frac{1}{2}$. So $`\vartheta \ge 0.89\,\frac{n}{h} \ge 50`$ and $`\vartheta\,\mathrm{E}\,Y \ge 0.89 \cdot \frac{nv}{3S} \cdot \frac{12S}{nv} > 3`$. As $c - p < 1$, $`g_0 \ge \frac{\vartheta\,\mathrm{E}\,Y}{2(1 + \vartheta)} \ge 0.49\,\mathrm{E}\,Y \ge \frac{5}{n}`$. By Jensen's inequality and Lemma Y, $`n\,\mathrm{E}(M - c)^+ \le n\,\mathrm{E}(\theta_2 - c)^+ \le n\,e^{-s_2\mathrm{kl}(c)} \le \frac{1}{n}`$. So $D_n(A, B) \ge \frac{4}{n}$. $\square$

### Proof of the theorem

As in Step 21 let $n \ge 11$ and $q = p$. Let $S = \max(s_1, 1)$.

**Horizons below $`\max(S^4, P^{-32})`$.** There $\log n \le \max\left(4\log S,\ 32\log\frac{1}{P}\right) \le 32\log\frac{s_1 + 2}{P}$, so Step 21 needs at most $s_2 \ge \frac{1440(s_1 + 1)}{P^2}\log\frac{s_1 + 2}{P}$.

**Horizons $`n \ge \max(S^4, P^{-32})`$.** We show that $`s_2 \ge \frac{400\,S}{P(1 - p)^2}`$ is enough. The condition of the theorem implies it, since $S \le s_1 + 1$, $P(1 - p)^2 \ge P^2(1 - p)$ and the logarithm is above 2. There are two ranges for $c$.

*Moderate horizons, $`\log n \le \frac{25S}{1 - p}`$.* Let $c = p + u$ and $v = \frac{u}{2}$ with $`u^2 = \frac{P(1 - p)^2\log n}{400\,S}`$. Then $16u^2 \le P(1 - p) \le (1 - p)^2$, so $4u \le 1 - p$.

- Second condition: $\mathrm{kl}(p + u) \ge 2u^2$ by Pinsker's inequality, so $`s_2\mathrm{kl}(c) \ge \frac{800\,S\,u^2}{P(1 - p)^2} = 2\log n`$.
- First condition: $\mathrm{kl}(r) \le \frac{(r - p)^2}{r(1 - r)}$, by Jensen's inequality for the logarithm. At $r = p + 2u$, $r(1 - r) \ge \frac{P}{2}$, so $`S\,\mathrm{kl}(c + 2v) \le \frac{8Su^2}{P} \le \frac{\log n}{50}`$. With $`v^3 = \frac{u^3}{8} = \frac{P^{3/2}(1 - p)^3(\log n)^{3/2}}{64000\,S^{3/2}}`$, $1 - p \ge P$ and $S^{5/2} \le n^{5/8}$, the condition follows from $`n^{0.355}(\log n)^{3/2} \ge 768000\,P^{-11/2}`$. Since $\log n \ge 32\log 4 > 44$, $(\log n)^{3/2} > 290$, and $`n^{0.355} \ge P^{-11.36} \ge P^{-11/2} \cdot 4^{5.86} > 3300\,P^{-11/2}`$. The product exceeds $`768000\,P^{-11/2}`$.

*Very long horizons, $`\log n > \frac{25S}{1 - p}`$.* Let $c = 1 - \delta$ and $v = \frac{\delta}{4}$ with $\log\frac{1}{\delta} = \Delta = \frac{\log n}{12S} - \log 2$. Then $(1 - p)\Delta \ge \frac{25}{12} - \log 2 > 2\log 2$. Since $e^{-\Delta} < \frac{1}{\Delta}$, $\delta < 1 - p$, so $c > p$.

- Second condition: $\mathrm{kl}(1 - \delta) \ge (1 - p)\Delta - \log 2 \ge \frac{1}{2}(1 - p)\Delta$, by the entropy bound again. Also $\Delta \ge \frac{2}{3} \cdot \frac{\log n}{12S}$, because $\log 2 \le \frac{1}{3} \cdot \frac{25}{12}$. So $`s_2\mathrm{kl}(c) \ge s_2\,\frac{(1 - p)\log n}{36S} \ge 2\log n`$, because $s_2 \ge \frac{400S}{P(1 - p)^2} \ge \frac{72S}{1 - p}$.
- First condition: $\mathrm{kl}\left(1 - \frac{\delta}{2}\right) \le (1 - p)\log\frac{2}{\delta} = (1 - p)\frac{\log n}{12S}$, since $p < 1 - \frac{\delta}{2}$. So $`e^{S\,\mathrm{kl}(c + 2v)} \le n^{1/12}`$. With $v^3 = \frac{\delta^3}{64} = \frac{1}{8}n^{-1/(4S)} \ge \frac{1}{8}n^{-1/4}$ and $S \le n^{1/4}$, the condition follows from $n^{5/12} \ge \frac{96}{P}$, which holds for $n \ge P^{-32}$.

In both ranges the proposition gives $D_n(A, B) > 0$. $\square$

**Why it works.** At a long horizon you can afford to test machine 1 even if it has only a small chance of beating the rate $c$. For $s_1 \ge 1$ that chance is about $e^{-s_1\mathrm{kl}(c)}$, and the chance that machine 2 beats $c$ is at most $e^{-s_2\mathrm{kl}(c)}$. If $s_2$ is a large multiple of $\max(s_1, 1)$, with a factor that depends on $p$, one choice of $c$ makes the first chance worth taking and keeps the second one below $1/n^2$. Machine 2 can then cost you at most $1/n$, against a gain of at least $5/n$.

**Checks.** [`long_horizons/data_ratio.py`](long_horizons/data_ratio.py) tests Lemmas Z and Y and both conditions of the proposition in floating point ([`results/data-ratio.txt`](results/data-ratio.txt)). In 5,000 random cases the left side of Lemma Z was at least 19 times the right side, and in 400,000 cases the probability in Lemma Y stayed below its bound. In 2.5 million cases with $s_1$ up to $10^{12}$ both conditions held, and the second holds with almost no room at moderate horizons, as the proof has it. No run reaches the horizons where this step goes beyond Step 21.

**What is left.** For each $A$, the open cases have $12 \le n < N(A)$ and $s_1 < s_2 < s_1 + n - 6$, with $s_2$ below the bounds of Steps 21 and 22. For $n \ge \max(S^4, P^{-32})$ a multiple of $\max(s_1, 1)$ is enough. The logarithm in the theorem comes from using Step 21 below that horizon.

## Step 23. One computation settles a whole ray

The constants of Steps 21 and 22 are crude. For one machine 1 and one horizon you can compute the bound behind (2), and a single number then settles every larger $s_2$.

> **Lemma I.** Let $T$ be a stopping time of machine 1's results with $1 \le T \le n$. For $M \in [0, 1]$ let $\Phi(M)$ be the least value of $\mathrm{E}\left[(T - N)^+(\theta_1 - M)\right]$ over stopping times $0 \le N \le n - 1$ of machine 1's results. For $q = p$ let $M$ be machine 2's mean after its first $n$ results. Then
> ```math
> D_n(A, B) \ge \mathrm{E}\,\Phi(M),
> ```
> and the right side does not fall as $s_2$ grows at the fixed mean $p$. So if it is positive at $`s_2 = s_*`$, then $D_n(A, B) > 0$ for every $B$ with $q \le p$ and $`s_2 \ge s_*`$.

*Proof.* The argument of (2), which works for any such $T$, gives the first claim: for fixed $y_{1..n}$ the number $N$ of machine 1 pulls acts as a stopping time of at most $n - 1$, and $\theta_2$ can be replaced by $M$. $\Phi$ is a minimum of linear functions of $M$, so it is concave. $M - p = \frac{w - pn}{s_2 + n}$, where $w$ is the number of wins in $n$ pulls. As in Lemma Z, $w$ is less spread out in the convex order as $s_2$ grows, and the factor $\frac{1}{s_2 + n}$ shrinks. So the mean of a concave function of $M$ cannot fall. For $q < p$ use the reduction of Step 5, and compute the bound at $\mathrm{Beta}(ps_2, (1 - p)s_2)$. $\square$

*How to compute it.* Work back from $k = n - 1$. While $T$ goes on after $k$ results, let $R_k$ be the mean of the $\theta_1 - M$ that $T$ still collects. The value is $\Phi_{n - 1} = R_{n - 1}$ and $`\Phi_k = \min\left(R_k,\ \mathrm{E}\,\Phi_{k + 1}\right)`$, with 0 once $T$ has stopped, and $\Phi(M) = \Phi_0$. This takes about $n^2$ steps for each $M$. For $T$ take the best rule against a known rate $c$, with a forced first pull, and try many values of $c$.

[`long_horizons/rays.py`](long_horizons/rays.py) does this in floating point ([`results/rays.txt`](results/rays.txt)). Each entry is a value of $s_2/s_1$, rounded up, from which every machine 2 prior with $q \le p$ is settled at that horizon.

| $p$ | $s_1$ | $n = 11$ | $n = 30$ | $n = 85$ | $n = 230$ | $n = 640$ |
|---|---|---|---|---|---|---|
| 0.2 | 0.1 | 1.33 | 1.29 | 1.28 | 1.26 | 1.25 |
| 0.2 | 1 | 1.48 | 1.45 | 1.35 | 1.28 | 1.22 |
| 0.2 | 10 | 1.96 | 2.18 | 2.15 | 1.96 | 1.71 |
| 0.2 | 100 | 2.16 | 2.57 | 2.98 | 3.25 | 3.26 |
| 0.5 | 0.1 | 1.46 | 1.57 | 1.62 | 1.65 | 1.65 |
| 0.5 | 1 | 1.53 | 1.59 | 1.56 | 1.50 | 1.44 |
| 0.5 | 10 | 1.90 | 2.13 | 2.18 | 2.05 | 1.79 |
| 0.5 | 100 | 1.97 | 2.44 | 2.88 | 3.19 | 3.31 |
| 0.8 | 0.1 | 2.21 | 2.51 | 2.74 | 2.89 | 3.01 |
| 0.8 | 1 | 2.11 | 2.27 | 2.31 | 2.33 | 2.25 |
| 0.8 | 10 | 1.82 | 2.24 | 2.39 | 2.37 | 2.11 |
| 0.8 | 100 | 1.88 | 2.34 | 2.80 | 3.16 | 3.54 |

![Data ratio from which the conjecture is settled, for a mean of one half](figures/rays.png)

For these 12 priors and at these horizons, the open cases have machine 2 with less than about 3.5 times the data of machine 1. Other priors can need more: at $n = 230$ the ratio is about 5.5 for $p = 0.98$ and $s_1 = 0.01$. Earlier steps do better in places. Step 10 settles $s_2/s_1 \ge 1 + \frac{n - 6}{s_1}$, which is 1.05 at $s_1 = 100$ and $n = 11$, and Step 15 settles $p = 0.8$, $n = 11$ for every machine 2 prior. At $s_1 = 100$ the entries for $p = 0.5$ and $0.8$ still rise slowly with $n$. A rough scaling argument, not a proof, suggests growth like $\sqrt{\log n}$ while $n \le s_1$. $\Phi$ lets $N$ depend on machine 2's final mean, which no strategy knows in advance. If $M < c$, $N$ can wait until the last pull, so the bound keeps a gain of about one pull. If $M > c$, it can lose up to $n$ pulls.

**What it leaves.** This is a computation for one prior and one horizon at a time, in floating point, and not a theorem about all of them. It says nothing about $s_2$ close to $s_1$, where $D_n$ goes to 0 and the bound was negative in each run with $n \ge 11$.

**Checks.** `ray_check` in [`invariants.py`](invariants.py) computes the bound in exact rational arithmetic at 60 random priors with $n \le 9$ and compares it with $D_n$ at three growing values of $s_2$. It never exceeded $D_n$ and never fell. A second exact test compared the recursion for $\Phi$ with all rules $N$ at $n = 2, 3, 4$ in 8,068 cases and found no difference. Of 10 planted code errors, 6 caused failures and the other 4 only weakened the bound, which changed the count of positive cases. In a one-off float run with 150 random priors, $n < 25$ and five ratios each, it never exceeded $D_n$ either, and it was positive in 400 of 750 cases, with a median of 0.73 of $D_n$ there.

## Step 24. Enough data on machine 1 for the horizon

Lemma F reduces the conjecture to bad-branch conditions (Step 7). Step 9 settles them box by box for $n \le 11$, mostly with Berry's criterion. This step uses the same criterion by hand and settles them all, for every machine 2, whenever machine 1 has enough data for the number of pulls left. The bounds are explicit.

> **Theorem.** Let $A$ have mean $p$, and let $q \le p$ and $s_2 \ge s_1$. Then $D_n(A, B) \ge 0$ if
> ```math
> 4(1 - p)(n - 2)^3 \le 27\,s_2. \tag{U}
> ```
> It also holds under the following condition. For $t > 0$ let $`\{t\}^* = t - \lceil t\rceil + 1 \in (0, 1]`$, and put $N = n - (s_2 - s_1)$.
> ```math
> (1 - p)(N - 2m - 1)^2 \le 4\,\{pm\}^*\,(s_2 + N - m - 1) \quad \text{for each whole } m \text{ with } 1 \le m < \tfrac{N - 1}{2} \text{ and } \{pm\}^* \le p. \tag{C}
> ```

Since $s_2 \ge s_1$, this gives ranges that serve every machine 2 with $q \le p$ and $s_2 \ge s_1$:

- **Every mean, from (U).** The conjecture holds for $n \le 2 + 3\left(\frac{s_1}{4(1 - p)}\right)^{1/3}$. So at each horizon $n$ it holds for every machine 1 with $s_1 \ge \frac{4}{27}(n - 2)^3$.
- **$`p = \frac{1}{2}`$, from (C).** It holds for $n \le 5 + 2\sqrt{s_1 + 2}$.
- **$`p = \frac{u}{v}`$ in lowest terms, from (C).** It holds for $n \le 3 + 2\sqrt{\frac{s_1}{(1 - p)v}}$.

```mermaid
flowchart LR
    F["Lemma F<br/>of Step 7"] --> B["Bad-branch<br/>conditions"]
    C["Berry's criterion"] --> B
    I["Conjecture<br/>at shorter<br/>horizons,<br/>same mean"] --> B
    B --> U["Every mean,<br/>n up to a<br/>multiple of<br/>the cube root<br/>of s1"]
    B --> R["Rational mean,<br/>n up to a<br/>multiple of<br/>the square root<br/>of s1"]
```

### Berry's criterion

> **Berry's criterion** (Berry and Fristedt 1985, Corollary 4.3.7). Let $X$ and $Y$ be Beta priors and $h \ge 1$. If $X + z$ has at least the mean of $Y + z$ for each record $z$ of at most $h - 1$ results, then $D_h(X, Y) \ge 0$.

It has no condition on which machine has more data. Step 14's mirror strategy gives a short proof.

*Proof.* Take $X$ for $A$ and $Y$ for $B$ in Step 14. The inequality $`D_h(X, Y) \ge \mathrm{E}_{XY}[(\theta_1 - \theta_2)G]`$ holds for any two priors: it uses only that $\pi$ is optimal among the strategies that start with machine 2, and the tie rule does not depend on the sign of $D_h(X, Y)$. $G \ge 0$ is symmetric in the two stacks. The last result cannot change a pull, so $G$ depends only on the first $h - 1$ results $x$ and $y$ of each stack. Write $`\mathrm{P}_X(x)`$ for the probability of $x$ under $X$ and $m_X(x)$ for the mean of $X + x$, and likewise for $Y$. Adding the terms of $(x, y)$ and $(y, x)$,

```math
\mathrm{E}_{XY}[(\theta_1 - \theta_2)G] = \tfrac{1}{2}\sum_{x, y} G(x, y)\left[\mathrm{P}_X(x)\mathrm{P}_Y(y)(m_X(x) - m_Y(y)) + \mathrm{P}_X(y)\mathrm{P}_Y(x)(m_X(y) - m_Y(x))\right].
```

Let $`r(x) = \mathrm{P}_X(x)/\mathrm{P}_Y(x)`$. As $m_X \ge m_Y$, the bracket is at least $`\mathrm{P}_Y(x)\,\mathrm{P}_Y(y)\,(r(x) - r(y))(m_Y(x) - m_Y(y))`$. Both $r$ and $m_Y$ depend only on the number of wins, and $m_Y$ rises with it. So does $r$, weakly: for $h \ge 2$, if $z$ is a record of $h - 2$ results, one more win in place of one more loss multiplies $r$ by $\frac{m_X(z)}{1 - m_X(z)} \cdot \frac{1 - m_Y(z)}{m_Y(z)} \ge 1$. So the product of the two differences is at least 0. $\square$

### Proof of the theorem

If $q < p$, the reduction of Step 5 leads to mean $p$ with the same $s_2$, or Step 4 applies if $s_2 = s_1$. So let $q = p$.

*Both conditions pass to shorter horizons.* (U) stays true when $n$ falls and $s_2$ rises. For (C), put $\sigma = N - 2m - 1$. Then (C) says $`(1 - p)\sigma^2 \le 4\{pm\}^*(s_2 + m + \sigma)`$. The left side minus the right side is convex in $\sigma$ and negative at $\sigma = 0$, so if the inequality holds at one $\sigma > 0$, it holds at each smaller one. So (C) stays true when $N$ falls and $s_2$ rises. We use induction on $n$, for (U) and for (C) separately. The case $n = 1$ is clear. For $n \ge 2$ the theorem at horizon $n - 1$ gives $D_{n-1}(A, B^-) \ge 0$, since $B^-$ has a lower mean and one more observation. It also gives $D_{n-1}(A, B) \ge 0$, so $D_{n-1}(A^+, B) \ge 0$ by Berry's Theorem 5.1. So by Step 5 it is enough that $K_n \ge 0$. By Lemma F, unrolled as in Step 7, that follows from

$$D_h(A + d, B + c^-) \ge 0 \quad \text{for good } c, d \text{ with } c^- \text{ bad}, \quad |c| + |d| \le n - 1 - h, \quad 1 \le h \le n - 2.$$

Write $\tau = s_2 - s_1$, $d = (k_d, j_d)$, $c = (k_c, j_c)$ and $m = |c| + 1 = |c^-|$, and let $S(k, j) = k - p(k + j)$. Then $S(d) \ge 0 > S(c^-)$.

*Case 1: $`j_d \le j_c + 1 + (1 - p)\tau`$.* Let $A'$ and $B'$ have mean $p$ and the pseudo-losses of $A + d$ and $B + c^-$. Their concentrations are $s_1' = s_1 + \frac{j_d}{1 - p}$ and $s_2' = s_2 + \frac{j_c + 1}{1 - p}$, so $s_1' \le s_2'$. As $S(d) \ge 0$, $A'$ has at most the pseudo-wins of $A + d$, and as $S(c^-) < 0$, $B'$ has at least those of $B + c^-$. By Berry's Theorem 5.1, $D_h(A + d, B + c^-) \ge D_h(A', B')$. The induction hypothesis covers $(A', B')$ at horizon $h$. First, $s_2' \ge s_2$. Second, $j_d \le (1 - p)|d|$ and $j_c + 1 > (1 - p)m$, so $h - (s_2' - s_1') < h - \tau - m + |d| \le N - 2m < N$.

*Case 2: $`j_d > j_c + 1 + (1 - p)\tau`$.* Let $X = A + d$ and $Y = B + c^-$, with concentrations $s_X = s_1 + |d|$ and $s_Y = s_2 + m$, and let $g = s_X - s_Y$. The two bounds just used give $(1 - p)g \ge j_d - (j_c + 1) - (1 - p)\tau > 0$. The size condition gives $g + h \le N - 2m$. As $c$ is good and $c^-$ is bad, $p(m - 1) \le k_c < pm$, so $`|S(c^-)| = pm - k_c = \{pm\}^* \le p`$.

We check Berry's criterion. Let $z$ have $i \le h - 1$ results. The means of $X + z$ and $Y + z$ are $p + \frac{S(d) + S(z)}{s_X + i}$ and $p + \frac{S(c^-) + S(z)}{s_Y + i}$. If $S(z) \le 0$, the first is larger, because $s_X > s_Y$ and $S(d) \ge 0 > S(c^-)$. If $S(z) > 0$, then $i \ge 1$ and $S(z) \le (1 - p)i$. Over the common denominator $(s_X + i)(s_Y + i)$, the first mean minus the second has a numerator of at least

```math
S(d)\,(s_Y + i) + \{pm\}^*\,(s_X + i) - (1 - p)\,i\,g. \tag{*}
```

*Under (C).* Put $\sigma = i + g$, so $0 < \sigma \le N - 2m - 1$ and $m < \frac{N - 1}{2}$. Then $s_X + i = s_2 + m + \sigma$ and $`i\,g \le \sigma^2/4`$, so ($`*`$) is at least 0 by (C).

*Under (U).* The number $`m\,S(d) + |d|\,\{pm\}^* = m\,k_d - |d|\,k_c`$ is whole and positive, so it is at least 1. As $g > 0$, $|d| > m$, and so $`S(d) + \{pm\}^* \ge \frac{1}{|d|}`$. Since $s_X > s_Y \ge s_2$, ($`*`$) is at least $`\frac{s_2}{|d|} - (1 - p)\,i\,g`$. Here $g < |d|$, and the size condition gives $i + |d| \le n - 2$, so $`i\,g\,|d| \le i\,|d|^2 \le \frac{4}{27}(n - 2)^3`$. So ($`*`$) is at least 0 by (U).

In both cases Berry's criterion gives $D_h(X, Y) \ge 0$. $\square$

*The special cases.* For $p = \frac{1}{2}$, $`\{m/2\}^* \le p`$ only for odd $m$, where it is $\frac{1}{2}$. The strictest case is $m = 1$: $(N - 3)^2 \le 4(s_2 + N - 2)$, that is $N \le 5 + 2\sqrt{s_2 + 2}$. For $p = \frac{u}{v}$, $`\{pm\}^* \ge \frac{1}{v}`$, and (C) holds if $(1 - p)(N - 3)^2 \le \frac{4s_2}{v}$. These bounds on $N = n - (s_2 - s_1)$ allow the least $n$ when $s_2 = s_1$, which gives the ranges above.

**What it adds.** Step 10 needs $n \le s_2 - s_1 + 6$, and Step 15 covers $n$ up to about $\frac{3}{1 - p}$. Here the horizon grows with machine 1's data at every mean. At $p = \frac{1}{2}$ every machine 2 is covered up to $n = 25$ for $s_1 = 100$, $n = 68$ for $s_1 = 1000$ and $n = 205$ for $s_1 = 10^4$. At an irrational mean near $\frac{1}{2}$, (U) gives 13, 25 and 53. The published proofs we found cover only $n \le \frac{1}{1 - p}$ at such means unless $a_1 \ge a_2$.

It also leaves a bounded problem at each fixed horizon. Suppose the conjecture fails at some $n \ge 12$. By the reduction of Step 5 it then fails for a pair with $q = p$. For that pair $s_1 \le s_2 < \frac{4}{27}(n - 2)^3$ by (U), $s_1 > s_0$ by Step 20, $p < 1 - \frac{3}{n}$ by Step 15, and $p$ is above a positive bound that depends only on $n$, by Step 19 with $s_- = s_0$ and $s_+ = \frac{4}{27}(n - 2)^3$. So for each $n$ the open triples $(p, s_1, s_2)$ lie in a bounded box where $p$ stays away from 0 and 1 and $s_1$ from 0. This does not make the problem finite. The box contains the diagonal $s_2 = s_1$, where $D_n = 0$, and it is not explicit, because $s_0$ and the bound of Step 19 are not.

**What it leaves.** For $n$ much larger than these bounds Berry's criterion no longer applies: after a long run of wins, the machine with less data has the higher mean.

**Checks.** `common_record_check` in [`invariants.py`](invariants.py) works in exact rational arithmetic. It tests Berry's criterion at 200 random pairs on the boundary of its condition with $h \le 8$, and at 60 random priors with $n < 18$ it lists every bad-branch condition and confirms that Case 1, with (C) for the reduced pair, or Case 2 covers it. It does the same for (U) at 60 priors with equality in (U), with denominators of $p$ up to 1000. There were 0 failures. The check caught 11 of 14 planted errors. One of the others moves the pairs off the boundary, and two loosen (U) by less than the slack in the proof.

## Step 25. The size of the lead when machine 1 has far more data than pulls left

Step 24 settles each horizon $n$ once $s_1$ is large enough, with an explicit bound, but it does not say how large the lead is. This step fixes $p$ and $n$ and lets $s_1$ grow. A few more results then hardly move a machine's mean, and the bandit turns into a race of two random walks. The race has its own version of the conjecture, with a short proof, and near equal priors the lead has a simple formula.

> **Theorem.** Fix $p \in (0, 1)$ and $n \ge 2$. There is an $`s^*(n, p)`$ such that $D_n(A, B) > 0$ for every $A$ with mean $p$ and $`s_1 \ge s^*(n, p)`$, and every $B \ne A$ with $q \le p$ and $s_2 \ge s_1$. For $q = p$, $`s_1 \ge s^*(n, p)`$ and $s_2/s_1$ within some $\delta(n, p) > 0$ of 1, the lead is at least $\left(\frac{1}{s_1} - \frac{1}{s_2}\right)\left(\kappa_n - \frac{C}{s_1}\right)$, with $C$ depending on $n$ only and $\kappa_n \ge p(1 - p)$ given below.

```mermaid
flowchart LR
    W["Lemma G<br/>two walks:<br/>start with the<br/>larger steps"] --> F["s2 / s1<br/>away from 1"]
    M["Mirror strategy<br/>of Step 14"] --> N["s2 / s1<br/>close to 1"]
    P["First passage<br/>below 0"] --> N
    F --> T["Every B,<br/>horizon n,<br/>s1 ≥ s*(n, p)"]
    N --> T
```

### Two random walks

Let $\xi$ take finitely many values, with mean 0 and not constant, and let $\lambda \in [0, 1]$. Put $d_1(z) = z$ and

```math
d_{m+1}(z) = \mathrm{E}\,d_m(z + \xi)^+ - \mathrm{E}\,d_m(z - \lambda\xi)^-, \qquad x^+ = \max(x, 0),\ x^- = \max(-x, 0).
```

This is the identity of Step 2 for two machines whose expected payouts are random walks with steps $\xi$ and $\lambda\xi$, where $z$ is the difference of the two payouts.

> **Lemma G.** For every $m \ge 1$, $d_m$ is continuous and nondecreasing in $z$, and
> $$d_m(u) + d_m(-\lambda u) \ge 0 \quad \text{for } u \ge 0.$$
> So $d_m(0) \ge 0$. If $\lambda < 1$, the sum is positive for $u > 0$, and $d_m(0) > 0$ for $m \ge 2$. If $\lambda = 1$, $d_m$ is odd and strictly increasing.

In words: if two payouts start level and move as random walks with the same shape of steps, the one with the larger steps is at least as good a first pull at every horizon.

*Proof.* Continuity and monotonicity pass from $d_m$ to $d_{m+1}$. The sum is $(1 - \lambda)u$ for $m = 1$. Suppose it is nonnegative for $m$. Then $d_m \ge 0$ on $[0, \infty)$, because $d_m(u) \ge d_m(-\lambda u)$. For $u \ge 0$,

$$d_{m+1}(u) + d_{m+1}(-\lambda u) = \mathrm{E}\left[d_m(u + \xi)^+ - d_m(-\lambda(u + \xi))^-\right] + \mathrm{E}\left[d_m(\xi - \lambda u)^+ - d_m(u - \lambda\xi)^-\right].$$

*First bracket.* If $w = u + \xi \ge 0$, then $d_m(w) \ge 0$ and $d_m(w) \ge -d_m(-\lambda w)$, so the bracket is at least 0. If $w < 0$, then $-\lambda w \ge 0$ and the second term is 0.

*Second bracket.* It can be negative only if $u - \lambda\xi < 0$. Then $\lambda > 0$, and $v = \xi - u/\lambda$ is positive with $-\lambda v = u - \lambda\xi$. So $d_m(u - \lambda\xi)^- \le d_m(v)$. As $\lambda \le 1/\lambda$, $\xi - \lambda u \ge v$, and $d_m(\xi - \lambda u) \ge d_m(v) \ge 0$.

*Strictness for $`\lambda < 1`$.* The sum is positive for $m = 1$ and $u > 0$. Suppose that holds for $m$. Then $d_m > 0$ on $(0, \infty)$. For $u \ge 0$ and $\xi > 0$, $w > 0$, and the first bracket is at least $\min(d_m(w),\ d_m(w) + d_m(-\lambda w)) > 0$. So the sum for $m + 1$ is positive for every $u \ge 0$, and at $u = 0$ it is $2d_{m+1}(0)$.

*The case $`\lambda = 1`$.* If $d_m$ is odd, $`d_{m+1}(-z) = \mathrm{E}\,d_m(\xi - z)^+ - \mathrm{E}\,d_m(-z - \xi)^- = \mathrm{E}\,d_m(z - \xi)^- - \mathrm{E}\,d_m(z + \xi)^+ = -d_{m+1}(z)`$. Suppose $d_m$ is also strictly increasing, and let $z < z'$. If $z' > 0$, then $d_m(z' + \xi)^+ > d_m(z + \xi)^+$ where $\xi > 0$. If $z' \le 0$, then $z < 0$ and $d_m(z - \xi)^- > d_m(z' - \xi)^-$ where $\xi > 0$. Either way $d_{m+1}(z') > d_{m+1}(z)$. $\square$

From here on $\xi = 1 - p$ with probability $p$ and $\xi = -p$ otherwise. For a record $x$ write $|x|$ for its length and $S(x)$ for its wins minus $p|x|$. Take $q = p$ and let $\lambda = s_1/s_2 \in (0, 1]$.

> **Limit.** There is a $C_n$ with $\left|s_1D_m(A + x, B + y) - d_m(S(x) - \lambda S(y))\right| \le C_n/s_1$ for all $p$, all $s_2 \ge s_1$, and all records with $|x| + |y| \le n - m$.

*Proof.* Induction on $m$. For $m = 1$, $s_1D_1 = \frac{s_1S(x)}{s_1 + |x|} - \frac{s_1S(y)}{s_2 + |y|}$. For the step use the identity of Step 2. The next win of machine 1 has probability $p + \frac{S(x)}{s_1 + |x|}$, which differs from $p$ by at most $n/s_1$, and the same holds for machine 2. The values $s_1D_m$ and $d_m$ are bounded by a constant that depends on $n$ only. A win or a loss of machine 1 adds $\xi$ to $S(x) - \lambda S(y)$, and one of machine 2 adds $-\lambda\xi$. $\square$

### Proof of the theorem

If $q < p$ and $s_2 = s_1$, Step 4 gives $D_n > 0$. If $q < p$ and $s_2 > s_1$, the reduction of Step 5 leads to mean $p$ with the same $s_2$. So let $q = p$ and $s_2 > s_1$. We use induction on $n$: the theorem holds at the horizons $2 \le m < n$, and $`s^*(n, p) \ge s^*(m, p)`$.

**$`\lambda \le 1 - \delta`$, for a fixed $`\delta > 0`$.** By Lemma G, $d_n(0)$ is positive for each such $\lambda$. It is continuous in $\lambda$, so it is at least some $c > 0$. Hence $s_1D_n(A, B) \ge c - C_n/s_1 > 0$ for $s_1$ large.

**$`\lambda \ge 1 - \delta`$, for a small $`\delta`$ that depends on $`n`$ and $`p`$.** Let $\pi$, its mirror image $\bar\pi$, the lag $G$ and the tie rule be as in Step 14. We need two facts, for $\delta$ small and $s_1$ large:

- (a) For $1 \le m \le n$ and $|x| + |y| \le n - m$, $D_m(A + x, B + y)$ has the sign of $S(x) - S(y)$ whenever $S(x) \ne S(y)$. For $\lambda = 1$, $d_m$ is odd and strictly increasing, and $S(x) - S(y)$ takes finitely many values for a fixed $p$. The rest is the joint continuity of $d_m$ in $(z, \lambda)$, which the proof of Lemma G gives and the case $\lambda \le 1 - \delta$ also uses, and the limit above.
- (b) If $S(y) = 0$, $|y| \ge 1$ and $m = n - |y| \ge 2$, then $D_m(A, B + y) > 0$. Here $B + y$ has mean $p$ and $s_2 + |y| > s_1$, so this is the theorem at horizon $m$. For $n = 2$ there is no such $y$.

*The paths.* For a stack $y$ of results let $T(y)$ be the first $j \ge 1$ with $S(y_{1..j}) < 0$, or with $S(y_{1..j}) = 0$ and $j \le n - 2$. If there is no such $j \le n - 1$, let $T(y) = n$. By (a) and (b), $\pi$ starts with exactly $T(y)$ pulls of machine 2. At $j = n - 1$ with $S = 0$ one pull is left, the two machines are level, and $\pi$ stays by the tie rule. Then $\pi$ turns to machine 1. After $i$ pulls there, $1 \le i < T(x)$ and $i + T(y) < n$, it has $S(x_{1..i}) > 0 \ge S(y_{1..T(y)})$, so by (a) it stays. Here $i \le n - 2$ because $T(y) \ge 1$, so the definition of $T(x)$ rules out $S(x_{1..i}) = 0$. So $\pi$ goes from $(0, T(y))$ straight to $(\min(T(x), n - T(y)),\ T(y))$. In the same way $\bar\pi$ goes from $(T(x), 0)$ straight to $(T(x),\ \min(T(y), n - T(x)))$. If $T(x) + T(y) \le n$, both pass through $(T(x), T(y))$ and $G = 0$. Otherwise they never meet, and $G$ is the difference of the machine 1 counts $T(x)$ and $n - T(y)$. So

$$G = (T(x) + T(y) - n)^+.$$

*The expansion.* By Step 14, $`D_n(A, B) \ge \mathrm{E}_{AB}[(\theta_1 - \theta_2)G]`$. Step 14 works under the assumption $D_n \le 0$ and for priors in a compact set, but this inequality uses neither. The path of $\pi$ comes from (a) and (b) here. Let $\varepsilon_i = 1/s_i$. For a stack $x$ of $n$ results let $w_x(\varepsilon)$ be its probability under the prior with mean $p$ and concentration $1/\varepsilon$, and $p + \psi_x(\varepsilon)$ the mean after it. Both extend smoothly to $\varepsilon = 0$, where $w_x$ is the probability $`\mathrm{P}_0(x)`$ of $x$ for independent results with win rate $p$, $\psi_x = 0$ and $\psi_x' = S(x)$. $G$ is symmetric in the stacks, so $`\mathrm{E}_{AB}[(\theta_1 - \theta_2)G] = \sum_{x, y} G(x, y)\,R_{xy}(\varepsilon_1, \varepsilon_2)`$ with

$$R_{xy}(\varepsilon_1, \varepsilon_2) = \tfrac{1}{2}w_x(\varepsilon_1)w_y(\varepsilon_2)\left(\psi_x(\varepsilon_1) - \psi_y(\varepsilon_2)\right) + \tfrac{1}{2}w_y(\varepsilon_1)w_x(\varepsilon_2)\left(\psi_y(\varepsilon_1) - \psi_x(\varepsilon_2)\right).$$

$R_{xy}$ vanishes for $\varepsilon_1 = \varepsilon_2$, and its derivative in $\varepsilon_1$ at $(0, 0)$ is $`\frac{1}{2}\mathrm{P}_0(x)\mathrm{P}_0(y)(S(x) + S(y))`$. So $`R_{xy} = (\varepsilon_1 - \varepsilon_2)\left[\frac{1}{2}\mathrm{P}_0(x)\mathrm{P}_0(y)(S(x) + S(y)) + O(\varepsilon_1)\right]`$. There are $4^n$ pairs of stacks and $0 \le G \le n$, so with $`\mathrm{E}_0`$ for independent results

```math
D_n(A, B) \ge \left(\frac{1}{s_1} - \frac{1}{s_2}\right)\left(\kappa_n - \frac{C_n'}{s_1}\right), \qquad \kappa_n = \tfrac{1}{2}\mathrm{E}_0\left[(S(x) + S(y))\,G\right].
```

The bounds on $w_x$, $\psi_x$ and their derivatives depend on $n$ alone, so $C_n'$ does not depend on $p$.

*The sign.* Write $T = T(x)$, $T' = T(y)$, and let $v = S(x_{1..\min(T, n - 1)})$. Whether $T = n$ is known after $n - 1$ results, so $`\kappa_n = \mathrm{E}_0[S(x)G] = \mathrm{E}_0[v\,H(T)]`$ with $`H(k) = \mathrm{E}_0(k + T' - n)^+`$. By optional stopping $`\mathrm{E}_0\,v = 0`$. If $T < n$ then $v \le 0$, and $H(T) \le H(n)$. So

```math
\kappa_n = \mathrm{E}_0\left[v\,(H(T) - H(n))\right] = \mathrm{E}_0\left[|v|\,(H(n) - H(T));\ T < n\right] \ge (1 - p)\,p\,(H(n) - H(1)).
```

The last step keeps the event that the first result is a loss, where $T = 1$ and $v = -p$. And $`H(n) - H(1) = \mathrm{E}_0\left[T' - 1\{T' = n\}\right] \ge 1`$ for $n \ge 2$. So $\kappa_n \ge p(1 - p)$, and $D_n(A, B) > 0$ for $s_1$ large. $\square$

**Why it works.** The two plans differ only when the two machines together need more than $n$ pulls to fall back to or below their starting levels. The results are then good on average, and good results raise the mean of a machine with less data by more.

**How sharp it is.** This remark is sketched, and the theorem does not use it. Suppose that $s_2 - s_1$ is at most the denominator of $p$, or that $pj$ is not whole for any $1 \le j \le n - 2$. Then for $s_1$ large and $\lambda$ close to 1, (a) and (b) with the machines swapped show that the strategy of Step 14 that follows $\bar\pi$ until the paths meet, and then $\pi$, is optimal among the strategies that start with machine 1. So $`D_n = \mathrm{E}_{AB}[(\theta_1 - \theta_2)G]`$, and $\kappa_n$ is the exact limit of $D_n/(\frac{1}{s_1} - \frac{1}{s_2})$. Otherwise $\kappa_n$ is only a lower bound, because machine 1 can be worth another pull at a tie. At $p = \frac{1}{2}$ and $n = 4$, $\kappa_4 = 0.4375$, and at $s_1 = 10^8$ the ratio is 0.4375 for $s_2 - s_1 = 1$ and 2, but 0.4583 for 3 and 0.4975 for 50. [`long_horizons/walks.py`](long_horizons/walks.py) compares $D_n$ at $s_1 = 10^5$, $s_2 = s_1 + 1$ with $\kappa_n$ ([`results/walks.txt`](results/walks.txt)). The two agree to within 0.02 percent for five means and $n = 2, 5, 10, 20$.

| $p$ | $\kappa_{2}$ | $\kappa_{5}$ | $\kappa_{10}$ | $\kappa_{20}$ |
|---|---|---|---|---|
| 0.1 | 0.0900 | 0.1170 | 0.1620 | 0.2206 |
| 0.3 | 0.2100 | 0.4196 | 0.6414 | 0.9354 |
| 0.5 | 0.2500 | 0.5000 | 0.7061 | 0.9828 |
| 0.7 | 0.2100 | 0.7409 | 1.2867 | 2.0212 |
| 0.9 | 0.0900 | 0.6561 | 1.7434 | 3.1745 |

In the table $\kappa_n$ grows with $n$, which suggests that a longer horizon makes the lead larger while $n$ is small against $s_1$.

**What it leaves.** $`s^*(n, p)`$ is not explicit, and it depends on $p$ as well as on $n$. Step 24 gives explicit bounds, of order $n^3$ for every $p$ and of order $n^2$ for a fixed rational $p$. In the random-walk limit nothing goes wrong at any horizon, so a bound of the form $`n \le \varepsilon(p)\,s_1`$ is the natural next goal.

**Checks.** `walk_check` in [`invariants.py`](invariants.py) tests the inequality of Lemma G and both strict claims in exact rational arithmetic, for two-point and three-point steps and up to 7 pulls: 0 failures.

## Step 26. The best plan is short-sighted up to a small margin

Step 24 uses Berry's criterion, which looks at the worst common record. A typical record of $h$ results is off its mean by only about $\sqrt h$. This step uses that. It shows that pulling the machine with the higher mean is right as soon as the means differ by a small margin, and it raises the horizons of Step 24 for machine 1 priors with a lot of data. The constants are no longer explicit.

> **Theorem.** For each $\kappa \in (0, \frac{1}{2}]$ there is a $C(\kappa)$ such that, for $\kappa \le p \le 1 - \kappa$, $q \le p$, $s_2 \ge s_1$ and $n \ge 2$, $D_n(A, B) \ge 0$ if
> ```math
> s_2 \ge C(\kappa)\,n^{5/2}\sqrt{\log n}.
> ```
> If $p = \frac{u}{v}$ is rational, $`s_2 \ge C(\kappa)\,v\,n^{3/2}\sqrt{\log n}`$ is enough.

So for every machine 2 the conjecture holds up to a horizon of order $(s_1/\sqrt{\log s_1})^{2/5}$ at every mean, and of order $(s_1/\sqrt{\log s_1})^{2/3}$ at a fixed rational mean. Step 24 has the exponents $\frac{1}{3}$ and $\frac{1}{2}$.

```mermaid
flowchart LR
    M["Mirror strategy<br/>of Step 14"] --> R["Margin lemma<br/>higher mean<br/>first, up to<br/>a margin"]
    T["Tail bound for<br/>one record"] --> R
    R --> B["Bad-branch<br/>conditions of<br/>Step 24, Case 2"]
    B --> H["Every B, longer<br/>horizons than<br/>Step 24"]
```

### The margin

Fix $\kappa$, a mean $p \in [\kappa, 1 - \kappa]$, $n \ge 2$ and $s > 0$. For $1 \le h \le n$ let $`\mathcal{C}_h`$ be the set of pairs of Beta priors whose concentrations lie in $[s, s + 3n - h]$ and whose means lie within $\frac{3n - h}{s}$ of $p$. One more result for either machine moves a mean by less than $\frac{1}{s}$, so it leads from $`\mathcal{C}_h`$ into $`\mathcal{C}_{h - 1}`$. Write $m_X$ and $s_X$ for the mean and the concentration of $X$.

> **Margin lemma.** There are $K \ge 8$ and $c_0 > 0$ that depend only on $\kappa$ with the following property. Suppose
> ```math
> K\,n^{3/2}\sqrt{\log n} \le c_0\,s. \tag{N}
> ```
> If $`(X, Y) \in \mathcal{C}_h`$ and $`m_X - m_Y \ge \mu\,|s_X - s_Y|`$ with $\mu = \frac{K\sqrt{n\log n}}{s^2}$, then $D_h(X, Y) \ge 0$.

It has no condition on which machine has more data. If $X$ has less, the statement would follow from the conjecture. The other case goes beyond it.

*Proof.* We choose $K$ first and $c_0$ small enough for each use below, both depending only on $\kappa$. By (N), $n \le 2c_0s$ and $n^3 \le 2c_0^2s^2$. So all concentrations are at most $2s$, all means lie in $[\frac{\kappa}{2}, 1 - \frac{\kappa}{2}]$, and $`\mu\,|s_X - s_Y| \le \mu^* := 3n\mu \le \frac{3c_0}{s}`$ for each pair in $`\mathcal{C}_h`$. We use induction on $h$. The case $h = 1$ is clear. Let $h \ge 2$, $g = s_X - s_Y$ and $\delta = m_X - m_Y$. If $g = 0$, Berry's Theorem 5.1 gives $D_h(X, Y) \ge 0$. Let $g \ne 0$, so $\delta \ge \mu|g| > 0$.

*First pull of $`Y`$.* If $Y$ loses, its mean falls by $`\frac{m_Y}{s_Y + 1} \ge \frac{\kappa}{6s} \ge \mu^*`$. So $D_{h-1}(X, Y^-) \ge 0$ by induction. If also $D_{h-1}(X, Y^+) \ge 0$, the identity of Step 2 gives $D_h(X, Y) = T_1 - 0 \ge 0$. So from here on let $D_{h-1}(X, Y^+) < 0$. By induction $`m_X - m_{Y^+} < \mu^*`$, and so $`\delta \le \mu^* + \frac{1}{s} \le \frac{2}{s}`$.

*The mirror bound.* Take $X$ for $A$ and $Y$ for $B$ in Step 14. As in the proof of Berry's criterion (Step 24), $`D_h(X, Y) \ge \mathrm{E}_{XY}[(\theta_1 - \theta_2)G]`$, $G \ge 0$ depends only on the first $h - 1$ results $x$ and $y$ of each stack, and

```math
\mathrm{E}_{XY}[(\theta_1 - \theta_2)G] = \tfrac{1}{2}\sum_{x, y}G(x, y)\,\mathrm{P}_Y(x)\,\mathrm{P}_Y(y)\,\beta(x, y),
```
$$\beta(x, y) = r(x)U(x) + r(y)U(y) + (r(x) - r(y))(m_Y(x) - m_Y(y)),$$

with $`r = \mathrm{P}_X/\mathrm{P}_Y`$, $m_Y(x)$ the mean of $Y + x$, and $U(x) = m_X(x) - m_Y(x)$. For a record $z$ of $j$ results let $R(z)$ be its wins minus $m_Yj$. Then

```math
U(z) = \frac{s_X\,\delta}{s_X + j} - \frac{g\,R(z)}{(s_X + j)(s_Y + j)}. \tag{1}
```

*Typical records.* Let $\Lambda = \frac{1}{8}K\sqrt{n\log n}$. If $|R(z)| \le 2\Lambda$, the second term of (1) is at most $\frac{2\Lambda|g|}{s^2} = \frac{\mu|g|}{4} \le \frac{\delta}{4}$ in size, so $U(z) \ge \frac{\delta}{2} - \frac{\delta}{4} = \frac{\delta}{4}$. One more win in place of one more loss, after a record $z$ of $h - 2$ results, multiplies $r$ by $\frac{m_X(z)}{1 - m_X(z)} \cdot \frac{1 - m_Y(z)}{m_Y(z)}$, which is at least 1 if $U(z) \ge 0$. So $r$ does not fall as the wins rise while $|R| \le \Lambda$: dropping one result changes $R$ by at most 1, and $\Lambda \ge 1$ since $K \ge 8$. Hence $\beta(x, y) \ge \frac{\delta}{4}(r(x) + r(y))$ if $|R(x)| \le \Lambda$ and $|R(y)| \le \Lambda$.

*Other records.* By (1), $|U(z)| \le \delta + \frac{n|g|}{s^2}$. Since $\frac{n|g|}{s^2} = \frac{n\mu|g|}{K\sqrt{n\log n}} \le n\delta$, this is at most $2n\delta$. It is also at most $\frac{2}{s} + \frac{3n^2}{s^2}$. The logarithm of $r(x)$ is a sum of $h - 1$ logarithms of ratios of predicted probabilities, each at most $\frac{2}{\kappa}|U(z)|$ in size. So $|\log r| \le \frac{2}{\kappa}\left(\frac{2n}{s} + \frac{3n^3}{s^2}\right) \le \log 2$ for $c_0$ small, and $\frac{1}{2} \le r \le 2$. Also $|\log r| \le \frac{4n^2\delta}{\kappa}$, so $|r(x) - r(y)| \le \frac{16n^2\delta}{\kappa}$. Together $\beta(x, y) \ge -8n\delta - \frac{16n^2\delta}{\kappa} \ge -\frac{20n^2\delta}{\kappa}$ for all $x$ and $y$.

*Tail bound.* Under $Y$, $\frac{R(x)}{s_Y + h - 1}$ is the change of machine 2's mean. As in Step 21, it is a sum of martingale differences, the $`j`$-th in an interval of length $\frac{1}{s_Y + j}$. With $i = h - 1$, the squares of these lengths add up to at most $V = \frac{i}{s_Y(s_Y + i)}$. So the Hoeffding and Azuma inequality gives $`\mathrm{P}_Y(|R(x)| > \Lambda) \le 2e^{-2\Lambda^2/((s_Y + i)^2V)} \le 2e^{-\Lambda^2/n} = 2n^{-K^2/64}`$, because $(s_Y + i)^2V = \frac{i(s_Y + i)}{s_Y} \le 2n$.

*The paths often stay apart.* Let $M_j$ be the mean of $Y + y_{1..j}$, and let $E$ be the event that $y_1$ is a win and, if $h \ge 3$, that $y_2$ is a win and $`M_j \ge b := m_{Y^+} + 2\mu^*`$ for $2 \le j \le h - 1$. On $E$ the strategy $\pi$ pulls machine 2 at all $h$ pulls:

- After the first pull it stays, because $D_{h-1}(X, Y^+) < 0$.
- After $j \ge 2$ pulls, $`M_j - m_X \ge 2\mu^* - \mu^* = \mu^*`$. By induction for the pair $(Y + y_{1..j}, X)$, $D_{h-j}(X, Y + y_{1..j}) \le 0$, and $\pi$ stays by the tie rule.

$\bar\pi$ starts with machine 1. So the paths never meet, and $G \ge 1$ on $E$ for every $x$. The first two wins have probability at least $\frac{\kappa^2}{4}$. After them $M_2 - b \ge \frac{\kappa}{8s} - \frac{6c_0}{s} \ge \frac{\kappa}{16s}$. Stop the martingale $M_j$ at the first $j$ with $M_j < b$, or at $h - 1$. By optional stopping $`\frac{\kappa}{16s} \le \mathrm{E}[(M_{h-1} - b);\ \text{no } M_j < b] \le \frac{n}{s}\,\mathrm{P}(\text{no } M_j < b)`$. So $`\mathrm{P}_Y(E) \ge \frac{\kappa^3}{64n}`$.

*Sum.* Using $\frac{1}{2} \le r$ on the typical pairs and the bound for all $\beta$ on the others, with $0 \le G \le n$,

$$D_h(X, Y) \ge \frac{\delta}{2}\left[\frac{1}{4}\left(\frac{\kappa^3}{64n} - 4n^{-K^2/64}\right) - \frac{20n^3}{\kappa} \cdot 4n^{-K^2/64}\right].$$

For $K$ large enough, depending only on $\kappa$, the bracket is positive for every $n \ge 2$. $\square$

### Proof of the theorem

Follow the proof of Step 24 with the new condition in place of (U) or (C). It passes to shorter horizons and to larger $s_2$ at the same mean, so the induction and Case 1 go through unchanged. In Case 2, $X = A + d$ and $Y = B + c^-$ with $s_X > s_Y \ge s_2$. Use the margin lemma with $s = s_2$. Both concentrations are at most $s_2 + n$ and both means lie within $\frac{n}{s_2}$ of $p$, so $`(X, Y) \in \mathcal{C}_h`$. Also $s_X - s_Y \le |d| \le n$, and with $`\eta = S(d) + \{pm\}^*`$

```math
m_X - m_Y = \frac{S(d)}{s_X} + \frac{\{pm\}^*}{s_Y} \ge \frac{\eta}{s_2 + n} \ge \frac{\eta}{2s_2}.
```

So the margin is reached if $`s_2 \ge \frac{2K}{\eta}\,n^{3/2}\sqrt{\log n}`$. Step 24 shows $\eta \ge \frac{1}{|d|} \ge \frac{1}{n}$. If $p = \frac{u}{v}$, then $`\eta \ge \{pm\}^* \ge \frac{1}{v}`$. With $C(\kappa) = \max\left(2K, \frac{K}{c_0}\right)$ the condition of the theorem gives this and (N). $\square$

**Why it works.** The machine with more data, $X$, has the higher mean. A long run of wins would put $Y$ ahead, because results move $`Y`$'s mean by more. Berry's criterion has to exclude each such run. The mirror strategy compares averages, and runs of more than $K\sqrt{n\log n}$ extra wins are too rare to matter.

**How sharp the margin is.** [`long_horizons/margin.py`](long_horizons/margin.py) computes in floating point the smallest $m_X - m_Y$ for which $X$ is at least as good, for $X$ with $g$ more results ([`results/margin.txt`](results/margin.txt)). It is 0.17 to 0.38 times $\frac{g\sqrt h}{s^2}$ for $h$ from 5 to 40, three means and two sizes of $s$. These runs suggest that the margin lemma has the right size, up to the logarithm and the constant.

**What it leaves.** The route through Lemma F, unrolled as in Step 7, ends near these horizons. When the two means differ by about $\eta/s$ and $`\sqrt h\,g`$ is large against $`\eta\,s`$, the machine with less data can be ahead, and then the bad-branch condition itself is false. An example in floating point: $p = \frac{1}{2}$, $s_1 = s_2 = 100$, $n = 80$, $h = 27$, $c = (0, 0)$ and $d = (26, 26)$ give $D_h(A + d, B + c^-) = -5.2 \times 10^{-4}$. Step 8 needs fewer conditions, and we have not studied its list at these horizons. The next range, $n$ up to a multiple of $s_1$, needs another route.

## Step 27. The longer range at every mean

Step 26 reaches horizons of order $s_1^{2/3}$, up to a logarithm, at a fixed rational mean, but only $s_1^{2/5}$ at other means. The route through Lemma F, unrolled as in Step 7, ends near there. This step drops Lemma F. It uses the margin lemma and the mirror strategy directly, and it treats every mean alike.

> **Theorem.** For each $\kappa \in (0, \frac{1}{2}]$ there is a $c_1(\kappa) > 0$ such that, for $\kappa \le p \le 1 - \kappa$, $q \le p$, $s_2 \ge s_1$ and $n \ge 2$, $D_n(A, B) \ge 0$ if
> ```math
> n^{3/2}(\log n)^{5/2} \le c_1(\kappa)\,s_1. \tag{V}
> ```
> The inequality is strict if $n \ge 11$, $B \ne A$ and $s_2 - s_1 < n$.

```mermaid
flowchart LR
    M["Margin lemma<br/>of Step 26"] --> L["Levels: both<br/>paths turn only<br/>near a tie"]
    L --> T["Few turns, and<br/>the paths meet<br/>early"]
    S["Exact sum over<br/>the steps before<br/>the meeting"] --> G["Main term is<br/>positive"]
    T --> G
    G --> C["Every B, every<br/>mean, n up to<br/>about s1^(2/3)"]
```

**Reduction.** Step 9 covers $n \le 10$, and Step 10 covers $s_2 - s_1 \ge n - 6$. For $s_2 = s_1$ use Step 4. If $q < p$, the reduction of Step 5 raises machine 2's mean to $p$ without raising $D_n$ or changing $s_2$. So let $n \ge 11$, $q = p$ and $0 < \tau = s_2 - s_1 < n$. Constants $c, C > 0$ depend only on $\kappa$ and may change from line to line. $K$ is the constant of the margin lemma, and $c_1$ is chosen last. By (V), $\frac{n}{s_1}$ and $\frac{n^3}{s_1^2}$ are as small as we like. Write $s = s_1$.

**Strict form of the margin lemma.** If also $m_X > m_Y$, then $D_h(X, Y) > 0$. This follows by the same induction. For $h = 1$ it is clear, and for $g = 0$ it is Step 4. If $D_{h-1}(X, Y^+) \ge 0$, then $D_h(X, Y) = T_1 \ge m_X D_{h-1}(X^+, Y) > 0$, because a win raises the mean of $X$ by more than $`\mu^*`$. Otherwise the last display of the proof is positive.

### Setup

Take $\pi$, $\bar\pi$ and $G$ from Step 14 for the pair $(A, B)$. For records $x$ and $y$ let $R(x_{1..i})$ be the wins minus $pi$, and put

```math
X_i = \frac{s_2\,R(x_{1..i})}{s_2 + i}, \qquad Y_j = \frac{s_2\,R(y_{1..j})}{s_2 + j}.
```

So $p + X_i/s_2$ is the mean of $B + x_{1..i}$. Let $\mathrm{P}$ and $\mathrm{E}$ stand for two independent stacks, both with the law of machine 2's results. Then $X$ and $Y$ are independent martingales that start at 0 and move by less than 1 per result. Let $`\mathcal{F}_t`$ contain the results that $\pi$ or $\bar\pi$ has seen after $t$ pulls. After $t$ pulls let $\pi$ be at $(i, j)$ and $\bar\pi$ at $(i', j')$, and let $H$ be the first $t \ge 1$ at which they meet. For $1 \le t < H$, $i < i'$ and $j' < j$. So $x_{i'+1}$ and $y_{j+1}$ are new to both strategies.

*Typical records.* Let $\Lambda = K_1\sqrt{n\log n}$, and let $\theta$ be the first $t$ at which $`\mathcal{F}_t`$ contains a record with $|R| > \Lambda$. The tail bound of Step 26 gives $\mathrm{P}(|R(x_{1..i})| > \Lambda) \le 2n^{-K_1^2}$ for each $i \le n$. With $K_1$ large, depending on $\kappa$, the records with $|R| > \Lambda$ change each expectation below by less than any fixed power of $\frac{1}{n}$, because every quantity in them is at most a power of $n$. The one factor for which this is not evident is $\frac{s_1 + n - 1}{\tau}(r(x) - r(y))$ in the last part of the proof. For all records $|U_j| \le \frac{\tau n}{s^2}$ there, so $`|r - 1| \le C\,\frac{\tau n^2}{s^2}`$ and the factor is at most $`C\,\frac{n^2}{s} \le Cn`$. We leave these terms out.

*The rule.* There is an $`\varepsilon = C\,\frac{n^{3/2}\sqrt{\log n}}{s}`$ such that, for $1 \le t < \min(\theta, n)$,

$$\text{at a point } (i, j) \text{ each path pulls machine 1 next if } X_i - Y_j \ge \varepsilon, \text{ and machine 2 next if } X_i - Y_j \le -\varepsilon. \tag{1}$$

For $\pi$ the two means are $p + \frac{R(x_{1..i})}{s_1 + i}$ and $p + \frac{Y_j}{s_2}$. The first differs from $p + \frac{X_i}{s_2}$ by at most $\frac{\tau\Lambda}{s^2} \le \frac{n\Lambda}{s^2}$. So a difference of $\varepsilon$ makes the means differ by more than $`\mu^* = \frac{3Kn\sqrt{n\log n}}{s^2}`$, and the strict margin lemma applies. The pair is in the class $`\mathcal{C}_{n-t}`$, since $\tau < n$ and at most $t$ results were added to $A$ and $B$. For $\bar\pi$ exchange the machines. $X$ and $Y$ are defined alike, so the rule is the same. By (V), $\varepsilon \le \frac{Cc_1}{(\log n)^2}$.

### The exact sum

Let $V_t = X_{i'} + Y_j$ after $t$ pulls, and for $1 \le t < \min(H, n)$ let $\Delta_t = 1$ if pull $t + 1$ of $\bar\pi$ is on machine 1 and that of $\pi$ on machine 2, $\Delta_t = -1$ in the opposite case, and $\Delta_t = 0$ if both pull the same machine. Then

$$\mathrm{E}[(X_{n-1} + Y_{n-1})G] = \mathrm{E}\sum_{1 \le t < \min(H, n)}\Delta_t V_t. \tag{2}$$

*Proof.* Let $Z_t = i' - i$ for $t < H$ and $Z_t = 0$ for $t \ge H$. $Z_{t+1}$ is known from $`\mathcal{F}_t`$, and $G = Z_n$. Where $Z_n \ne 0$ the paths are still apart after $n - 1$ pulls, and the expectations of $X_{n-1}$ and $Y_{n-1}$ given $`\mathcal{F}_{n-1}`$ are the last values seen, $`X_{i'}`$ and $`Y_j`$. So the left side is $\mathrm{E}[V_{n-1}Z_n]$. While the paths are apart, $V$ moves only with new results, so $\mathrm{E}[V_tZ_t] = \mathrm{E}[V_{t-1}Z_t]$ with $V_0 = 0$. Hence $\mathrm{E}[V_{n-1}Z_n] = \sum_{t=1}^{n-1}\mathrm{E}[V_t(Z_{t+1} - Z_t)]$. $\square$

### Levels

A *turn* is a pull on the other machine than the pull before. At step $t$, the move from time $t$ to $t + 1$, call the machine that a path does not pull *idle*. Let $k_t$ and $\bar k_t$ be the numbers of turns of $\pi$ and $\bar\pi$ up to and including step $t$. Let $1 \le t < \min(H, \theta, n)$.

- (a) *At each step the idle value of $`\pi`$ is at most $`k_t\varepsilon`$, and that of $`\bar\pi`$ at most $`\bar k_t\varepsilon`$.* At first $\pi$ is on machine 2 and the idle value is $X_0 = 0$. By (1), when a path turns, the value it leaves is less than the old idle value plus $\varepsilon$.
- (b) *If $`\pi`$ pulls machine 2 at step $`t`$, its idle value satisfies $`X_i > -(k_t + 1)\varepsilon`$. If $`\bar\pi`$ pulls machine 1, $`Y_{j'} > -(\bar k_t + 1)\varepsilon`$.*

*Proof of (b).* We prove the first part. The second is its mirror image. We may assume $i \ge 1$. As $i < i'$, $\bar\pi$ has pulled machine 1 at a point $(i, b)$ with $b \le j' < j$. That was not its first pull, so (1) gives $Y_b < X_i + \varepsilon$. If $b = 0$, stop. If not, $\pi$ has pulled machine 2 at a point $(i_1, b)$ with $i_1 \le i$, and this was not its first pull, so $X_{i_1} < Y_b + \varepsilon < X_i + 2\varepsilon$. If $i_1 = i$, both paths passed $(i, b)$ and met. So $i_1 < i$. If $i_1 = 0$, stop. If not, repeat from $i_1$. The rows also fall strictly, since a repeated row $b$ would put both paths at $(i_1, b)$. So the descent stops after some number $m$ of full rounds (a round that ends at $i_m = 0$ counts as full), at a value 0 that is less than $X_i + (2m + 1)\varepsilon$. $\pi$ pulled machine 2 in each of the columns $i > i_1 > \dots > i_m$, so in $m + 1$ different runs, and $k_t \ge 2m$. $\square$

*Signs in (2).* If $\Delta_t = 1$, (1) gives $Y_j > X_i - \varepsilon$ and $X_{i'} > Y_{j'} - \varepsilon$, so $V_t > -(k_t + \bar k_t + 4)\varepsilon$ by (b). If $\Delta_t = -1$, both $Y_j$ and $X_{i'}$ are idle, and $V_t \le (k_t + \bar k_t)\varepsilon$ by (a). In both cases

```math
\Delta_tV_t \ge -(k_t + \bar k_t + 4)\,\varepsilon. \tag{3}
```

### Few turns

Let $J$ be the number of turns of $\pi$ onto machine 2 at steps $1 \le t < \min(H, \theta, n)$. Suppose $\pi$ makes such a turn at $(i, j)$ and $(2k_t + 4)\varepsilon \le \frac{\kappa}{2}$. By (a) before the turn, $Y_j < k_t\varepsilon$. The next result $y_{j+1}$ is new, and it is a loss with probability at least $\frac{\kappa}{2}$. A loss lowers $Y$ by at least $\frac{\kappa}{2}$, so $Y_{j+1} < k_t\varepsilon - \frac{\kappa}{2}$. By (b) and (1), $\pi$ then turns to machine 1. For another turn onto machine 2 before $\min(H, \theta, n)$ it needs a point $(i_2, j + 1)$ with $X_{i_2} < Y_{j+1} + \varepsilon < (k_t + 1)\varepsilon - \frac{\kappa}{2}$, while (b) gives $X_{i_2} > -(k_t + 3)\varepsilon$ there. That is impossible. So

```math
\mathrm{P}(J \ge r + 1) \le \left(1 - \tfrac{\kappa}{2}\right)\mathrm{P}(J \ge r) \qquad \text{for } 1 \le r \le r_0 = \left\lfloor\frac{\kappa}{16\,\varepsilon}\right\rfloor,
```

because $k_t \le 2r$ at the $`r`$-th such turn. As $\varepsilon \le \frac{Cc_1}{(\log n)^2}$, for $c_1$ small $J \le C\log n$ outside an event of probability at most any fixed power of $\frac{1}{n}$, which we also leave out. The same holds for the turns of $\bar\pi$ onto machine 1. So $k_t + \bar k_t \le C\log n$.

**The paths meet early.** $\mathrm{E}\min(H, \theta, n) \le C\sqrt{n\log n}$.

*Proof.* For $t < H$, $t = i + j \le i' + j$, and $j$ is the total length of the runs of $\pi$ on machine 2. At the start of each run $|Y_j| \le 1$ and the idle value is above $-1$, by (a), (b) and (1), because $k_t\varepsilon \le \frac{Cc_1}{\log n}$ is small. So the run is over when $Y \le -2$. All its results are new. Let $\zeta$ be its length, cut off at $\min(H, \theta, n)$. Over the run $Y + 4$ is a martingale with values in $[0, \Lambda + 5]$ that starts at 5 or less, so the mean of $(Y + 4)^2$ at its end is at most $5(\Lambda + 5)$. Each result adds at least $c$ to that mean, because its conditional variance is at least $c$. So $`\mathrm{E}\,\zeta \le C\Lambda`$, given the past. By the bound for $J$ the expected number of runs is at most $C$. The same holds for $i'$ and the runs of $\bar\pi$ on machine 1. $\square$

### The main term

For $1 \le t \le n - 1$ let $E_t$ be the event that $X_u \ge \varepsilon$ and $Y_u \ge \varepsilon$ for $1 \le u \le t$. On $E_t$, by (1), $\pi$ has pulled only machine 2 and $\bar\pi$ only machine 1, and they do so once more. So $\Delta_t = 1$ and $V_t = X_t + Y_t > 0$. Let $a_t = \mathrm{E}[X_t;\ X_u \ge \varepsilon \text{ for } 1 \le u \le t]$ and let $b_t$ be the probability of the event in it.

- *$`a_t \ge c`$.* Stop $X$ at the first $u \ge 1$ with $X_u < \varepsilon$. By optional stopping $a_t$ is minus the mean of $X$ at that time, if it comes by time $t$. This is at least $`(1 - p)\,\frac{p\,s_2}{s_2 + 1} - \varepsilon`$, from a loss at the first pull.
- *$`b_t \ge \frac{c}{\sqrt{t\log n}}`$.* For $L = C\sqrt{t\log n}$ the tail bound gives $\mathrm{E}[X_t;\ X_t > L] \le \frac{a_t}{2}$, so $`L\,b_t \ge \frac{a_t}{2}`$.

Hence $\sum_{t < n}\mathrm{E}[V_t;\ E_t] = 2\sum_{t < n}a_tb_t \ge c\sqrt{\frac{n}{\log n}}$. The other terms of (2) obey (3), so

```math
\mathrm{E}[(X_{n-1} + Y_{n-1})G] \ge c\,\sqrt{\frac{n}{\log n}} - C\varepsilon\log n \cdot \sqrt{n\log n} \ge c\,\sqrt{\frac{n}{\log n}} - C\,\frac{n^2(\log n)^2}{s}. \tag{4}
```

### From the main term to the conjecture

Let $x$ and $y$ be the first $n - 1$ results of each stack and $`r = \mathrm{P}_A/\mathrm{P}_B`$. As in Step 26, $`D_n(A, B) \ge \frac{1}{2}\mathrm{E}[G\,\beta(x, y)]`$. Here $m_A(x) - m_B(x) = \lambda X_{n-1}$ with $`\lambda = \frac{\tau}{(s_1 + n - 1)\,s_2}`$, and $m_B(x) - m_B(y) = \frac{X_{n-1} - Y_{n-1}}{s_2}$. So, with $X = X_{n-1}$ and $Y = Y_{n-1}$,

```math
\beta(x, y) = \lambda\left[X + Y + (r(x) - 1)X + (r(y) - 1)Y + \frac{s_1 + n - 1}{\tau}\,(r(x) - r(y))(X - Y)\right].
```

*The size of $`r - 1`$.* For typical records $`|r(x) - 1| \le C\,\frac{\tau\,n\log n}{s^2}`$. To see this, write $R_j = R(x_{1..j})$, let $m_j$ be the mean of $B + x_{1..j}$, $e_j$ the next result minus $m_j$, and $w_j = \frac{1}{(s_1 + j)(s_2 + j)}$. The mean of $A + x_{1..j}$ is $m_j + U_j$ with $U_j = \tau w_jR_j$. So $\log r(x)$ is a sum over $j$ of $\frac{U_je_j}{m_j(1 - m_j)} + O(U_j^2)$. Replacing $m_j(1 - m_j)$ by $P = p(1 - p)$ costs at most $Cn \cdot \frac{\tau\Lambda}{s^2} \cdot \frac{\Lambda}{s}$ in total, and the squares cost at most $`Cn\,\frac{\tau^2\Lambda^2}{s^4}`$. Since $e_j = R_{j+1} - R_j - \frac{R_j}{s_2 + j}$,

$$\sum_jU_je_j = \frac{\tau}{2}\sum_jw_j\left(R_{j+1}^2 - R_j^2 - (R_{j+1} - R_j)^2\right) - \tau\sum_j\frac{w_jR_j^2}{s_2 + j}.$$

$w_j$ falls in $j$ and is at most $\frac{1}{s^2}$, so by partial summation this is at most $C\tau\left(\frac{\Lambda^2}{s^2} + \frac{n}{s^2} + \frac{n\Lambda^2}{s^3}\right)$ in size. Each of these terms is at most $`C\,\frac{\tau\,n\log n}{s^2}`$.

*The error.* So the terms of $\beta/\lambda$ after $X + Y$ are at most $`C\Lambda\left(\frac{\tau n\log n}{s^2} + \frac{n\log n}{s}\right) \le C\,\frac{(n\log n)^{3/2}}{s}`$ in size. $G$ is 0 if the paths meet and at most $n$ if they do not, so $`\mathrm{E}\,G \le \mathrm{E}\min(H, n) \le C\sqrt{n\log n}`$. The error is at most $`C\,\frac{n^2(\log n)^2}{s}`$. With (4),

```math
D_n(A, B) \ge \frac{\lambda}{2}\left[c\,\sqrt{\frac{n}{\log n}} - C\,\frac{n^2(\log n)^2}{s}\right] = \frac{\lambda}{2}\,\sqrt{\frac{n}{\log n}}\left[c - C\,\frac{n^{3/2}(\log n)^{5/2}}{s}\right],
```

which is positive for $c_1$ small. $\square$

**Why it works.** Start $\pi$ on machine 2 and its mirror image on machine 1. Until the paths meet, the lag between them grows when both machines run above the level where they are left, and it shrinks when both have fallen back. So the lag is large when the results are good, and good results raise the mean of the machine with less data by more. Near ties the best plan can depart from this picture, but only within the margin of Step 26, and each near tie ends with a fixed chance at the next loss.

**What it adds.** For every mean in $[\kappa, 1 - \kappa]$ and every machine 2 the conjecture now holds up to a horizon of order $s_1^{2/3}/(\log s_1)^{5/3}$. At means that are not rational with a small denominator, Step 26 has the exponent $\frac{2}{5}$. At a fixed rational mean Step 26 still reaches slightly further, because its condition has $\sqrt{\log n}$ in place of $(\log n)^{5/2}$. The proof gives no usable $c_1$, so the explicit bounds of Step 24 keep their use.

**What it leaves.** At a large enough multiple of $s_1^{2/3}$ the margin is no longer small. One-off runs with $h = g = \frac{n}{2}$, mean $\frac{1}{2}$ and $`n = 6.5\,s^{2/3}`$ show its size. There the machine with less data was still the better pull with a mean lower by 0.40, 0.63, 0.87 and 0.95 of one result, $\frac{1}{s}$, at $n = 20$, 40, 80 and 100. At horizons of order $s_1$ the problem is close to a bandit of two Gaussian arms, and for that we know no proof.

**Checks.** [`long_horizons/levels.py`](long_horizons/levels.py) computes the exact best plans in floating point for 240 random priors with $11 \le n \le 40$ and measures, for each, the smallest $\varepsilon$ that makes rule (1) true. With that $\varepsilon$, (a), (b) and (3) held at each step before the meeting on 4.8 million random pairs of stacks. The margins ran up to 9.3, far above what the proof needs. The mean number of steps before the meeting was at most $3.3\sqrt n$, and no pair of stacks had more than 4 turns ([`results/levels.txt`](results/levels.txt)). `lag_sum_check` in [`invariants.py`](invariants.py) tests (2), the formula for $\beta$ and the mirror bound in exact rational arithmetic over all pairs of stacks, at 60 random priors with $n \le 6$: 0 failures. It caught 10 of 11 planted errors. The eleventh makes the plan prefer the worse machine, and these sums hold for any plan. No run reaches the sizes where (V) holds with the constants of the proof.

## Step 28. Spreading the data at a fixed total

Steps 1 and 13 change machine 2's data alone. This step moves data from machine 1 to machine 2 and keeps the total fixed. It turns the conjecture into one inequality that is linear in the lag $g_v$ between the two optimal strategies and contains no value of $D$.

Fix the common mean $p$ and the total $s_1 + s_2 = 2c$. Write $s_1 = c - v$ and $s_2 = c + v$ with $0 \le v < c$, let $A_v$ and $B_v$ be the two Beta priors with mean $p$, and let $D(v) = D_n(A_v, B_v)$, so $D(0) = 0$. With $Z(s) = \mathrm{B}(ps, (1-p)s)$, the normalizing constant of the Beta prior of concentration $s$, set

```math
\widetilde D(v) = Z(c - v)\, Z(c + v)\, D(v).
```

This is the advantage computed with unnormalized densities, and it has the sign of $D(v)$. Write $\ell(\theta) = p \log \theta + (1 - p) \log(1 - \theta)$. For optimal strategies $\pi_1$ and $\pi_2$ at $v$ that start on machines 1 and 2, let $g_v(\theta) = \mathrm{E}_\theta[N_1(\pi_1) - N_1(\pi_2)]$. Here $N_1$ counts the pulls of machine 1, and $\theta = (\theta_1, \theta_2)$ are the true chances of a win.

> **Lemma (spreading identity).** $\widetilde D$ is absolutely continuous on $[0, v_0]$ for each $v_0 < c$, and for almost every $v$
> ```math
> \widetilde D'(v) = Z(c - v)\, Z(c + v)\, \Phi(v), \qquad \Phi(v) = \mathrm{E}\left[(\theta_1 - \theta_2)\, g_v(\theta)\, \big(\ell(\theta_2) - \ell(\theta_1)\big)\right],
> ```
> with $\theta_1 \sim A_v$ and $\theta_2 \sim B_v$ independent.

*Proof.* Let $f_s(\theta) = \theta^{ps-1}(1-\theta)^{(1-p)s-1}$, so $\partial_s f_s = \ell f_s$. A strategy $\pi$ maps records to machines, and its expected number of wins given $\theta$ is a polynomial $W^\pi(\theta)$. So $Z(c-v)Z(c+v)Q_1 = \max_\pi F_\pi(v)$ over the finitely many strategies that start on machine 1, where

```math
F_\pi(v) = \iint W^\pi(\theta)\, f_{c-v}(\theta_1)\, f_{c+v}(\theta_2)\, d\theta,
```

and $Z(c-v)Z(c+v)Q_2$ is the same maximum over strategies that start on machine 2. The density $f_s$ falls as $s$ grows, so for $v \le v_0$ the $v$-derivative of the integrand is at most $`n\,(|\ell(\theta_1)| + |\ell(\theta_2)|)\, f_{c-v_0}(\theta_1)\, f_c(\theta_2)`$ in size, which is integrable. Hence each $F_\pi$ is continuously differentiable on $[0, v_0]$, with

```math
F_\pi'(v) = \iint W^\pi(\theta)\, \big(\ell(\theta_2) - \ell(\theta_1)\big)\, f_{c-v}(\theta_1)\, f_{c+v}(\theta_2)\, d\theta.
```

A maximum of finitely many such functions is Lipschitz on $[0, v_0]$, so it is differentiable almost everywhere. Where it is, its derivative equals $F_\pi'$ for each $\pi$ that attains it, because the difference has a minimum there. So $\widetilde D' = F_{\pi_1}' - F_{\pi_2}'$ almost everywhere. Finally $`W^\pi = \theta_1\, \mathrm{E}_\theta N_1(\pi) + \theta_2\,(n - \mathrm{E}_\theta N_1(\pi))`$, so $`W^{\pi_1} - W^{\pi_2} = (\theta_1 - \theta_2)\, g_v`$. $\square$

> **Spreading claim (tested, not proven).** $\Phi(v) \ge 0$ for every $n$, $p$ and $c$, and almost every $v \in (0, c)$.

The claim implies Berry's conjecture at every $n$. It gives $`\widetilde D(v) = \int_0^v Z(c - u)\, Z(c + u)\, \Phi(u)\, du \ge 0`$, so $D_n \ge 0$ for every pair of priors with equal means and $s_1 \le s_2$, and the reduction of Step 5 removes the condition $q = p$.

Three other forms of $\Phi$ help.

**In terms of the advantage.** Let $\bar\ell(s)$ be the mean of $\ell$ under the prior of concentration $s$. Then $\bar\ell(s) = \frac{d}{ds} \log Z(s)$, so $`\Phi = D' + D\,(\bar\ell(s_2) - \bar\ell(s_1))`$. $\bar\ell$ increases with $s$, so where $D \ge 0$ the claim asks less than $D' \ge 0$. The trigamma integral gives $`\bar\ell'(s) = \int_0^\infty u\, e^{-su}\, \big(1 + k(u/p) + k(u/(1-p)) - k(u)\big)\, du`$ with $k(x) = 1/(e^x - 1)$, and $1/x - 1/2 < k(x) \le 1/x$ makes the bracket positive. The claim asks strictly less than $D' \ge 0$: $D$ itself fell along the path at 1 of the 3,000 random priors below, and at 3 of 6,813 in a one-off run, all with $p < 1/2$ near the end of the path in the one-off run, while $\Phi$ stayed positive.

**Record form.** Conditioning on the final record $r$ of each strategy gives

```math
\Phi = \sum_r N_1(r)\,\big(\mathrm{P}_{\pi_1}(r) - \mathrm{P}_{\pi_2}(r)\big)\,H(r), \qquad H = (m_1 - m_2)(L_2 - L_1) + \frac{m_1 - p}{S_1} + \frac{m_2 - p}{S_2}.
```

After $r$, machine $i$ has posterior $\mathrm{Beta}(\alpha_i, \beta_i)$ with concentration $S_i$ and mean $m_i$, and $`L_i = p\,(\psi(\alpha_i) - \psi(S_i)) + (1-p)\,(\psi(\beta_i) - \psi(S_i))`$ is the posterior mean of $\ell$. The terms $(m_i - p)/S_i$ come from $\mathrm{Cov}(\theta, \ell) = (p - m)/S$ under $\mathrm{Beta}(\alpha, \beta)$: tilting the density by $e^{t\ell}$ gives $\mathrm{Beta}(\alpha + pt, \beta + (1-p)t)$. Neither part of $H$ gives a sign alone. Over the 3,000 random priors, the sum with $(m_i - p)/S_i$ in place of $H$ was negative at 23, and the sum with $(m_1 - m_2)(L_2 - L_1)$ at 38.

**At mean 1/2.** Both priors and $\ell$ are symmetric about $1/2$. The function $h(\theta) = (\theta_1 - \theta_2)(\ell(\theta_2) - \ell(\theta_1))$ changes sign when each $\theta_i$ becomes $1 - \theta_i$. Since $\ell(\theta_2) - \ell(\theta_1) = \frac12 \log\frac{\theta_2(1 - \theta_2)}{\theta_1(1 - \theta_1)}$ has the sign of $(\theta_1 - \theta_2)(\theta_1 + \theta_2 - 1)$, $h$ has the sign of $\theta_1 + \theta_2 - 1$, and

```math
\Phi(v) = \mathrm{E}\left[\big(g_v(\theta) - g_v(1 - \theta_1, 1 - \theta_2)\big)\, h(\theta);\ \theta_1 + \theta_2 > 1\right].
```

Here $g_v(1 - \theta_1, 1 - \theta_2)$ is the expected lag when every result is flipped. So at $p = 1/2$ the claim would follow from a **flip inequality**: $g_v(\theta) \ge g_v(1 - \theta_1, 1 - \theta_2)$ whenever $\theta_1 + \theta_2 > 1$. At $n = 2$, $g_v(\theta) = \theta_1 + \theta_2$ and it holds. On an $81 \times 81$ grid, at 3,000 random priors with $n \le 20$, it held at every point of the quadrant $\theta_1, \theta_2 > 1/2$. It failed somewhere in the rest of the half-plane, where one chance is above $1/2$ and the other below, at 2,290 of them, and one-off runs found failures within two standard deviations of $1/2$ as well. Yet the part of $\Phi$ from that region, as a Riemann sum on the grid, was positive at all 3,000, between 0.59 and 2.41 times the part from the quadrant on the grid. The failures sit almost all where machine 2, the machine with more data, is the good one. On a 120-point grid, at 3,000 random priors with $n \le 22$, the inequality failed where $\theta_1 > 1/2 > \theta_2$ at 7 of them, by at most 1.3% of the largest lag, and where $\theta_2 > 1/2 > \theta_1$ at 2,396. The figure below shows one prior. A plausible reason: the path that starts on the bad machine 1 may meet the other path quickly, because the machine with less data is worth trying again.

The region where machine 2 is good carries less prior weight, and this can be made exact. Write $g(x, y)$ for $g_v(\tfrac12 + x, \tfrac12 + y)$, and for deviations $a > b > 0$ let

```math
I_1 = (a - b)\big(g(a, b) - g(-a, -b)\big) + (a + b)\big(g(a, -b) - g(-a, b)\big),
```

and let $I_2$ be the same with each $g(x, y)$ replaced by $g(y, x)$. The four points with machine 1 at $\frac12 \pm a$ and machine 2 at $\frac12 \pm b$ have equal prior weight, and the sum of $g_v h$ over them is $`(\ell(\frac12 + b) - \ell(\frac12 + a))\, I_1`$, with a positive first factor. The four points with the deviations swapped give the same factor times $I_2$. Their weight is $\rho$ times as large, where $`\rho = \big((\frac14 - a^2)/(\frac14 - b^2)\big)^{v} \le 1`$, because the ratio of the two prior densities is a constant times $(\theta(1 - \theta))^v$. So $\Phi$ is an integral over $a > b > 0$ of a positive weight times $I_1 + \rho I_2$, and $\Phi \ge 0$ follows from the **eight-point inequality** $I_1 + \rho I_2 \ge 0$. It failed at 5 of the 3,000 priors, by at most $3.3 \times 10^{-3}$ after dividing $g$ by its largest value. So the eight-point inequality is false for some priors, and a proof at $p = 1/2$ has to average further. In these tests the failures it has to absorb were small and rare.

![The flip inequality at one prior with mean 1/2](figures/flip.png)

**At any mean.** The same orbits exist away from $p = 1/2$. Describe each chance by its likelihood level $\lambda = \ell(p) - \ell(\theta) \ge 0$ and by its side of $p$, and write $d = \theta - p$. Each level $\lambda > 0$ has one chance above $p$ and one below. Since $`f(\theta) = e^{s \ell(\theta)} / (\theta (1 - \theta) Z(s))`$ and $|d\theta / d\lambda| = \theta (1 - \theta) / |d|$, the prior density in $\lambda$ on either side is a constant times $e^{-s\lambda} / |d|$. Pairing $(\lambda_1, \lambda_2)$ with $(\lambda_2, \lambda_1)$ as before gives

```math
\Phi = C_0 \int_{\lambda_1 > \lambda_2} (\lambda_1 - \lambda_2)\, e^{-s_1 \lambda_1 - s_2 \lambda_2} \big[K(\lambda_1, \lambda_2) - \rho\, K(\lambda_2, \lambda_1)\big]\, d\lambda_1\, d\lambda_2, \qquad K(\lambda_1, \lambda_2) = \sum \Big(\frac{\operatorname{sgn} d_1}{|d_2|} - \frac{\operatorname{sgn} d_2}{|d_1|}\Big) g_v(\theta_1, \theta_2).
```

Here $C_0 > 0$, $\rho = e^{-(s_2 - s_1)(\lambda_1 - \lambda_2)} \le 1$, and the sum runs over the four pairs of sides. At $p = 1/2$ the two sides have the same $|d|$, and the bracket is $(I_1 + \rho I_2)/(ab)$. Away from $1/2$ the weights $1/|d|$ differ between the two sides of $p$.

[`long_horizons/level_orbits.py`](long_horizons/level_orbits.py) checks the change of variables, the term $(\lambda_1 - \lambda_2) e^{-s_1 \lambda_1 - s_2 \lambda_2} K$, against the integrand of $\Phi$ at every pair of levels ([`results/level-orbits.txt`](results/level-orbits.txt), 45 s). Across 200 priors the largest relative gap was $6 \times 10^{-14}$. On a grid of 70 levels, at 3,000 random priors with $n \le 20$, 751 of them at $p = 1/2$:
- The bracket was negative somewhere at 115 priors, one of them at $p = 1/2$.
- The **row version** averages the bracket over $\lambda_2 < \lambda_1$ with weight $(\lambda_1 - \lambda_2) e^{-s_2 \lambda_2}$, one value of $\lambda_1$ at a time. It was negative somewhere at one prior: $n = 13$, $p = 0.0313$, $s_1 = 0.89$, $s_2 = 27.62$, for large $\lambda_1$. The minimum on the 70-level grid sits near $\lambda_1 = 4$. On grids of 200 and 600 levels the row version stays negative, with its minimum near $\lambda_1 = 5.3$ and $6.4$.
- At $p = 1/2$ the row version is, up to a positive factor, the average of $I_1 + \rho I_2$ over machine 2's deviation $b < a$, weighted by $\lambda_1 - \lambda_2$ times machine 2's prior density. It held at all 751 priors here and at 10,537 in one-off runs.

So the row version alone cannot prove the claim at every mean. On this route, small means need averaging over machine 1's level too.

**Regions closed downward.** The integral above over $\lambda_2 < \lambda_1 \le t$, times $C_0$, is $\Phi$ restricted to the square where both chances have level at most $t$. Both chances then lie in the likelihood interval $`\{\theta : \ell(\theta) \ge \ell(p) - t\}`$. Call a set of level pairs closed downward if, with each pair, it contains every pair that is no higher in either level. The script finds the least value of $\Phi$ over all such sets on the grid by dynamic programming over staircases, and checks that program against brute force on 300 small random matrices. At all 3,000 priors above the least value was 0, the value of the empty set. Over the complements, the sets closed upward, it was negative at 36. The negative part of the integrand was at most 3.4% of the integral of its absolute value. So at these priors, wherever the bracket is negative, the pairs below that point in both levels outweigh it. In one-off runs, the least value over sets closed downward had no negative value at 3,397 more priors on 100 levels and 1,302 on 200. Squares in $\theta$ itself, both chances in $[p - a, p + a]$, gave a negative value at 344 of 1,205 priors, so the likelihood levels matter.

By the layer-cake formula, at each tested prior the grid sum of the integrand times $\varphi$ is nonnegative for every function $\varphi \ge 0$ on $\lambda_1 > \lambda_2$ that does not rise in either level. With $\varphi = e^{-\delta (\lambda_1 + \lambda_2)}$, this is $\Phi$ with $\delta$ added to both amounts of data in the weights, while $g_v$ stays the lag of the original priors. This stronger form is tested only, on the grid only.

**One pair of levels.** Fix levels $\lambda_a > \lambda_b$ and call the chances at these levels $A_\pm$ and $B_\pm$, with $A_- < B_- < p < B_+ < A_+$. Let $D_{a\pm}$ and $D_{b\pm}$ be their distances from $p$, so $D_{b\pm} < D_{a\pm}$. Set $\gamma_\pm = 1/D_{b\pm} - 1/D_{a\pm} \ge 0$ and $\sigma = 1/D_{a+} + 1/D_{a-}$. Write $a_1, a_2, a_3, a_4$ for $g_v$ at $(A_+, B_+)$, $(A_+, B_-)$, $(A_-, B_+)$, $(A_-, B_-)$, with machine 1's chance first, and $b_1, b_2, b_3, b_4$ for $g_v$ at the swapped points $(B_+, A_+)$, $(B_-, A_+)$, $(B_+, A_-)$, $(B_-, A_-)$. Expanding the four terms of $K$ gives

```math
K(\lambda_a, \lambda_b) - \rho K(\lambda_b, \lambda_a) = \gamma_+ (a_1 - a_3) + \gamma_- (a_2 - a_4) + \rho \big[\gamma_+ (b_1 - b_3) + \gamma_- (b_2 - b_4)\big] + \sigma \big[(a_2 - b_3) + \rho (b_2 - a_3)\big] + \sigma (1 - \rho)(b_3 - a_3).
```

In each difference but the last, the first point lies at least as high as the second in both chances. So if $g_v$ never falls as either chance rises, the bracket is at least $\sigma (1 - \rho)(b_3 - a_3)$, and at $\rho = 1$ it is nonnegative. For $v$ well above 0 that hypothesis fails at many priors: in one-off runs at random $v$, $g_v$ fell in $\theta_1$ somewhere on a grid at 8,483 of 19,854 priors.

**Identical priors.** At $v = 0$ both priors are $\mathrm{Beta}(pc, (1 - p)c)$ and $D_n = 0$. At each of the finitely many states, $D$ is built from rational functions of $v$ by sums, products and maxima, so it has finitely many sign changes near $v = 0$. So every decision is the same for all $v$ in some interval $(0, v_0)$. At states where $D$ vanishes for every $v$, as at $p = 1/2$ with balanced records, either machine is optimal: fix one choice for all of them. $\Phi$ does not depend on that choice, so it is enough that $g_{0+}$ never falls for one of them. There $g_v$ is one polynomial $g_{0+}$, the lag of the decisions just past $v = 0$, while $\rho \to 1$ as $v \to 0$. The strategies with these decisions attain the maxima in the proof of the lemma for $0 < v < v_0$, and by continuity at $v = 0$ too. So $\widetilde D = F_{\pi_1} - F_{\pi_2}$ on $[0, v_0)$ for two fixed strategies, each $F_\pi$ is continuously differentiable, and $\widetilde D(0) = 0$. Hence the right derivative of $D_n$ at $v = 0$ is $\Phi$ computed with $g = g_{0+}$ and both priors at $v = 0$. If $g_{0+}$ never falls as either chance rises, the bracket is nonnegative at every pair of levels, and that derivative is nonnegative. In words: if $g_{0+}$ never falls, then at identical priors moving a little data from machine 1 to machine 2 leaves machine 1 at least as good, to first order.

[`long_horizons/identical.py`](long_horizons/identical.py) checks the identity against the bracket of `level_orbits.py` at 60 priors, with largest relative gap $4 \times 10^{-16}$ ([`results/identical.txt`](results/identical.txt), 30 s). At 2,000 identical priors with $n \le 22$, using the decisions of $v = 10^{-7} c$ as those just past 0, the script treats the states with $|D| < 10^{-12}$ there as ties and sends them all to machine 1, then all to machine 2. Under both rules the Bernstein coefficients of $g_{0+}$ in each chance did not fall along either index, including the 307 priors with ties. That indicates, in floating point, that $g_{0+}$ never falls in either chance at those priors. One-off runs found the same at 4,781 more priors. So at identical priors the spreading claim, to first order, would follow from one fact about the lag: it never falls as either chance rises. That fact is tested, not proven.

**Result by result.** The pathwise form fails at identical priors too. `per_stack.py` runs its checks at 100 identical priors with $n \le 10$, with the decisions of $v = 10^{-7} c$ and both tie rules (200 rules), in floating point. There, turning one loss of machine 2 into a win did not lower $G(x, y)$ at any pair of stacks, and Lemma A, the per-x form and the both-read sums also held; one-off runs found the same at 1,124 more rules up to $n = 12$. But a one-off search over 1,606 identical-prior rules found pathwise falls at 3: $(n, p, c) = (8, 0.2621, 0.4449)$, $(8, 0.2994, 0.6726)$ and $(9, 0.2860, 0.9203)$. The script checks one of them in exact arithmetic: at $n = 8$, $p = 2994/10000$, $c = 6726/10000$, with the decisions of $v = c/10^7$ (no tied state, smallest $|D|$ about $2 \times 10^{-9}$), the stacks $x = 1000000$ and $y = 1100100 \to 1110100$ move $G$ from 3 to 2. The same stacks give the same fall at the prior with $p = 0.308$ and $s_2 > s_1$ below. In floating point the same falls appear with the decisions of $v = 10^{-9} c$, $10^{-5} c$ and $10^{-3} c$, while the Bernstein coefficients of $g_{0+}$ never fall at these three priors. So the averaged form is the target, and a proof cannot go result by result.

At $n = 3$ the pathwise form has a short proof. Write $`x_i, y_i \in \{0, 1\}`$ for the results, 1 for a win. With two pulls left after one pull of machine 1, the rule keeps machine 1 exactly when $x_1 = 1$. At $v = 0$, write $D_2$ for machine 1's posterior against machine 2's prior. After a win, with $x = (pc + 1)/(c + 1)$, it is $(1 + x - 2p)/(c + 2) > 0$ for $p \le 1/2$ and $x(2 - 2p)/(c + 2) > 0$ for $p > 1/2$. After a loss, with $x = pc/(c + 1)$ and $y_+ = (pc + 1)/(c + 1)$, it is $p(x - y_+) < 0$ for $p \ge 1/2$ and $\frac{p(pc + 1)}{c + 1}\big(\frac{c}{c + 2} - 1\big) < 0$ for $p < 1/2$. Both signs are strict, so they hold just past 0. By the mirror image, after one pull of machine 2 the rule keeps machine 2 exactly when $y_1 = 1$. After one loss on each machine the two posteriors agree at $v = 0$; just past 0, machine 1 has less data and so the lower mean, and the last pull goes to machine 2. After one win and one loss on different machines, the last pull goes to the machine with the win, whose posterior dominates the other. After two results on one machine and none on the other, the last pull goes to the higher mean. So $N_1(P_1) = 1 + x_1 (1 + f_x(x_2))$ and $N_1(P_2) = 1 + x_1 - y_1 f_y(y_2) - x_1 y_1$, with $f_x(1) = f_y(1) = 1$ and, for $p \ne 1/2$, $f_x(0) = f_y(0) = [p < 1/2]$. At $p = 1/2$ the tie rule sets $f_x(0)$ and $f_y(0)$, perhaps differently. Then

```math
G = x_1 f_x(x_2) + y_1 f_y(y_2) + x_1 y_1,
```

with nonnegative coefficients, so $G$ never falls when a result turns into a win.

One-off runs also tried, for every $v$, the mirror image of the best plan that starts on machine 2 as a plan that starts on machine 1. Its value minus $Q_2$ bounds $D_n$ below, but that bound was negative at 469 of 710 random priors with $v$ up to $0.97 c$, and, in a floating-point check during review, at about 3.5% of 4,443 random priors with $n \le 9$ already at $v = 10^{-4} c$.

**One index for both machines.** Take identical priors with $D \ne 0$ at $v = 0$ at every state whose two records differ. Then the decisions just past $v = 0$ at those states come from one index for both machines. At $v = 0$ the priors agree, so $D(A + r_1, A + r_2) = -D(A + r_2, A + r_1)$ for records $r_1, r_2$. With $t$ pulls made, the record sizes pair off as $`\{a, t - a\}`$, and a record of size $a$ meets only records of size $t - a$. For $a \ne t - a$, Berry's Theorem 5.1 makes the choice of machine 1 rise with machine 1's wins and fall with machine 2's, so machine 1 is chosen exactly when $w_1 \ge \tau(w_2)$ for some nondecreasing $\tau$. Set $I_t = w_1$ on records of size $a$ and $I_t = \tau(w_2) - 1/2$ on records of size $t - a$: machine 1 is chosen exactly when its index is larger, and by antisymmetry the same holds when the two sizes swap machines. For $a = t - a$ and different records, Lemma D picks the record with more wins, so $I_t$ is the number of wins. At equal records $D = 0$ at $v = 0$, and the choice just past 0 can depend on the record.

So the per-x form can be asked for rules with one index. Two more properties enter. SWW, to stay with a winner, holds for optimal rules (Berry 1972). C2 says that a loss on the machine not chosen keeps the choice: if machine 1 is chosen at a state, it is chosen after one more loss on machine 2, and the same with the machines swapped. Measured:

- Rules with one index, monotone in wins at fixed record size, with SWW and C2 at every state: no per-x break. [`long_horizons/shared_index.py`](long_horizons/shared_index.py) draws random staircases and random mean-plus-bonus indices ([`results/shared-index.txt`](results/shared-index.txt), about 80 s): 1,189 rules with $n \le 9$, 0 breaks. One-off runs found none at 2,604 more, nor did 235 adversarial searches up to $n = 10$.
- Without C2 the per-x form breaks: at 17 of 311 rules. With SWW and C2 at reachable states only, it breaks at 18 of 1,480.
- In one-off searches, dropping SWW or the shared index also gave breaks ($n = 6$ and 7). C1, that a win on machine 1 and a loss on machine 2 together keep machine 1, follows from SWW and C2.
- Optimal identical-prior rules (5,000, $n \le 10$, both tie rules): SWW held at all, C2 failed at some state at 248, and at a pair of states that the rule can both reach at none.
- Every rule of the class at small $n$. [`long_horizons/every_rule.py`](long_horizons/every_rule.py) lists all of them by a depth-first search along the implications ([`results/every-rule.txt`](results/every-rule.txt), about 40 s): 8, 16, 768 and 4,608 rules at $n = 3$ to 6, with no per-x break and no pathwise fall. Every one of them stays after a first win and switches after a first loss. One-off checks at $n = 5$: every listed rule passes the class tests, 300 random class rules from the generators all appear in the list, and with C2 dropped the search finds 24,800 rules, 4,320 of them with per-x breaks. An unfinished one-off run at $n = 7$ found no break in its first 22,768 rules; the class has about 2 million rules there. The script also draws random rules of the class at $n = 10$ (random state order and random values, the first complete rule): 2 of 200 break the per-x form, and a direct recount of the first gives $M(x, b + 1) - M(x, b) = -1/6$. A one-off check found that two saved breaking rules pass every class condition. In one-off runs, random class rules broke it at 8 of 610 at $n = 10$ and at none of 1,936 at $n = 7$ to 9, while every optimal identical-prior rule tested kept it. No implication of the form "machine 1 at $s$ implies machine 1 at $s + d$", for small $d$ with or without a transfer between the records, held at the optimal rules and failed at the breaking ones. The Bernstein coefficients never fell, in $a$ or in $b$: at every rule up to $n = 6$, at the 200 random rules at $n = 10$ in the script (the two breaking rules included), and in one-off runs at 1,242 more random class rules with $n$ from 7 to 11 and in 216 short random walks inside the class with $n$ from 7 to 9 (most moves leave the rule unchanged, so this search is weak). Many steps are exactly 0. The class does allow pathwise falls at $n = 8$: the exact counterexample above has no tie and meets SWW and C2 at every state.

So the per-x form for rules with one index, SWW and C2 is a question about decision rules alone. It is false at $n = 10$: random rules of the class break it (below). The weaker Bernstein form, which suffices for the first-order result (nondecreasing coefficients make $g$ nondecreasing in each chance), held at every rule of the class tested. In this class the choice at each pair of equal records is free. The script's first runs send all of them to one machine per rule, and a third run picks a random machine at each pair: no per-x break in 327 rules with C2 (2 of 73 without). A check during review found none in 782 more with $n \le 8$. The class is closed under swapping the machines: $F'(r_1, r_2) = 3 - F(r_2, r_1)$ stays in it and has $G'(x, y) = G(y, x)$, so for any rule $F$ whose swap $F'$ has the per-x form, $g$ rises in $\theta_1$. Ties between different records occur at $p = 1/2$ and odd $n$, where two balanced records of different sizes tie at the last pull for every $v$. In the tested rules, C2 fails only where it does not matter. The two paths, and so $G$, see only the states that $P_1$ or $P_2$ can reach for some stacks. Every condition of the class is an implication between two decisions, so a 2-SAT solve tells whether the decisions at the other states can be changed to put the rule in the class. Of the 5,000 optimal rules, 248 fail C2 at some state; 100 of these tie two different records at a reachable pair, and all 148 others can be changed in this way. That such a change exists is tested ($n \le 10$), not proven. The per-x form fails for the class at $n = 10$, but the Bernstein form held at every class rule tested:

**Claim KB (tested, open).** For every rule of the class, the Bernstein coefficients of the lag, $\beta[a, b]$ = the mean of $G(x, y)$ over the stacks $x$ with $a$ wins and $y$ with $b$ wins, are nondecreasing in $a$ and in $b$.

A proof of Claim KB would give the first-order result at identical priors whenever the rule just past 0 has no tie between different records at a reachable state and can be changed at unreachable states into the class. Changing unreachable decisions leaves $G$ and so $\beta$ unchanged. The swap halves the work: $G_F(x, y) = G_{F'}(y, x)$ gives $\beta_F[a, b] = \beta_{F'}[b, a]$, and the class is closed under the swap, so Claim KB in $b$ for every class rule gives it in $a$. In one-off runs at $n = 8$, $\beta$ was symmetric, $\beta[a, b] = \beta[b, a]$, at all 1,536 random class rules. The form that fixes the position of the changed result fails: the mean of $G(x, y + e_j) - G(x, y)$ over the $x$ with $a$ wins and the $y$ with $b$ wins and $y_j = 0$, for one position $j$, falls at 207 of those 1,536 rules (worst $-0.51$). So a proof must average over the position as well as over both stacks. A hill-climb (one-off, up to $n = 12$) flipped one state at a time, kept the class by propagating its implications, and scored the least step of $\beta$ out of a positive entry (a step out of a zero entry cannot fall, since $G \ge 0$). It found no fall at $n = 8$, 10, 11 and 12; its least steps were about $3.5 \times 10^{-3}$, $3.5 \times 10^{-4}$, $1.2 \times 10^{-4}$ and $4.6 \times 10^{-5}$ at $n = 8$, 10, 11 and 12, with few restarts at the larger $n$. The least step shrinks with $n$, so a fall at larger $n$ is not ruled out.

**The class as one order (proven).** Let $U$ be the set of states where the rule picks machine 1. Stay-with-a-winner and C2 for machine 1 say that $U$ is closed under adding a win to machine 1 and under adding a loss to machine 2 (from states with $t \le n - 2$). Their versions for machine 2, read in contrapositive, say that $U$ is closed under removing a win from machine 2 and under removing a loss from machine 1 (to states with $t \ge 1$). So for $n \ge 3$ a rule lies in the class exactly when it is antisymmetric where the two records differ and $U$ is closed under these four moves: more wins or fewer losses on machine 1, fewer wins or more losses on machine 2. Monotonicity in wins at fixed record sizes is not a separate condition. For $t \ge 2$, remove a loss from machine 1 and then add a win, or remove a win from machine 2 and then add a loss. At $t = 1$ the first decisions are forced ($n \ge 3$): picking machine 2 after a first win on machine 1 would, by stay-with-a-winner for machine 2, pick machine 2 at the equal records (one win each), while antisymmetry and stay-with-a-winner for machine 1 pick machine 1 there. After a first loss the same argument runs with C2 at the equal records of one loss each. A one-off 2-SAT entailment check agrees: for $n \le 8$ every monotonicity clause follows from the other three families. Claim KB needs all three. In one-off runs with one family dropped (monotonicity in wins kept), $\beta$ fell at 2,919 of 21,116 random rules at $n = 5$ without C2, at 8,293 of 26,063 at $n = 5$ without antisymmetry, and at 83 of 6,262 at $n = 7$ without stay-with-a-winner (none at $n = 5$).

**An exact formula for $\beta$ (proven, any rule).** A path visits each state at most once, and whether it reaches the state $s = (w_1, l_1, w_2, l_2)$ depends only on the first $i = w_1 + l_1$ results of $x$ and the first $j = w_2 + l_2$ of $y$. Given their records, those prefixes are uniform arrangements, whatever the counts $a$ and $b$. So, with $H_a(i, w) = \binom{a}{w}\binom{m - a}{i - w} / \binom{m}{i}$ and $\rho_P(s)$ the fraction of prefix arrangements with the records of $s$ on which path $P$ visits $s$,

```math
\beta[a, b] = 1 + \sum_s H_a(i, w_1)\, H_b(j, w_2)\, \big(\rho_{P_1}(s) - \rho_{P_2}(s)\big)\, [F(s) = 1],
```

summed over the states with $1 \le t \le n - 1$, since $N_1$ of a path is its first pull plus its machine-1 choices. The arrays $\rho$ do not depend on $a$ or $b$, and raising $b$ raises each $H_b(j, \cdot)$ in likelihood ratio. A one-off computer check matched this formula to $10^{-15}$ at every rule of the class with $n \le 6$ and at random ones with $n \le 9$. The natural sufficient condition, that for each $a$ and each prefix length $j$ the $H_a$-weighted sum is nondecreasing in $w_2$, fails at almost every class rule (for example 4,480 of 4,608 at $n = 6$). The weaker condition that, for each prefix length $j$, the $H_b$-mean of that sum rises with $b$ fails at the same numbers of rules for $n = 4$ to 6 (one-off check, worst step $-0.8$ at $n = 6$). So the cancellation that Claim KB needs runs across prefix lengths.

**Static index rules (proven).** Take a rule that pulls machine 1 at a node iff $u_a \ge v_b$, where $u_a = I_1(\cdot)$ of machine 1's record after $a$ results and $v_b = I_2(\cdot)$ of machine 2's record after $b$ results, with indices that do not depend on the time. Write $U_a = \min(u_0, \dots, u_a)$, $V_b = \min(v_0, \dots, v_b)$ and $V^1_b = \min(v_1, \dots, v_b)$.

*Merge lemma.* The walk from $(0, 0)$ that also uses the rule at $(0, 0)$ pulls machine 1 at each node it visits iff $U_a \ge V_b$. Every visited node has $V_b \le U_{a-1}$ and $U_a < V_{b-1}$ (with $U_{-1} = V_{-1} = +\infty$): if $u_a \ge v_b$ then $U_a \ge V_b$, because $U_{a-1} \ge V_b$ and $u_a \ge v_b \ge V_b$, and the two bounds hold at $(a + 1, b)$; if $u_a < v_b$ then $U_a \le u_a < v_b$ and $U_a < V_{b-1}$, so $U_a < V_b$, and the bounds hold at $(a, b + 1)$. So the walk takes the entries of $U$ and $V$ in merged decreasing order, ties to $U$, and $U_a$ has $`a + \#\{b : V_b > U_a\}`$ entries ahead of it. The walk from $(0, 1)$ is the same with $V^1$ in place of $V$.

*Closed form.* Suppose $u_0 \ge v_0$. Then $P_1$ is the walk from $(0, 0)$ and $P_2$ the walk from $(0, 1)$, so $`N_1(P_1) = \#\{a : a + \#\{b \ge 0 : V_b > U_a\} \le m\}`$ and $`N_1(P_2) = \#\{a : a + c(U_a) \le m - 1\}`$, where $`c(u) = \#\{b \ge 1 : V^1_b > u\}`$. Let $`\alpha = \#\{a \le m : U_a \ge v_0\}`$. For $a < \alpha$ no $V_b$ exceeds $U_a$; for $a \ge \alpha$ the count is $1 + c(U_a)$. The terms with $a \ge \alpha$ cancel, and

```math
G = \#\{a \le \alpha - 1 : a + c(U_a) \ge m\}.
```

A loss of machine 2 turned into a win raises $v_b$ from its position on when $I_2$ is swap-monotone ($`I_2(w + 1, l - 1) \ge I_2(w, l)`$). That raises $c$ and leaves $\alpha$ alone, so $G$ never falls.

*Equal starting indices.* If $u_0 = v_0$, then $U_a = v_0$ for every $a < \alpha$, so $c(U_a) = \beta$, the number of $b \ge 1$ with $v_1, \dots, v_b$ all above $v_0$, and

```math
G = (\alpha + \beta - m)^+.
```

The lag depends only on how long machine 1's index stays at or above the common start and machine 2's stays strictly above it. With both indices swap-monotone, a loss turned into a win on either machine can only lengthen these runs, so $G$ never falls in either machine, result by result.

So for every rule $[I(r_1) \ge I(r_2)]$ with one swap-monotone index, such as the Gittins index of a discounted problem at identical priors, the pathwise form, the per-x form and Claim KB all hold. The optimal rule for a fixed number of pulls compares records through an index that depends on the time, so a pathwise counterexample at identical priors cannot come from a static index rule with a common start. `long_horizons/static_index.py` ([`results/static-index.txt`](results/static-index.txt), about 30 s) matches the general closed form exactly at 436,800 stack pairs, and the equal-start form at the 235,136 of them that come from rules with equal starting indices. It finds no fall with equal starting indices (600 random rules at $n = 6$, 100 at $n = 8$). When machine 1's index starts higher, $G$ falls only in machine 1 (148 of 600 at $n = 6$), as the closed form allows. When both indices get the same time-dependent term $`T(t)\,|r|`$, with $t$ the number of pulls and $|r|$ the record size, $G$ falls in both machines (50 and 49 of 600 at $n = 6$).

**Opening runs.** Let $r_1$ be the number of pulls $P_1$ makes on machine 1 before it first switches, and $r_2$ the number $P_2$ makes on machine 2, each at most $n$. Then $N_1(P_1) \ge r_1$ and $N_1(P_2) \le n - r_2$, and $G \ge 0$, so

```math
G \ge (r_1 + r_2 - n)^+
```

for every rule of the class and every pair of stacks (proven). The opening runs read only the decisions at states where the other machine is untried. In the class, a loss turned into a win never shortens either run, by monotonicity in wins at fixed record size at those states, so the main term $(r_1 + r_2 - n)^+$ never falls, result by result, in either machine. For a static index rule with a common start there is no excess: $r_1 = \alpha$, $r_2 = 1 + \beta$, and the closed form above is the main term. In the class the excess $G - (r_1 + r_2 - n)^+$ is 0 at every rule and every pair of stacks up to $n = 6$, which is why the pathwise form holds there and the Bernstein coefficients of the lag depend only on the decisions with one machine untried. From $n = 7$, in these random samples, it is positive at some rules (46 of 600 random class rules at $n = 7$, 48 of 300 at $n = 8$, 25 of 120 at $n = 9$) and small (at most 4.3% of the total of the Bernstein coefficients), and its own Bernstein coefficients fall at every one of those rules. The script prints one case at $n = 7$, with $x = 100000$ and $y = 110000$. $P_1$ plays 1W 1L 1L, then 2W 2W 2L 2L; $P_2$ plays 2W 2W 2L 2L, then 1W 1L, then 2L, so $G = 1$ while $r_1 + r_2 = 7$. The rule's comparisons form a cycle: records (1, 1) beat the untried machine at $t = 2$, the untried machine beats (2, 2) at $t = 4$, and (2, 2) beats (1, 1) at $t = 6$. No static index makes such a cycle. So Claim KB asks that the main term's Bernstein increments, which are nonnegative, outweigh any fall of the excess; in this example the excess comes with a cycle of comparisons. `long_horizons/opening_runs.py` ([`results/opening-runs.txt`](results/opening-runs.txt), about 50 s) gives these counts. For the optimal rule just past identical priors, which is what the first-order result needs, the excess is rarer and smaller. In one-off runs it was positive at 2 of 496 random identical priors with $n$ from 8 to 14 (0 of 300 at $n = 8$, 0 of 150 at $n = 10$, 2 of 40 at $n = 12$, 0 of 6 at $n = 14$), and at the exact pathwise counterexample prior of $n = 8$ above. Its largest fall, at one step of the Bernstein coefficients in $b$, was 5.4% of the main term's rise at that step (at that counterexample prior). Random class rules come closer: up to 49.5% at $n = 10$ (40 rules). So, in these samples, a proof for the optimal rule has more room than one for the whole class.

**Cycle lemma (proven, any rule).** Fix the stacks. At a node that $P_1$ or $P_2$ visits where the two records differ, say that the record on the machine the path picks there beats the other record. If this relation has no cycle, then $G = (r_1 + r_2 - n)^+$. To see it, give the records distinct integer indices $I$ in a topological order of the relation, so that $r$ beats $s$ implies $I(r) > I(s)$, with further distinct integers for the records the paths do not compare. Let $T$ be the set of nonempty records $r$ such that a path visits the state with record $r$ on both machines and the rule picks machine 2 there. Put $I_1(r) = I(r) - \tfrac12$ for $r \in T$, $I_1(r) = I(r)$ otherwise, and $I_2 = I$. The static rule that picks machine 1 iff $I_1(r_1) \ge I_2(r_2)$ makes the same choice as the given rule at every node the two paths visit: where the records differ because the integers are distinct and follow the relation, and where they are equal by the choice of $T$. By induction on the time, its walks from machine 1 and from machine 2 are $P_1$ and $P_2$. Its starting indices are equal, because no decision is made with both records empty, so the equal-start closed form gives $G = (\alpha + \beta - m)^+ = (r_1 + r_2 - n)^+$. So a positive excess needs a cycle in the comparisons that the two paths make. For an antisymmetric rule the cycle has at least three records, since the two states with records $r$ and $s$ on swapped machines give the same verdict. `long_horizons/opening_runs.py` finds a cycle at every stack pair with a positive excess: 848 pairs at 80 random class rules with $n = 7$, 1,472 at 25 with $n = 8$, and 384 at the rule just past the identical prior of the exact counterexample. A one-off check at arbitrary rules, with no class conditions and $n$ from 2 to 9, rebuilt both paths from the static rule at 131,041 stack pairs without a cycle, with no failure.

**Fresh-arm lemma (proven, antisymmetric rules).** Say that a record beats another at time $t$ if the rule, with $t$ pulls made and the two records on the two machines, picks the machine holding it. A rule has fresh-arm transitivity (FT) if, for nonempty records $Y$ and $R$ with $|Y| + |R| \le n - 1$, $Y$ beating the untried record at time $|Y|$ and the untried record beating $R$ at time $|R|$ imply that $Y$ beats $R$ at time $|Y| + |R|$. For a rule that is antisymmetric where the records differ, FT gives $G = (r_1 + r_2 - n)^+$ at every pair of stacks. Write $x_a$ for the record of the first $a$ results of $x$, and $y_b$ for that of $y$. $P_1$ ends its opening run at the node $(r_1, 0)$, where $`x_{r_1}`$ loses to the untried record, and moves to machine 2. At a node $(r_1, b)$ with $1 \le b < r_2$ and $r_1 + b \le n - 1$, machine 2 holds $y_b$, which beat the untried record at time $b$ in $P_2$'s opening run. So FT, with $Y = y_b$ and $`R = x_{r_1}`$, and antisymmetry keep $P_1$ on machine 2. The two records differ, since $`y_b = x_{r_1}`$ would need $b = r_1$, and then the rule would pick both machines at one state with one machine untried. In the same way $P_2$, which leaves machine 2 at $(0, r_2)$, stays on machine 1 at $(a, r_2)$ for $a < r_1$. If $r_1 + r_2 \le n$, both paths reach $(r_1, r_2)$ at time $r_1 + r_2$ and agree from there, so $G = 0$. Otherwise $P_1$ ends at $(r_1, n - r_1)$ and $P_2$ at $(n - r_2, r_2)$, so $G = r_1 + r_2 - n$. So a positive excess needs an FT break at one of these nodes. A one-off check by the reviewer found no excess at 12,475 random antisymmetric rules with FT and $n$ from 3 to 6, without SWW or monotonicity. The cycle in the example above is one, with $Y = (1, 1)$ and $R = (2, 2)$. The lemma uses neither SWW nor C2. If the rule is also monotone in wins at fixed record size at the states with one machine untried, its main term never falls, so $G$ never falls in either stack and Claim KB holds for it.

Take the optimal rule just past identical priors with no tie at $v = 0$ between different records at a reachable state. It is antisymmetric at those states, and "One index for both machines" above gives the monotonicity from Berry's Theorem 5.1, since one record is empty and the sizes differ. The lemma reads only reachable states. So FT for this rule gives the first-order result at that prior and horizon. `long_horizons/opening_runs.py` checks both sides. At random class rules, all 489 with FT (of 550 at $n = 7$ and 8) have no excess. For the optimal rule, on a grid of $p$ from 0.02 to 0.98, $c$ from 0.02 to 200 and both tie rules (12,446 rules for $n$ from 4 to 14), FT never breaks for $n \le 7$. From $n = 8$ it breaks at some rules, with $p$ from 0.06 to 0.40 up to $n = 14$. The band widens with $n$: the largest $p$ with a break is 0.48 at $n = 16$, 0.60 at $n = 20$, 0.70 at $n = 24$ and 0.74 at $n = 28$, and at $p = 1/2$ FT breaks at 1, 3, 8 and 9 of 25 values of $c$ for these $n$. The script prints the shortest break at $n = 18$, $p = 0.6$, $c = 0.894$: it sits at the last decision, between $Y = (9, 2)$ and $R = (5, 1)$ (wins, losses) with means 0.8018 and 0.8031. On its own FT adds no horizon, since it held on the whole grid only for $n \le 7$, inside the proven range $n \le 11$. For long horizons a proof must bound the excess that FT breaks create. The exact formula for $\beta$ and the law of the opening runs give dynamic programs over states for $\beta$ and for the Bernstein coefficients of the main term, so long horizons need no list of stacks. The script checks both against the enumeration at $n = 8$ (largest difference $9 \times 10^{-16}$). For the optimal rule, with ties to machine 1, at $p = 0.12$, 0.2, 0.5 and 0.7 and five values of $c$ from 0.05 to 20, at $n = 12$, 20 and 28 (at $p = 0.12$ and $n = 28$ the script uses $c = 0.112$ alone), no step of $\beta$ or of the main term falls beyond rounding (least step above $-3 \times 10^{-15}$). Each fall of the excess at one Bernstein step comes with a rise of the main term at that step. The fall is small against the rise: at most 4.6% where the script uses five values of $c$, and at most 9.7% in one-off probes at $p$ from 0.03 to 0.15 and $c$ from 0.01 to 3 for $n$ from 12 to 28 (with the reviewer's probes). The 9.7% is at $n = 28$, $p = 0.12$, $c = 0.112$, which the script also prints, and there the excess is 1.6% of the total of $\beta$. The largest ratio found varies with $p$ and $c$: 8.3% at $n = 16$, 7.0% at $n = 20$, 7.5% at $n = 24$ and 9.7% at $n = 28$, so a slow rise with $n$ is possible. So in these samples the excess bound that a long-horizon proof needs has room by a factor of about 10. One-off runs with the same dynamic programs, with the sum in the formula for $\beta$ contracted in two stages, went further. At 30 priors each at $n = 32$, 36 and 40 ($p$ from 0.08 to 0.5, $c$ from 0.03 to 1.5) and 12 each at $n = 48$, 56 and 64 ($p$ from 0.08 to 0.2, $c$ from 0.1 to 0.5), no step of $\beta$ fell beyond rounding (least step above $-3 \times 10^{-15}$). The largest ratios there were 7.6%, 9.2%, 10.2%, 6.3%, 6.7% and 14.6%, the last at $n = 64$, $p = 0.08$, $c = 0.1$, where the excess is 2.0% of the total of $\beta$. [`long_horizons/long_kb.py`](long_horizons/long_kb.py) ([`results/long-kb.txt`](results/long-kb.txt), about 35 s) reaches $n = 128$ in about 300 MB: it builds the rule one layer of values at a time and stores the choices as bytes, finds the reach counts layer by layer, and does the sum for $\beta$ in two stages. It checks the rule against `per_stack.rule` at every state for $n = 12$, and $\beta$ and the main term against a listing of every pair of stacks at $n = 10$ (largest difference $2 \times 10^{-15}$). At 8 priors each for $n = 64$, 96 and 128, three fixed (the worst found above at $n = 64$, the worst at $n = 80$ in a one-off run, $p = 0.08$ and $c = 0.2$, and the worst of the one-off search at $n = 128$ below) and five random, no step of $\beta$ falls beyond rounding (least step above $-2 \times 10^{-14}$), and the largest ratios are 14.6%, 11.5% and 13.6%. A one-off random search at 53 priors with $n = 128$ ($p$ from 0.025 to 0.5, $c$ from 0.02 to 2) found no fall and a largest ratio of 14.1%. So from $n = 64$ to 128 the largest ratio found at one horizon lies between 11.5% and 15.6% in these samples (15.6% at $n = 80$, $p = 0.08$, $c = 0.2$, one-off). Whether the room lasts for every $n$ is open.

With $x$ fixed, the rule reads $w_y(b) < \psi(a, b)$ at the node with $a$ pulls of machine 1 and $b$ of machine 2. Take $`0 \le \psi(a, b) \le b + 1`$, where $0$ means that no value of $w_y$ picks machine 1. The four moves that $U$ is closed under give the shape of $\psi$. Adding a loss to machine 2 gives $\psi(a, b + 1) \ge \psi(a, b)$. Removing a win from it gives $\psi(a, b) \ge \psi(a, b + 1) - 1$. Adding a win to machine 1 gives $\psi(a + 1, b) \ge \psi(a, b)$ after a win, and removing a loss from it gives $\psi(a + 1, b) \le \psi(a, b)$ after a loss. So $`\psi(a, b + 1) - \psi(a, b) \in \{0, 1\}`$, and each decision compares two walks in $b$ with steps 0 or 1.

**The quadrant flip in two parts.** For $\theta_1, \theta_2 \ge 1/2$, write $g$ for $g_v$ and split

```math
g(\theta) - g(1 - \theta) = \big[g(\theta_1, \theta_2) - g(\theta_1, \tfrac12)\big] + \big[g(1 - \theta_1, \tfrac12) - g(1 - \theta_1, 1 - \theta_2)\big] + \big[g(\theta_1, \tfrac12) - g(1 - \theta_1, \tfrac12)\big].
```

The first two brackets are nonnegative if $g$ never falls as $\theta_2$ grows. In the third, machine 2 is a fair coin. Then $g(\cdot, \frac12)$ is a polynomial of degree at most $n$ in $\theta_1$. Its Bernstein coefficient $b_a$ is the mean of $N_1(\pi_1) - N_1(\pi_2)$ over machine 1 result strings of length $n$ with $a$ wins, with machine 2 fair. Pairing $a$ with $n - a$ gives

```math
g(\theta_1, \tfrac12) - g(1 - \theta_1, \tfrac12) = \sum_{a > n/2} \binom{n}{a} \big(b_a - b_{n-a}\big) \big(\theta_1^a (1 - \theta_1)^{n-a} - \theta_1^{n-a} (1 - \theta_1)^a\big),
```

and the last factor is nonnegative for $\theta_1 \ge 1/2$. So the quadrant flip follows from two statements:
- monotonicity of $g$ in $\theta_2$;
- the **level-pair inequality** $b_a \ge b_{n-a}$ for $a > n/2$. With machine 2 fair, strings with more wins than losses on machine 1 give a longer mean lag than strings with those counts swapped.

One-off runs, not in any script, tested these two statements and related ones. `spread.py` also tests both statements in floating point at 1,000 random priors with $3 \le n \le 22$: monotonicity in $\theta_2$ on an $81 \times 81$ grid, and the level-pair inequality at the 491 priors with $p = 1/2$. Both had 0 failures.
- In floating point, $g$ never fell in $\theta_2$ at 19,854 random priors, at any mean. In $\theta_1$ it fell at 43% of them.
- In exact rational arithmetic, the level-pair inequality held at 3,287 random priors with $n \le 9$ under the tie rule of the script, and at 1,430 with $n \le 10$ under the rule that pulls machine 1 only when $D > 0$.
- Every Bernstein coefficient of $g(\theta) - g(1 - \theta)$ on the quadrant was nonnegative at 7,129 rational priors with $n \le 9$, under both tie rules, in exact arithmetic. Such a certificate proves the quadrant flip at its prior, but the code is not in this repository, so count these runs as evidence only.
- The flip does not hold string by string. With both strategies reading the same strings, $N_1(\pi_1) - N_1(\pi_2)$ minus its value on the flipped strings is not monotone in machine 1's results from $n = 4$ on.

**Monotonicity in $\theta_2$, one stack at a time.** Let both strategies read the same stacks. The stack $x$ holds machine 1's results in the order they are drawn, $y$ holds machine 2's, and each holds $n - 1$ results. Write $G(x, y) = N_1(\pi_1) - N_1(\pi_2)$. Then $`g(\theta) = \mathrm{E}_\theta\, G`$, with independent Bernoulli($\theta_1$) entries in $x$ and Bernoulli($\theta_2$) entries in $y$. Turning one loss in $y$ into a win can lower $G$. At $n = 8$, $p = 0.308$, $s_1 = 0.777$ and $s_2 = s_1 + 0.00971$ under the rule $D \ge 0$ that happens for 256 choices of $x$, $y$ and the loss. The following form averages over the position of the loss.

> **Per-x form.** For each $x$, the mean $M(x, b)$ of $G(x, y)$ over the stacks $y$ with $b$ wins never falls as $b$ grows.

It gives the monotonicity of $g$ in $\theta_2$. Given $x$, the number of wins in $y$ is binomial, $g$ averages $M(x, b)$ over it, and the binomial rises stochastically with $\theta_2$. Take a uniform $y$ with $b$ wins and turn a uniform one of its losses into a win. The result is a uniform $y$ with $b + 1$ wins. So the per-x form says that at each $x$ and $b$, the change in $G$, summed over these pairs of a stack and a loss, is nonnegative.

> **Lemma A.** If one loss in $y$ becomes a win, the number of machine 1 pulls does not rise, for either strategy and under either tie rule.

*Proof.* Say the loss is $y_k$. A decision taken after $a$ pulls of machine 1 and $b$ of machine 2 depends on $x_1, \dots, x_a$ and $y_1, \dots, y_b$. So the change touches only decisions with $b \ge k$. At those, machine 2's record has one more win and one less loss, with the same number of pulls left. By Berry's Theorem 5.1, used twice (a pseudo-win added to machine 2, a pseudo-loss removed), $D$ does not rise, so the new rule pulls machine 1 only where the old one does, under either tie rule. Let $a(t)$ and $a'(t)$ count the machine 1 pulls among the first $t$ pulls before and after the change. Each strategy takes the same first pull before and after the change. If $a(t) = a'(t)$, the two runs have pulled each machine equally often, so they face the old and the new rule at the same point. A machine 1 pull in the new run then forces one in the old: $a(t + 1) \ge a'(t + 1)$. If $a(t) > a'(t)$, then $a(t + 1) \ge a(t) \ge a'(t) + 1 \ge a'(t + 1)$. So $a(n) \ge a'(n)$. $\square$

Let $J_1$ and $J_2$ count the machine 2 results that $\pi_1$ and $\pi_2$ use, which are the machine 2 pulls among the first $n - 1$. After $t$ pulls, $\pi_1$ has pulled machine 1 at least as often as $\pi_2$. The difference starts at 1 and moves by at most 1 per pull, and once it is 0 the two runs coincide. So $J_1 \le J_2$. Change $y_k$ from a loss to a win.
- If $J_2 < k$, neither strategy uses $y_k$ and $G$ is unchanged.
- If $J_1 < k \le J_2$, only $\pi_2$ uses it. The change in $G$ is minus the change in $N_1(\pi_2)$, which is nonnegative by Lemma A.
- If $k \le J_1$, both use it, and the change in $G$ is the difference of two changes that are each at most 0.

So the per-x form follows from the **both-read inequality**: at each $x$ and $b$, the change in $G$, summed over the stacks $y$ with $b$ wins and the losses $y_k$ with $k \le J_1$, is nonnegative. Every fall of $G$ comes from this third case.

[`long_horizons/per_stack.py`](long_horizons/per_stack.py) enumerates every pair of stacks and every such change, under both tie rules, at equal means with $s_1 \le s_2$ ([`results/per-stack.txt`](results/per-stack.txt), about 20 s). It covered 1,000 rules with $n \le 10$ and 300 rules with small $s_1$ and $s_2$ just above $s_1$. Lemma A, the per-x form and the both-read inequality had 0 failures there. $G$ itself fell at single changes in 6 of the 300 targeted rules. One-off runs found no failure of the per-x form in 2,306 further rules with $n \le 11$, or of the both-read inequality in 1,458 rules with $n \le 12$. The per-x form uses more than Berry's Theorem 5.1 and the rule to stay with a winner: in one-off runs, random rules with both properties broke it at 1,281 of 4,497. The both-read inequality also needs the hypotheses $p \ge q$ and $s_1 \le s_2$. With equal means $p = 0.1351$ and $s_1 = 36.75 > s_2 = 6.85$, it fails at $n = 4$ for 16 pairs $(x, b)$. With $p = 0.4486 < q = 0.4599$, $s_1 = 67.6$ and $s_2 = 87.9$, it fails at $n = 3$ for 4 pairs. `per_stack.py` shows both in floating point, and a one-off run in exact arithmetic gave the same counts. So a proof has to use how the two means and the two amounts of data compare, beyond what Berry's Theorem 5.1 gives. It also has to average over the position of the change. At the $n = 8$ prior above, the change in $G$ summed over $k$ alone, at one pair of stacks $(x, y)$, is negative for 128 pairs (one-off run, floating point).

**The per-x form fails at long horizons.** It is false for the optimal rule just past identical priors, the rule the first-order result needs. At $n = 24$, $p = 0.15$ and $c = 0.26$, with the decisions of $v = 10^{-7} c$ and either tie rule, the stack $x = 10110111011101110000110$ (14 wins) has $M(x, 18) < M(x, 17)$, by $1.155 \times 10^{-2}$, over all $2^{23}$ stacks $y$. For this $x$ the chance form $`\mathrm{E}_{\theta_2} G(x, y)`$ still rises. At $n = 28$, $p = 0.12$ and $c = 0.112$, the stack $x = 101111011011011100001110101$ (17 wins) breaks the chance form too: $`\mathrm{E}_{\theta_2} G(x, y)`$ is 1.71721 at $\theta_2 = 0.8$ and 1.70129 at $\theta_2 = 0.9$. At both priors $|D| \ge 1.2 \times 10^{-5}$ at $v = 0$ at every state whose two records differ, far above the shift from $v$, and in one-off runs perturbations up to $v = 10^{-3} c$ at $n = 24$ and $v = 10^{-4} c$ at $n = 28$ left the numbers unchanged. A one-off hill-climb over $x$ found the two stacks. `per_stack.py` recomputes them, the first by listing every $y$ and the second by forward chances over the nodes, which it checks against the listing at $n = 9$. Claim KB holds at both priors up to rounding (one-off dynamic program at $n = 24$; `opening_runs.py` prints $n = 28$), so there the average over $x$ makes up for what one stack breaks. The same holds with $y$ fixed: by the swap identity, the mean over $x$ for a fixed $y$ under the decisions of $v$ is $M$ for a fixed stack under those of $-v$, and the reviewer's run at $v = -10^{-7} c$ gave the same numbers. So neither the per-x form nor the both-read inequality, which implies it, can carry a proof for long horizons: a proof must average over both stacks.

**Counting form.** Call a lattice path of $n - 1$ steps from $(0, 0)$ *self-confirming* if the decision at each node it reaches repeats the step that led there. A step that adds a machine 1 pull must land on a node where the rule pulls machine 1. A step that adds a machine 2 pull must land on a node where the rule pulls machine 2.

> **Lemma P.** $G(x, y)$ is the number of self-confirming paths.

*Proof.* For a node $w$ with at least one pull left, let $L(w)$ be the number of machine 1 pulls from $w$ to the horizon when the next pull is on machine 1, minus that number when the next pull is on machine 2. The rule makes every later pull. Then $G = L(0, 0)$, and $L(w) = 1$ when one pull is left. Otherwise write $w_1 = w + (1, 0)$ and $w_2 = w + (0, 1)$.
- If the rule pulls machine 2 at $w_1$ and machine 1 at $w_2$, both runs pass through $w + (1, 1)$ after one pull of each machine, so $L(w) = 0$.
- If it pulls machine 1 at both, the run that starts on machine 2 passes through $w_1 + (0, 1)$, so $L(w) = L(w_1)$. Likewise $L(w) = L(w_2)$ if it pulls machine 2 at both.
- If it pulls machine 1 at $w_1$ and machine 2 at $w_2$, the sum $L(w_1) + L(w_2)$ adds and subtracts the run from $w + (1, 1)$, so $L(w) = L(w_1) + L(w_2)$.

So in every case $L(w)$ is $L(w_1)$ if the rule pulls machine 1 at $w_1$, plus $L(w_2)$ if it pulls machine 2 at $w_2$. Unrolling this from $(0, 0)$ counts the self-confirming paths. $\square$

So $g(\theta)$ is the expected number of self-confirming paths. Turning a loss $y_k$ into a win changes decisions only at nodes with $b \ge k$, and, as in the proof of Lemma A, only from machine 1 to machine 2. So it can break machine 1 steps into those nodes and create machine 2 steps into them. In these terms the per-x form says that, at fixed $x$, the mean number of self-confirming paths over the stacks $y$ with $b$ wins never falls as $b$ grows. `per_stack.py` checks Lemma P against the two runs at every pair of stacks, for the equal-means rules with $s_1 \le s_2$ and $n \le 8$ above, and found no mismatch.

**Checks.** [`long_horizons/spread.py`](long_horizons/spread.py) tests these statements in floating point ([`results/spread.txt`](results/spread.txt), 60 s). The record form of $\Phi$ matched a central difference of $\widetilde D$ to a relative $1.1 \times 10^{-7}$ at 300 random priors with $n \le 16$. $\Phi$ was positive at all 3,000 random priors with $n \le 30$, half of them at $p = 1/2$, and its least ratio to the sum of the absolute values of its terms was $1.2 \times 10^{-2}$. A local search from 80 starts with $n \le 24$ brought that ratio down to $2.6 \times 10^{-3}$, at $n = 21$, $p = 0.086$, $s_1 \approx 10^{-4}$ and $s_2 = 0.053$. One-off runs found no negative value at 26,432 more random priors and in 829 more searches, up to $n = 36$.

**Long horizons.** Write $g_v$ in Bernstein form, $`g_v(\theta) = \sum_{a,b} \beta_v[a, b]\, B_a(\theta_1)\, B_b(\theta_2)`$ with $`B_a(\theta) = \binom{n-1}{a} \theta^a (1 - \theta)^{n-1-a}`$. Then $`\Phi(v) = \sum_{a,b} \beta_v[a, b]\, K[a, b]`$, where $K[a, b]$ is the mean of $`(\theta_1 - \theta_2)(\ell(\theta_2) - \ell(\theta_1))\, B_a(\theta_1)\, B_b(\theta_2)`$ under the two priors. Each piece is a ratio of Beta functions, times a difference of digammas where $\ell$ enters, since the mean of $\log\theta$ under $\mathrm{Beta}(\alpha, \beta)$ is $\psi(\alpha) - \psi(\alpha + \beta)$. [`long_horizons/long_spread.py`](long_horizons/long_spread.py) ([`results/long-spread.txt`](results/long-spread.txt), about 50 s) computes $\beta_v$ with the layered programs of `long_kb.py`, for the optimal rule at $s_1 = c - v$ and $s_2 = c + v$. It matches the record form of `spread.py` to a relative $3 \times 10^{-13}$ at 12 random priors with $n \le 14$. With $p$ uniform on $[0.02, 0.98]$, $\log_{10} c$ uniform on $[-1.5, 2.3]$ and $v/c$ uniform on $[0.005, 0.98]$, $\Phi$ was positive at all 300 draws with $n = 48$, 60 with $n = 64$, 15 with $n = 96$ and 8 with $n = 128$. The least ratio of $\Phi$ to the sum of the absolute values of its terms $`\beta_v[a, b]\, K[a, b]`$ was $0.10$, $0.14$, $0.16$ and $0.51$. These terms cancel less than those of the record form, so the ratios do not compare with the ones under **Checks**: at $n = 48$, $p = 0.044$, $c = 0.049$ and $v/c = 0.762$, the reviewer found 0.10 in this form and 0.0021 in the record form. One-off runs with the same programs found $\Phi > 0$ at 2,006 more draws with $n = 48$, 232 with $n = 64$, 51 with $n = 96$ and 20 with $n = 128$ (least ratio $0.076$). One-off local searches, 474 at $n = 32$ and 223 at $n = 48$, brought the ratio down to about $10^{-6}$, only by driving $c$ below $10^{-4}$ and $p$ below 0.005, where both priors put almost all their weight near 0 and 1. They found no negative value. So the claim that implies the conjecture held, in these floating-point samples, up to $n = 128$.

**Main term and excess along the path.** Replace $\beta_v$ by the Bernstein coefficients of the main term $(r_1 + r_2 - n)^+$ of **Opening runs** above, with $r_1$ and $r_2$ the opening runs of the optimal rule at $s_1 = c - v$ and $s_2 = c + v$. Call the result $\Phi_{\text{main}}$, and $\Phi - \Phi_{\text{main}}$ the excess. The split is an identity and needs no bound on the lag. In floating point, `long_spread.py` finds no negative $\Phi_{\text{main}}$ at any draw above or at 400 random priors with $4 \le n \le 16$. The excess was negative at 12, 2, 0 and 0 of the draws with $n = 48$, 64, 96 and 128, and at 24 of the 400. There it took at most 11.0% of $\Phi_{\text{main}}$ at $n = 48$, and 71.1% at $n = 11$, $p = 0.215$, $c = 12.97$, $v/c = 0.963$. A one-off local search found 83.3% at $n = 19$, $p = 0.225$, $c = 17.6$, $v/c = 0.987$, so the excess grows where machine 1 has almost no data. In one-off runs with $n \le 21$ and 300 priors each, $\Phi_{\text{main}}$ stayed nonnegative when machine 1 kept its optimal opening boundary and machine 2's was replaced by a random boundary with stay-with-a-winner, by "never leave" or by "leave at once". It also stayed nonnegative when machine 1 instead stayed exactly while its posterior mean was at least $p$, with machine 2 random. It went negative at 51 of 300 priors with machine 1's boundary random and machine 2's optimal, and at 117 and 18 of 300 with machine 1's optimal boundary moved up or down by one win and machine 2's random. So in these samples $\Phi_{\text{main}} \ge 0$ held for machine 1's optimal boundary and for its mean-threshold boundary against each machine-2 boundary tried, and failed for other machine-1 boundaries. Neither $\Phi_{\text{main}} \ge 0$ nor a bound on the excess is proven.

**A scale-free margin.** By **In terms of the advantage** above, where $D > 0$ the claim says that $`R = \Phi / \big(D\,(\bar\ell(s_2) - \bar\ell(s_1))\big) \ge 0`$. Also $`R = 1 + D' / \big(D\,(\bar\ell(s_2) - \bar\ell(s_1))\big)`$, so $R \ge 1$ wherever $D$ rises along the path. One-off local searches over $(p, s_1, s_2)$ found $D$ falling, with least $R$ of 0.196, 0.128, 0.095, 0.062 and 0.046 at $n = 16$, 24, 32, 48 and 64. So $nR$ stayed between 2.97 and 3.14. At these points $s_1$ lies between $2.3/n$ and $2.6/n$, $s_2$ between about $n$ and $2.4n$, and $p$ between 0.02 and 0.09. With $s_1 \ge 0.5$ the searches found 0.30 and 0.18 at $n = 16$ and 32, and with $s_1 \ge 2$ they found 0.65 and 0.44. $\Phi$ jumps where the optimal rule changes, and at four of the nine points the searches end next to such a jump: random changes of up to 0.1% in the parameters cross it, and $R$ is about 1.1 on the other side. `long_spread.py` evaluates $R$ at the nine points. No search found $R < 0$, but the margin shrank as $n$ grew, so at the $n$ tested a proof of the claim has to be accurate to order $1/n$ in this corner. The corner has small $s_1$. Step 20 proves the conjecture for $s_1 \le s_0$, and a path to a pair with $s_1 > s_0$ never enters $s_1 \le s_0$, so the claim is needed only where $s_1 > s_0$. Step 20 gives no value of $s_0$, though.

**The one-armed limit.** Let $s_2 \to \infty$ at fixed $s_1$. Machine 2's prior tends to a point mass at $p$. Each strategy's expected number of wins is a polynomial in $\theta_2$, so $Q_1$ and $Q_2$, maxima of finitely many such means, converge, and $D_n(A, B)$ tends to $D^{(1)}_n(s_1)$: the advantage of pulling machine 1 first when machine 2 is known to pay with chance $p$. Write $`W(s) = Z(s)\,e^{-s\ell(p)}`$.

> **Lemma (one-armed limit, proven).** If the spreading claim holds, then $`W(s)\, D^{(1)}_n(s)`$ never rises as $s$ grows, for every $n$ and $p$. Call this conclusion (OA). It is tested, and proven only in the cases at the end of this step.

*Proof.* The claim makes $\widetilde D$ nondecreasing along each path. For $s_1' < s_1$ and large $c$, the path of total $2c$ passes through $(s_1, 2c - s_1)$ and later through $(s_1', 2c - s_1')$, so

```math
Z(s_1')\, Z(2c - s_1')\, D_n(A_{s_1'}, B_{2c - s_1'}) \ge Z(s_1)\, Z(2c - s_1)\, D_n(A_{s_1}, B_{2c - s_1}).
```

Since $(\log Z)' = \bar\ell$ and $\bar\ell(s) \to \ell(p)$ as $s \to \infty$, $Z(s + \delta)/Z(s) \to e^{\delta \ell(p)}$. Divide by $Z(2c - s_1)$ and let $c \to \infty$: $`Z(s_1')\, e^{(s_1 - s_1')\ell(p)}\, D^{(1)}_n(s_1') \ge Z(s_1)\, D^{(1)}_n(s_1)`$. Multiply by $e^{-s_1 \ell(p)}$. $\square$

(OA) is a statement about a bandit with one unknown arm. For $n \ge 2$, where $D^{(1)}_n > 0$ and the derivative exists, it says $`R^{(1)} = 1 - (\log D^{(1)}_n)'(s) / (\ell(p) - \bar\ell(s)) \ge 0`$, the formal limit of $R$ above, and $\ell(p) - \bar\ell(s) > 0$ by Jensen's inequality. As in the spreading identity, $`W(s)\, D^{(1)}_n(s) = \int (\theta - p)\, g(\theta)\, e^{-s\,\mathrm{KL}(p \| \theta)}\, \frac{d\theta}{\theta (1 - \theta)}`$, with $`\mathrm{KL}(p \| \theta) = \ell(p) - \ell(\theta)`$ and $g$ the lag in pulls of machine 1. So (OA) says $`\mathrm{E}\big[(\theta - p)\,\mathrm{KL}(p \| \theta)\, g(\theta)\big] \ge 0`$ under $\mathrm{Beta}(ps, (1-p)s)$, where $D^{(1)}_n \ge 0$ says $`\mathrm{E}[(\theta - p)\, g(\theta)] \ge 0`$. The weight $`(\theta - p)\,\mathrm{KL}(p \| \theta)`$ has mean 0, is negative below $p$ and positive above, so every tail $`\mathrm{E}[\,\cdot\,; \theta > t]`$ is nonnegative, and (OA) would follow if $g$ never fell. It does fall: in one-off runs, at 39 of 200 random $(n, p, s)$, by up to 0.066. In martingale form, let $\tau$ and $\tau'$ count the machine 1 pulls of the two optimal strategies, so $`g = \mathrm{E}_\theta[\tau - \tau']`$, and let $m_t$, $S_t$ and $L_t$ be the posterior mean, concentration and mean of $\ell$ after $t$ results of machine 1. Then (OA) reads

```math
\sum_{t \ge 0} \mathrm{E}\Big[(m_t - p)\, c_t\, \big(1\{t < \tau\} - 1\{t < \tau'\}\big)\Big] \ge 0, \qquad c_t = \ell(p) - L_t + \frac{1}{S_t},
```

and $D^{(1)}_n \ge 0$ is the same sum with $c_t = 1$. This holds because $`\tau - \tau' = \sum_t (1\{t < \tau\} - 1\{t < \tau'\})`$, each event depends only on the first $t$ results, and given those results the posterior mean of $`(\theta - p)\,\mathrm{KL}(p \| \theta)`$ is $`(m_t - p)\, c_t`$, by $\mathrm{Cov}(\theta, \ell(\theta)) = (p - m_t)/S_t$ as above. Here $c_t \ge 1/S_t > 0$, since $L_t \le \ell(m_t) \le \ell(p)$. The step from the second to the first is open in general; *Two martingales* at the end of this step proves it under a condition on the records where the two rules part.

[`long_horizons/one_armed.py`](long_horizons/one_armed.py) ([`results/one-armed.txt`](results/one-armed.txt), about 2 minutes) computes $D^{(1)}_n$ by a dynamic program. It agrees with the two-armed $D_n$ at $s_2 = 10^5$ to $4 \times 10^{-8}$ at three priors. (OA) held on grids of 300 values of $s$ at 60 random $(n, p)$ with $3 \le n \le 40$. One-off local searches over $(p, s)$ found least $R^{(1)}$ with $nR^{(1)}$ equal to 3.22, 3.05, 2.97, 2.93 and 2.90 at $n = 16$, 32, 64, 128 and 256, and 2.88 at $n = 512$ (a scan in $s$ at $p = 0.0713$), at $sn$ between 2.34 and 2.65 and $p$ between 0.03 and 0.08. The script evaluates $R^{(1)}$ at these points. At $n = 16$, 32 and 64 the least two-armed $R$ found above lies within 3% of the one-armed one, and at the point $n = 48$, $p = 0.1$, $s_1 = 1.02$ the one-armed value is 0.298 against 0.295 at $s_2 = 159$. So in these searches the claim is tightest near the one-armed limit, and there the margin falls like $2.9/n$ without reaching 0.

**Why the corner margin is of order $1/n$** (heuristic, leading order). As $s \to 0$, $W(s) = (1 + O(s))/(p(1-p)s)$, so near $s = 0$ (OA) says that $D^{(1)}_n(s)/s$ never rises, up to a factor $1 + O(s)$. The small margins sit in a thin window of $s$ where the rule for horizon $n$ pulls machine 1 again after a first loss and the rule for horizon $n - 1$ does not. At $n = 64$ and $p = 0.0734$ the window is about $2.46 < sn < 2.50$. Outside it $R^{(1)}$ is about 1.03, and inside it about 0.047. Let $v(s)$ be the value of that second pull over quitting at the record (0, 1). A loss drives the posterior toward 0 as $s \to 0$, so $v(0+) = -p$, and $v$ rises through 0 at the window's left end. In the window $D^{(1)}_n$ equals $(1-p)(p + v(s))$ up to an offset of about $-0.0025$ that barely moves, and $p + v(s)$ grows almost in proportion to $s$. So $D^{(1)}_n/s$ stays nearly constant there (1.705 to 1.704), and $R^{(1)}$ vanishes to leading order. The margin of about $2.9/n$ comes from the next order. A proof in this corner would expand $p + v(s)$ and the remaining records to that order, with $s = c/n$ and $n \to \infty$. The script prints these numbers at five values of $s$.

**The next order** (heuristic). After a first loss, a win makes the posterior $\mathrm{Beta}(ps + 1, (1-p)s + 1)$, close to uniform. A second loss makes quitting optimal: the script checks this inside the window. So $`p + v(s) = m\,(1 + G(s))`$, with $m = ps/(1 + s)$ and $G(s)$ the gain over the known arm of an unknown arm with that posterior and $n - 2$ pulls left. Assume that the branch after a first win changes $`R^{(1)}`$ only at lower order. With $`W(s) = (1 - s\ell(p) + O(s^2))/(p(1-p)s)`$ and $\ell(p) - \bar\ell(s) = 1/s + O(1)$, this gives $`R^{(1)} = s\,\big(1 + \ell(p) - G'(s)/(1 + G(s))\big)`$ up to $o(1/n)$. As $n \to \infty$ with $s = c/n$, $`G/n \to g_0 = \mathrm{E}_U[(\theta - p)^+] = (1-p)^2/2`$ and $`G'/n \to g_1 = \mathrm{Cov}_U((\theta - p)^+, \ell(\theta))`$, with $U$ uniform. The window sits where $v = 0$, at $s = 1/G$, so $`sn \to 2/(1-p)^2`$. Since $`1 + \ell(p) - g_1/g_0 = \ell(p) - \mathrm{E}_\mu[\ell(\theta)]`$ for the law $\mu$ with density $`2(\theta - p)/(1-p)^2`$ on $(p, 1)$,

```math
nR^{(1)} \to \frac{2}{(1-p)^2}\, \mathrm{E}_\mu\big[\mathrm{KL}(p \,\|\, \theta)\big] > 0 .
```

The limit equals 4 at $p = 1/2$ and is least, 2.865, at $p = 0.082$. `corner_limit` and `window` in `one_armed.py` compare it with the window found by bisection at $n = 128$ and 256. At $p = 0.0713$ the window's left end sits at $sn = 2.384$ and 2.352 (limit 2.319), with $`nR^{(1)} = 2.928`$ and 2.899 (limit 2.866). At $p = 1/2$ these are 8.98 and 8.56 (limit 8) and 4.78 and 4.44 (limit 4). At $p = 0.2$ they are 3.25 and 3.19 (limit 3.125) and 3.11 and 3.05 (limit 2.963). The steps shrink as $n$ doubles, toward the limits. So the least margin of about $2.9/n$ found in the searches matches this formula, and if that assumption holds, the leading term of $R^{(1)}$ in the window is positive. A proof would need the first-win branch and the error terms.

**Fixed $s$.** As $n \to \infty$ at fixed $s$, the extra pull should be worth $\mathrm{E}[\max(\theta, p)]$, so $D^{(1)}_n(s)$ should tend to $\mathrm{E}_s[(\theta - p)^+]$. For that limit (OA) holds outright: $`W(s)\,\mathrm{E}_s[(\theta - p)^+] = \int_p^1 (\theta - p)\, e^{-s\,\mathrm{KL}(p \| \theta)}\, \frac{d\theta}{\theta(1 - \theta)}`$, and the integrand falls in $s$. The approach is not uniform, though. At $s = 1$ the least $R^{(1)}$ found on a grid of 800 values of $p$, refined near the five lowest, is 0.334, 0.234 and 0.164 at $n = 32$, 64 and 128 in the script, and 0.114 at $n = 256$ in a one-off run, at $p$ from 0.014 to 0.023. So $`\sqrt n\, R^{(1)}`$ is 1.89, 1.88, 1.86 and 1.83. Each minimum sits in a window where the rule for horizon $n$ keeps pulling through one more loss in a row from the start than the rule for horizon $n - 1$: 4 against 3 at $n = 32$, 6 against 5, 9 against 8, and 13 against 12 at $n = 256$. That is the corner's window with a run of losses in place of one loss, and in these four cases the run grew about like $\sqrt n$. So at $s = 1$ the margin seems to tend to 0, about like $1.8/\sqrt n$, and if that holds, a proof of the spreading claim where $s_1 > s_0$ would need that precision. The two-armed margins with $s_1 \ge 1$ found in one-off searches, 0.29 and 0.22 at $n = 32$ and 64, roughly fit the same rate.

**One law for the least margin.** The same search at other values of $`s`$, on a log grid of 600 values of $`p`$ from $`2 \times 10^{-4}`$ refined near the five lowest, gives at $`n = 64`$ and 128 a least $`R^{(1)}`$ with $`\sqrt{n/s}\,R^{(1)}`$ between 1.69 and 1.90 for $`s`$ from 0.1 to 30. The corner minima of the searches above give 1.88 to 1.98. So the least margin found is within about 10% of $`1.86\sqrt{s/n}`$ over almost four decades of $`s`$, and the corner sits at the low end of the same law, $`s \approx 2.4/n`$, where $`1.86\sqrt{2.4}/n = 2.88/n`$. The law needs $s$ well below $n$. In a one-off search on 400 values of $p$, $`\sqrt{n/s}\,R^{(1)}`$ is 1.65 to 1.72 at $s = n/2$ ($n = 32$, 64 and 128) and 1.45 to 1.58 at $s$ close to $n$ ($n = 9$, 19, 32 and 64), while $`R^{(1)}`$ itself stays above 1.16. Several of these minima sit at the smallest $p$ on the grid, $`2 \times 10^{-4}`$; at $n = 19$ and 32 the margin there is within 0.01 of its limit as $p \to 0$. At fixed $`s`$ the minima sit at $`ps`$ between 0.014 and 0.048, so machine 1 has almost no pseudo-wins. Steps 18 and 19 prove the conjecture for small $`p`$ at each bounded range of $`s_1`$, with no explicit threshold, so it is unknown whether these windows lie inside that region. The searches run on grids in floating point and can miss thinner windows.

**A Poisson limit.** The law depends on $`n/s`$, and the minima sit at small $`a = ps`$. Fix $`x = n/s`$ and $`a`$ and let $`s`$ grow, so that $`p = a/s \to 0`$. The prior of $`s\theta`$ tends to a Gamma law with shape $`a`$ and rate 1, the wins of machine 1 form a Poisson process, at the unknown rate $`\lambda = s\theta`$, in the time $`t = (\text{pulls})/s`$ on $`[0, x]`$, and the known arm has rate $`a`$. With no win by time $`t`$ the posterior mean rate is $`a/(1 + t)`$. A rough balance of the cost of waiting against the gain after a first win gives the length of that first run, $`t \approx \sqrt{1 + x} - 1`$, about $`\sqrt{sn}`$ pulls; the measured runs at $`s = 1`$ ($`n = 32`$ to 256) are 13 to 16% shorter. In the script, at fixed $`x`$ the margin away from the windows converges as $`s`$ grows: at $`x = 16`$, $`R^{(1)}`$ at $`a = 0.03`$ and 0.1 stays within 0.05 for $`s = 1`$ to 8 (at $`s = 8`$ a window sits at $`a = 0.01`$). In these runs the windows do not fade, though they move in $`a`$ as $`s`$ grows: at $`x = 16`$ the least $`R^{(1)}`$ sits at $`a = 0.13`$, 0.076, 0.051 and 0.012 for $`s = 1`$, 2, 4 and 8. Their depth appears to settle, at about 0.48 at $`x = 16`$, and it is 0.24 at $`x = 64`$ and 0.114 at $`x = 256`$ for the two values of $`s`$ run, close to $`1.86/\sqrt x`$. So at the $`s`$ tested the tight cases of (OA) are lattice windows, where the longer rule's first run is one pull longer, and their depth appears to depend on $`x`$ alone. This is a heuristic picture from floating-point grids, not a proof.

**Two arms.** The spreading claim itself, with machine 2 unknown, shows the same windows once $`s_2`$ is large. At $`s_1 = 1`$ and $`n = 32`$, a grid of 29 values of $`s_2`$ from 20 to 300 and 80 values of $`p`$ from 0.005 to 0.1 finds no window up to $`s_2 \approx 36`$, where the least $`R`$ is about 1.15 to 1.21 (rows of a one-off run on the same grid; the script prints only the least). A window opens near $`s_2 = 37`$, and the margin is least just inside the $`s_2`$ where it opens, so the script bisects that edge for 13 values of $`p`$ near the best grid point. The least found is $`R = 0.284`$ at $`s_2 = 36.98`$ and $`p = 0.0222`$. As $`s_2`$ grows the least $`R`$ rises to the one-armed 0.334. At $`n = 64`$ the least found is 0.1975 at $`s_2 = 78.7`$ and $`p = 0.0226`$, and a one-off run of the edge bisection at $`n = 128`$ found 0.1396 at $`s_2 = 155.2`$ and $`p = 0.0163`$. So $`\sqrt{n/s_1}\,R`$ is 1.61, 1.58 and 1.58: it levels off near 1.58. In these searches the two-armed least margin follows the same $`1/\sqrt n`$ law with a constant about 15% below the one-armed 1.86, at $`s_2`$ about 1.2 times $`n s_1`$. In one-off runs of the same search at $`n = 32`$, $`\sqrt{n/s_1}\,R`$ is 1.82, 1.74 and 1.89 at $`s_1 = 0.3`$, 3 and 10, against one-armed values of 1.85, 1.95 and 1.90 at those $`s`$, and at $`s_1 = 3`$ and $`n = 64`$ it is 1.69 (0.3665 at $`s_2 = 140`$, $`p = 0.0102`$). So the two-armed margin falls furthest below the one-armed one at $`s_1`$ between 1 and 3, and at $`s_1 = 3`$ its constant falls from 1.74 to 1.69 between $`n = 32`$ and 64. The searches run on grids in floating point.

**Any mean at least $`p`$.** Write $`U_h(a, b) = V_h(a, b) - hp`$ for the gain of $`h`$ pulls over the known arm, $`W(a, b) = B(a, b)\,p^{-a}(1 - p)^{-b}`$ and $`E_h = W\,(U_h - U_{h-1})`$. On the line of mean $`p`$, $`E_n = W D^{(1)}_n`$, so (OA) says $`E_n`$ never rises along the direction $`(p, 1 - p)`$ there. Claim E+ (tested, unproven) says the same at every prior with mean $`m \ge p`$ and every $`h \ge 1`$. At $`h = 1`$ it holds: $`E_1 = W\,(m - p)`$, and both factors are nonnegative and nonincreasing along the direction. The derivative of $`W`$ there is minus the integral of $`\mathrm{KL}(p \| \theta)`$ against the weight that defines $`W`$, and $`m - p = s(m - p)/s`$. A move along $`(p, 1 - p)`$ keeps $`s(m - p)`$ fixed, so it stays on one side of $`p`$. Half of an induction is proven. If $`m \ge p`$, both rules pull the unknown arm first: once the known arm is optimal it stays optimal, so pulling it first gains 0, while pulling the unknown arm first gains at least $`m - p`$ (ties go to the unknown arm). So $`U_h - U_{h-1}`$ at $`(a, b)`$ is $`m`$ times its value one horizon down at $`(a + 1, b)`$ plus $`1 - m`$ times its value one horizon down at $`(a, b + 1)`$. Since $`W(a, b)\,m = p\,W(a + 1, b)`$ and $`W(a, b)(1 - m) = (1 - p)\,W(a, b + 1)`$,

```math
E_h(a, b) = p\,E_{h-1}(a + 1, b) + (1 - p)\,E_{h-1}(a, b + 1), \qquad m \ge p,\ h \ge 2.
```

The weights are constants, so the derivative along $`(p, 1 - p)`$ passes through. For $`h \ge 2`$, Claim E+ at $`(a, b)`$ therefore follows from Claim E+ one horizon down at both children whenever the loss child still has mean at least $`p`$; the win child always does. Below $`p`$ the statement fails: at some priors with mean below $`p`$, $`E_h`$ rises along the direction. So the induction breaks only at a loss that takes the mean below $`p`$, and a proof must show that the fall on the win side outweighs the rise there. Over 100,000 random priors with mean at least $`p`$ ($`2 \le h \le 30`$, $`0.03 \le s \le 100`$, `long_horizons/one_armed.py`) the largest elasticity of $`E_h`$ along the direction is $`-0.198`$; below $`p`$ it reaches $`4.9 \times 10^4`$. One-off runs found a largest elasticity of $`-0.148`$ over 761,170 more priors, and a separate run found no rise in 72,739. Random priors miss the thin windows of the corner and of fixed $`s`$, where the case $`m = p`$, which is (OA), is tighter.

**Levels.** On each side of $p$ substitute $`k = \mathrm{KL}(p \| \theta)`$, and let $`\theta_-(k) < p < \theta_+(k)`$ be the two chances at level $k$. Since $dk/d\theta = (\theta - p)/(\theta(1 - \theta))$, the weight cancels exactly:

```math
W(s)\, D^{(1)}_n(s) = \int_0^\infty e^{-sk}\, \big(g(\theta_+(k)) - g(\theta_-(k))\big)\, dk.
```

So the advantage, times $W$, is the Laplace transform, at $s$, of the level difference of the lag of the rule optimal at $s$ (proven). By the envelope argument the derivative in $s$ is the same integral with an extra factor $-k$, so the **one-armed level inequality** $`g(\theta_+(k)) \ge g(\theta_-(k))`$ at every $k$, for the optimal rule at $s$, gives both $`D^{(1)}_n(s) \ge 0`$ and (OA) at $s$. It asks less than a lag that never falls in $\theta$, which is false. At equal levels the two chances' likelihood ratio for a record with $w$ wins in $t$ results is $e^{\alpha (w - pt)/(1 - p)}$ with $`\alpha = \log(\theta_+/\theta_-) > 0`$, so records above the line $w = pt$ count more under $`\theta_+`$. The inequality held for the optimal rule at 40 random $(n, p, s)$ with $3 \le n \le 60$ on 120 levels each in `one_armed.py`, and in one-off runs at 150 more with $n \le 40$ on 300 levels and 614 with $40 \le n \le 160$ on 120 levels. It can fail for other rules: in one-off runs with $n \le 15$ and 80 levels it failed at 336 of 890 random rules of the form "stay while the wins reach a boundary that falls as the horizon grows", and at 214 of 2,244 such rules that also keep every record with mean at least $p$ and are short-sighted with one pull left. A planted swap of the two levels is caught at all 10 test priors.

**The level inequality is false** (exact). At $n = 26$, $p = 29/50$, $s = 4/5$ and $\theta_+ = 0.9999976$, at level $k = 4.7545$ and $\theta_- = 8.52 \times 10^{-5}$, $g(\theta_+) - g(\theta_-) \le -2.76 \times 10^{-5}$ with either tie rule. `exact_counterexample` in `one_armed.py` finds the rule and the path counts in exact arithmetic and the levels to 60 digits, and it bounds the error from bracketing $\theta_-$ by $10^{-23}$. The failure sits at an extreme level. Here $g$ tends to 1 at both ends, with slope about 1 at $\theta = 0$ and about $-24$ at $\theta = 1$. For $p > 1/2$, $1 - \theta_+$ is far smaller than $\theta_-$ at the same level, since their logarithms are about $-k/(1 - p)$ and $-k/p$, so at large $k$ the excess of $g(\theta_-)$ over 1 wins. The random tests above missed this. In one-off runs the inequality also failed at $n = 97$, $p = 0.690$, $s = 0.293$, by about 0.007 near $k = 2.4$, and exact arithmetic gives a smaller failure at $n = 17$ ($p = 27/50$, $s = 5/4$, $\theta_+ = 0.999999462$, by $1.06 \times 10^{-6}$). In floating point (OA) holds at both priors, with $R^{(1)} = 0.383$ at $n = 26$ and 0.093 at $n = 97$. With a concentrated prior the inequality also fails at moderate levels and for $p < 1/2$: at $n = 36$, $p = 477/1000$, $s = 917/20$ and $\theta_+ = 0.846$ (level 0.366, $\theta_- = 0.126$), $g(\theta_+) - g(\theta_-) \le -0.18$ (exact, either tie rule). The weight $e^{-sk}$ is about $5 \times 10^{-8}$ at that level, and there (OA) holds in floating point, with $R^{(1)} = 2.10$. In one-off runs with $p \le 1/2$ it failed at 9 of 4,622 random $(n, p, s)$ with $n \le 60$. It fails at $p = 1/2$ too, where $\theta_- = 1 - \theta_+$: at $n = 25$, $s = 10$ (prior Beta(5, 5)) and $\theta_+ = 0.963281$ (level 0.978, weight $e^{-sk}$ about $6 \times 10^{-5}$), $g(\theta_+) - g(\theta_-) \le -0.0368$ (exact, either tie rule). In a one-off scan at $p = 1/2$ with $3 \le n \le 60$, 41 values of $s$ from 0.03 to 300 and 240 levels, it failed only at $n = 25$, 28, 49 and 53, by up to 0.131, and at those priors (OA) holds in floating point with $R^{(1)}$ from 1.14 to 1.59. In the integral the failing levels carry the weight $e^{-sk}$, so a proof along these lines needs an averaged form of the inequality.

**Records.** Group the martingale sum by records instead. Let $x$ run over the records at which the rule for horizon $n$ still pulls machine 1 and the rule for horizon $n - 1$ has stopped, with Bayes weight $P_x$, $d_x = m_x - p$ and $c_x = \ell(p) - L_x + 1/S_x$. Then $D^{(1)}_n = \sum_x P_x d_x$, and the (OA) sum is $\sum_x P_x d_x c_x$, so

```math
R^{(1)} = \frac{\sum_x P_x d_x c_x}{\big(\sum_x P_x d_x\big)\big(\ell(p) - \bar\ell(s)\big)}:
```

the signed average of $c$ over these records, divided by $\ell(p) - \bar\ell(s)$. `gap_terms` in `one_armed.py` computes the right side; it matches the difference quotient to $5.3 \times 10^{-7}$ at six points. The $D$ sum splits over the first record $r$ where the two rules part. Each piece is the posterior gain from going on at $r$, which is nonnegative because the rule for horizon $n$ goes on there, and this proves $D^{(1)}_n \ge 0$ record by record. The (OA) sum gives a partial result the same way (proven). Since $\ell(p) - L_x$ is the posterior mean of $`\mathrm{KL}(p \| \theta)`$, $c_x \ge 1/S_x > 0$, so each term has the sign of $d_x$. Before the last pull, a record where the rules part has $d_x < 0$, because at a mean of at least $p$ both rules pull. With one pull left, the rule pulls only at a mean of at least $p$. So if the two rules agree at every record before the last pull, every term is nonnegative and (OA) holds at that $s$. (OA) can fail only where the rules part early, at a record below $p$. In a one-off run the rules agreed before the last pull at 39% of 466,680 random $(n, p, s)$ with $n \le 60$ and $0.03 \le s \le 1000$. At $p = 0.1$, 0.5 and 0.9 they still parted at $s = 10^4$ for $n = 20$, 40 and 60, so at these $p$ and $n$ the condition fails even at $s = 10^4$. Beyond that case, the (OA) pieces over the first parting record can be negative. In a one-off run at least one piece was negative at 50,272 of 188,379 random priors with $n \le 40$, while the whole sum was never negative. Ordering the records by $c$ shows where a loss can sit. The sum of $P_x d_x$ over each lower set $`\{c_x \le \gamma\}`$ was nonnegative at all 3,000 random priors in the script, and at 160,843 in a one-off run. Over the upper sets $`\{c_x \ge \gamma\}`$, the form that would give (OA) by summation by parts, it was negative at 147 of the 3,000. So the records with large $c$, those with little data or far from $p$, can carry a net loss that (OA) weights up, and where an upper set is negative, the records with smaller $c$ make up the loss. Ordered by time, the suffix sums held in tests and the prefix sums failed. Let $`S_t`$ be the (OA) sum over the records at times $\ge t$. Without the weights $c_x$ the same sum is nonnegative for every $t$ (proven). Those records lie at or below a set of disjoint records where the rule for horizon $n$ goes on: the records live at time $t$ and the first parting records after $t$. Both rules stop for good, so each piece is $`P_r`$ times the gain from going on at $r$, which is nonnegative. With the weights, $`S_t`$ was nonnegative for every $t$ at all 3,000 priors in the script and in one-off runs at 107,037 more (75,176 with $n \le 40$, 31,861 with $n \le 60$), while the sum over times $\le t$ was negative for some $t$ at 1,540 of the 3,000. At each of the 31,861 priors with $n \le 60$, the ratio of $`S_t`$ to $`\sum_{\ge t} P_x |d_x| c_x`$ was smallest at the first time the rules part, where $`S_t`$ is the whole sum. So in these tests the slack was least for the whole sum. Grouping by parent fails: in a one-off run, the (OA) sum over the first parting records that share a parent where both rules pull was negative for at least one parent at 8,090 of 26,266 random priors. In the four examples printed, the negative parent sat after a run of losses from the start.

*Where the lag is monotone (proven).* Fix the rules on an interval of $s$. If the lag $g$ is nondecreasing in $\theta$, then $`R^{(1)} \ge 1`$ there: $`D^{(1)}_n`$ does not increase with $s$, which is more than (OA). For $n \ge 2$ this covers every $s$ where the rules for horizons $n$ and $n - 1$ agree at each record before the last pull and no rule changes at $s$ (at a switch $`D^{(1)\prime}_n`$ may not exist). There $g(\theta)$ is the chance that the common rule is still pulling at the last pull with a posterior mean of at least $p$. That is an increasing event in the results. At a fixed time the gain from going on rises with the number of wins: by induction on the pulls left, $`U_h(a + 1, b) \ge U_h(a, b + 1)`$, since the mean is higher and each child is at least as good. So the region where the rule goes on is increasing in wins, and a win in place of a loss raises the record at every later time.

*Proof.* By the substitution of the Levels paragraph, $`k = \mathrm{KL}(p \| \theta)`$ has prior density proportional to $`\mu(k)\,e^{-sk}`$, with $`\mu = 1/(\theta_+ - p) + 1/(p - \theta_-)`$, so $`\ell(p) - \bar\ell(s)`$ is the mean of $k$ under that density. Write $`H(k) = g(\theta_+(k)) - g(\theta_-(k))`$. By the Levels identity and the envelope argument,

```math
R^{(1)} = \frac{\int k H e^{-sk}\,dk \,\big/ \int H e^{-sk}\,dk}{\int k \mu\, e^{-sk}\,dk \,\big/ \int \mu\, e^{-sk}\,dk},
```

the ratio of the means of $k$ under the densities proportional to $He^{-sk}$ and $\mu e^{-sk}$. Now

```math
\frac{H(k)}{\mu(k)} = \big(g(\theta_+) - g(\theta_-)\big)\,\frac{(\theta_+ - p)(p - \theta_-)}{\theta_+ - \theta_-}.
```

As $k$ grows, $`\theta_+`$ rises and $`\theta_-`$ falls. So the first factor is nonnegative and nondecreasing, and so is the second, which equals $`1/\big(1/(\theta_+ - p) + 1/(p - \theta_-)\big)`$. Hence $H/\mu$ is nondecreasing, the first density dominates the second in likelihood ratio, and its mean of $k$ is at least as large. $\square$

The rules agreed before the last pull at 1,460 of the 3,000 random priors in `one_armed.py`, and $`R^{(1)} \ge 1`$ held at all of them, as it must; a one-off run found the same at 6,645 more. So the agreement result above improves from $`R^{(1)} \ge 0`$ to $`R^{(1)} \ge 1`$. At the window points above, $`R^{(1)} < 1`$, so $g$ must fall somewhere there.

*Where (OA) is tightest.* In one-off runs at the window points of the margin law ($s = 1$ with $n = 32$, 64 and 128, $n = 48$ with $s = 1.02$, and the corner at $n = 64$), the rules for horizons $n$ and $n - 1$ part before the last pull at one record only: the record after $L$ losses from the start, where the rule for horizon $n - 1$ quits and the rule for horizon $n$ tries again. Its (OA) piece is the only negative one, and the records at the last pull make up the loss. At $p$ near 1/2 a few more first parting records appear before the last pull, on the boundary of the shorter rule's region (three at $n = 25$, $p = 1/2$, $s = 10$; six at $n = 36$, $p = 0.477$), and each of their pieces is negative. A one-off run over 30,617 random priors with $8 \le n \le 60$, $p$ from 0.005 to 0.98 on a log scale and $0.01 \le s \le n$ sorted them by the first parting records before the last pull. The least $`\sqrt{n/s}\,R^{(1)}`$ was 1.53 among the 1,408 priors where that record is the run of losses alone, 1.73 among the 10,822 with other such records, and 1.88 among the 18,387 with none, the case the agreement result covers. (OA) was never negative. The 1.53 came at $n = 9$ and $s = 8.04$, where $s$ is close to $n$ and the law above overstates the least margin. So a proof of (OA) for one extra parting record, the run of losses, would cover the tightest cases in these runs, which stop at $n = 60$. At a window's opening edge the gain from trying again at that record is 0 and grows with $s$. There the record's (OA) piece is its reach probability times minus the derivative of that gain in $s$, from above (by the envelope formula): a loss that a proof must offset with the records at the last pull. The split is exact there. Suppose the record $e$ after the $L$ losses is the only record before the last pull where the rules part. Let $e$ have chance $`P_e`$, posterior mean $`m_e`$ and weight $`c_e`$. At the edge the gain from trying again is 0, so $`p - m_e = m_e U`$, with $U$ the gain of the rule for horizon $n$ after a win at $e$, and the (OA) sum equals

```math
\sum_{x \in \mathcal{L}} P_x d_x c_x \;-\; P_e\,(p - m_e)\,(c_e - \bar c),
```

where $`\mathcal{L}`$ is the set of records at the last pull that both rules reach, so not through $e$, and $`\bar c`$ is the signed average of $c$ over the rule's pulls after that win. So $`R^{(1)} = R_{\mathrm{out}} - J_1 J_2`$, where $`R_{\mathrm{out}}`$ is the margin of the records in $`\mathcal{L}`$ alone, $`J_1 = P_e (p - m_e)/D^{(1)}_n`$ and $`J_2 = (c_e - \bar c)/(\ell(p) - \bar\ell(s))`$. The proof above gives $`R_{\mathrm{out}} \ge 1`$ (proven), because the records in $`\mathcal{L}`$ come from an increasing event. In a one-off run over 2,157 edges where $e$ is the only such record, with $8 \le n \le 69$ and $p$ from 0.005 to 0.98 on a log scale, the split matched the (OA) sum to a relative $`4 \times 10^{-10}`$. There $`J_1 \le 1`$ at every edge (proven below), $`J_2 > 1`$ at 320, $`R_{\mathrm{out}} \ge 1.03`$, and $`R^{(1)}`$ just inside the window was at least 0.043. So at an edge (OA) asks for $`J_1 J_2 \le R_{\mathrm{out}}`$; $`J_1 \le 1`$ alone would not do, since $`J_1 J_2 > 1`$ at some edges with $p$ near 0.3.

*Two martingales (proven).* The early losses in the (OA) sum cancel against the prior mean. Take $n \ge 2$, let ties go to machine 1, and write $`f_x = d_x c_x`$ for each record $x$, the posterior mean of $`(\theta - p)\,\mathrm{KL}(p \| \theta)`$. Let $\sigma$ be the first record where the rule for horizon $n - 1$ has stopped, or the record at the last pull if that comes first. Call $\sigma$ *parted* if it comes before the last pull and the rule for horizon $n$ goes on there. Let $U(x)$ and $G(x)$ be the posterior means of the sums of $d$ and of $f$ over the pulls that the rule for horizon $n$ still makes from $x$ on. Write $x^+$ and $x^-$ for $x$ after one more win or loss, $`O = \sum_x P_x d_x c_x`$ for the (OA) sum, and $`y^+ = \max(y, 0)`$, $`y^- = \max(-y, 0)`$ for numbers.

> **Theorem (martingale split).** Sum over the values $x$ of $\sigma$. Then
>
> ```math
> D^{(1)}_n = \sum_{x} P_x\,(p - m_x)^+ + \sum_{x\ \text{parted}} P_x\,U(x), \qquad O = \sum_{x\ \text{not parted}} P_x\,f_x^- + \sum_{x\ \text{parted}} P_x\,m_x\,G(x^+),
> ```
>
> and $G(z) \ge 0$ at every record $z$ with mean at least $p$. So $O \ge 0$, and (OA) holds, at each $s$ where no rule changes and every parted record has mean at least $p$ after one more win. For a record of $w$ wins and $l$ losses the second condition reads $`w + 1 \ge p\,(w + l + 1)`$. In particular $`W D^{(1)}_n`$ never rises, over all $s > 0$, if $p \le 1/(n - 1)$.

*Proof.* Let $`g_h(x) = m_x - p + m_x U_{h-1}(x^+) + (1 - m_x) U_{h-1}(x^-)`$ be the gain from going on at $x$ with $h$ pulls left, and $`U_h = \max(g_h, 0)`$, $`U_0 = 0`$. Three facts about the rules:

- They are nested, and each stops for good, since $`U_h`$ and $`g_h`$ never fall as $h$ grows.
- At a mean of at least $p$ both go on. So a rule that stops before its last pull stops at a mean below $p$.
- $`U_h(x^+) \ge U_h(x) \ge U_h(x^-)`$ and $`g_h(x^+) \ge g_h(x) \ge g_h(x^-)`$, by induction on $h$: a loss lowers the mean and both later values, and it moves weight to the smaller one. A win does the reverse.

At a parted $x$ let $h \ge 2$ pulls be left for horizon $n$. The rule for horizon $n - 1$ stops there, so $`g_{h-1}(x) < 0`$. Then $`g_{h-1}(x^-) < 0`$, and the rule for horizon $n$ stops after a loss at $x$. Hence $`G(x^-) = 0`$ and $`G(x) = f_x + m_x G(x^+)`$.

Both $d$ and $f$ are posterior means of a fixed function of $\theta$ with prior mean 0, so they are martingales, and $\sigma$ is a bounded stopping time: $`\sum_x P_x d_x = \sum_x P_x f_x = 0`$. The records that only the rule for horizon $n$ pulls at are those at the last pull with mean at least $p$, and those from a parted record on. At the values of $\sigma$ before the last pull $`d_x < 0`$. So the last-pull records add $`\sum_x P_x d_x^+ = \sum_x P_x d_x^-`$ to $`D^{(1)}_n`$, the parted ones add $`P_x U(x)`$ each, and the first formula follows. Since $`c_x > 0`$, $`f_x`$ has the sign of $`d_x`$, and in the same way $`O = \sum_x P_x f_x^- + \sum_{x\ \text{parted}} P_x G(x)`$. At a parted $x$, $`f_x^- + G(x) = m_x G(x^+)`$, which gives the second formula.

For the sign of $G$, let $h$ pulls be left at $z$ and let the rule make $\tau$ of them, stopping at the record $y$. All $h$ pulls would collect $`h f_z`$ in the mean, by the martingale property, and the $h - \tau$ pulls not made would collect $`(h - \tau) f_y`$ given $y$. So

```math
G(z) = h\,f_z + \mathrm{E}_z\big[(h - \tau)\,f_y^-\big],
```

because $`f_y < 0`$ whenever $\tau < h$. If the mean at $z$ is at least $p$, then $`f_z \ge 0`$ and $`G(z) \ge 0`$. The condition on $x$ is $`(ps + w + 1)/(s + w + l + 1) \ge p`$, where $s$ cancels. A parted record has $w + l \le n - 2$, so $p \le 1/(n - 1)$ is enough at each $s$ where no rule changes. The gains $`g_h`$ are piecewise analytic in $s$, so the rules change only at isolated $s$. Since $`W D^{(1)}_n`$ is continuous and does not rise between those points, it never rises. $\square$

Three consequences. First, $`D^{(1)}_n \ge P_x (p - m_x)`$ at every parted $x$, so $`J_1 \le 1`$ at every edge. Second, at an edge where the only parted record is the run of $L$ losses, $`p\,(L + 1) \le 1`$ gives (OA) with no estimate of $`J_2`$. The four window points named above with $s = 1$ or in the corner meet it. Third, $`W\,U_h`$ never rises along $`(p, 1 - p)`$ at any mean at least $p$. Where the rule does not change, its derivative there is $`-W\,G \le 0`$. At a change each one-sided derivative is $`-W\,G`$ for the rule that is optimal on that side, and $`W\,U_h`$ is continuous. That is Claim E+ summed over the horizons up to $h$, so it is weaker than Claim E+.

A parted record whose mean stays below $p$ after a win is not covered, and there $`G(x^+)`$ can be negative. [`long_horizons/one_armed_split.py`](long_horizons/one_armed_split.py) ([`results/one-armed-split.txt`](results/one-armed-split.txt), about 40 s) checks both formulas against `gap_terms` at 2,500 random priors with $3 \le n < 50$, to a relative $`10^{-12}`$. The condition on parted records holds at 1,748 of them. At 1,118 of those no record is parted, and the agreement result above already covers them, so the theorem adds 630. The coverage falls as $n$ grows: in a one-off run the condition held at 132 of 1,980 random priors with $200 \le n < 500$. In one-off runs some $`G(x^+)`$ was negative at 188 of 24,894 random priors with $5 \le n < 100$, all with $p \ge 0.7$, and at 114 of 517 with $200 \le n < 500$, some with $p$ below 0.3. A second one-off sample, with separate code, gave 199 of 25,000 and 453 of 1,980. In both samples the negative terms added up to at most 20% of the first sum of $O$ at each prior. So what is left of (OA) is a bound on these terms.

*Two coupled strategies (identity proven, no sign).* The same split works with both machines unknown. Fix $v$, let $\pi_1$ and $\pi_2$ be the optimal strategies at $v$ that start on machines 1 and 2, and let ties go to machine 1 after the first pull. Draw one stack of results per machine given $\theta$, and let both strategies read the same stacks: the $k$-th pull of machine $i$ by either strategy gives the $k$-th result of stack $i$. Number the pulls $t = 0, \dots, n - 1$, let $`\Delta_t`$ be $`N_1(\pi_1) - N_1(\pi_2)`$ after $t$ pulls, and let $`c_t`$ be 1 if only $`\pi_1`$ pulls machine 1 at pull $t$, $-1$ if only $`\pi_2`$ does, and 0 otherwise. So $`\Delta_1 = 1`$ and $`\Delta_{t+1} = \Delta_t + c_t`$.

Both strategies have made $t$ pulls, so $`\Delta_t`$ also equals $`N_2(\pi_2) - N_2(\pi_1)`$. If $`\Delta_t = 0`$ at some $t \ge 1$, the two have read the same results from both stacks, hold the same record and follow the same rule with the same pulls left, so they pull the same machines from then on. Since $\Delta$ moves in steps of $\pm 1$ from $`\Delta_1 = 1`$, it can go negative only through 0. Hence $`\Delta_t \ge 0`$ at every $t \ge 1$, and $`g_v(\theta) = \mathrm{E}_\theta[\Delta_n] \ge 0`$. Let $`U_t`$ be the union record after $t$ pulls: the first $`N_1(\pi_1)`$ results of stack 1 and the first $`N_2(\pi_2)`$ of stack 2, so every result either strategy has read. Let $`\mathcal{F}_t`$ be generated by the values of these two prefixes. Their lengths are $`\mathcal{F}_t`$-measurable, since each pull's position in a stack is fixed by earlier results. So the likelihood of $`\mathcal{F}_t`$ is a product of Bernoulli factors, and given $`\mathcal{F}_t`$ the chances $`\theta_1`$ and $`\theta_2`$ are independent with the Beta posteriors of $`U_t`$. Also $`c_t`$ is $`\mathcal{F}_t`$-measurable, since each strategy's record is part of $`U_t`$. Let $`\varphi = (\theta_1 - \theta_2)(\ell(\theta_2) - \ell(\theta_1))`$ and $`f(U) = \mathrm{E}[\varphi \mid U]`$. A Beta posterior with mean $m$ and concentration $S$ has $`\mathrm{Cov}(\theta, \ell(\theta)) = (p - m)/S`$, so

```math
f(U) = (m_1 - m_2)(L_2 - L_1) + \frac{m_1 - p}{S_1} + \frac{m_2 - p}{S_2},
```

with $`m_i`$, $`S_i`$ and $`L_i = \mathrm{E}[\ell(\theta_i) \mid U]`$ taken at $U$. This is the weight $H$ of the record form of $\Phi$ above, and $`f(U_0) = 0`$ at equal means. Since $`\Phi(v) = \mathrm{E}[\varphi\, \Delta_n]`$ and $`\Delta_n = 1 + \sum_{t \ge 1} c_t`$, where the 1 adds $`\mathrm{E}[\varphi] = f(U_0) = 0`$, the tower property gives

```math
\Phi(v) = \sum_{t=1}^{n-1} \mathrm{E}\big[c_t\, f(U_t)\big].
```

Let $\sigma$ be the first pull $t \ge 1$ where the two strategies choose different machines. Before $\sigma$ every $`c_t = 0`$, and at $\sigma$ each strategy lacks exactly one result of the other's: $`\pi_2`$ one of stack 1 and $`\pi_1`$ one of stack 2. Call $\sigma$ a *close* if $`\pi_1`$ pulls machine 2 there: then $`c_\sigma = -1`$, $`\Delta_{\sigma+1} = 0`$, and every later $`c_t`$ is 0. Otherwise $\sigma$ is a *spread*, $`c_\sigma = 1`$ and $`\Delta_{\sigma + 1} = 2`$.

> **Theorem (two-armed split).** Sum over the values of the coupled state at $\sigma$: the union record and the result that each strategy lacks. With $P$ the chance of each value,
>
> ```math
> \Phi(v) = \sum_{\text{closes}} P\,\big(-f(U_\sigma)\big) + \sum_{\text{spreads}} P\,G, \qquad G = \mathrm{E}\Big[\sum_{t \ge \sigma} c_t\, f(U_t) \,\Big|\, \mathcal{F}_\sigma\Big] = \mathrm{E}\big[(\Delta_n - 1)\,\varphi \mid \mathcal{F}_\sigma\big].
> ```

*Proof.* Split the sum above by the value of $\sigma$ and use the facts about $\sigma$ just stated. Paths with no $\sigma$ before the last pull add 0. The coupled state fixes $\sigma$ (the size of $`U_\sigma`$ minus 1), both records (the union minus each lacking result) and the posterior, and the later pulls depend on nothing else, so $G$ depends on $`\mathcal{F}_\sigma`$ only through that state. The second form of $G$ follows from $`\Delta_n - 1 = \sum_{t \ge \sigma} c_t`$ on a spread and the tower property. $\square$

The theorem holds at every $v$ for this tie rule. $\Phi$ itself is the same for every tie rule only at almost every $v$.

Neither sum has a sign. [`long_horizons/two_armed_split.py`](long_horizons/two_armed_split.py) ([`results/two-armed-split.txt`](results/two-armed-split.txt), about 40 s) computes both sums by a dynamic program over the coupled states at 1,500 random priors with $3 \le n \le 10$, $p$ from 0.02 to 0.98 and $0.05 \le s_1 \le s_2 \le 200$ on a log scale. They match the record form of $\Phi$ to a relative $`1.5 \times 10^{-13}`$. A close had $f > 0$ at 150 of the priors, and a spread had $G < 0$ at 11. These terms took at most 7.9% of the other terms at one prior, so, with the match to the record form, $\Phi > 0$ at every prior of the run. A one-off sample of 4,603 priors with the same ranges gave at most 16.8%. In every close the script saw, the stack 1 result that $`\pi_2`$ lacks is a loss; the first fact below proves this whenever $`D_n(A_v, B_v) \ge 0`$. So a proof of the spreading claim along this route needs a bound of the closes with $f > 0$ and the spreads with $G < 0$ by the other terms. The number of coupled states grows like $`4^{\Delta}`$, and at $n \ge 11$ it can pass 300,000.

*Two facts about closes (proven).* At a close let $`e_1`$ be the stack 1 result that $`\pi_2`$ lacks and $`e_2`$ the stack 2 result that $`\pi_1`$ lacks. Since $`\Delta = 1`$ up to $\sigma$, $`e_1`$ is the last result $`\pi_1`$ read on machine 1, at some pull $`u_1 < \sigma`$. Every later pull of $`\pi_1`$ up to $\sigma$ is on machine 2, since a pull of machine 1 would read a newer result of stack 1. In the same way $`e_2`$ is the last result $`\pi_2`$ read on machine 2, at some pull $`u_2 < \sigma`$, and $`\pi_2`$ pulls machine 1 from $`u_2 + 1`$ through $\sigma$.

1. *If $`u_1 \ge 1`$, or if $`D_n(A_v, B_v) \ge 0`$, then $`e_1`$ is a loss.* Let $R'$ be the record of $`\pi_1`$ before pull $`u_1`$ and $`h = n - u_1`$ the pulls left there; $`h \ge 2`$, since $`u_1 \le \sigma - 1 \le n - 2`$. If $`u_1 \ge 1`$, $`\pi_1`$ chose machine 1, so $`D_h(R') \ge 0`$; if $`u_1 = 0`$, that is the hypothesis. If $`e_1`$ were a win, Lemma W (Step 14) would give $`D_{h-1}(R' + \text{win on } 1) \ge 0`$, and with ties to machine 1, $`\pi_1`$ would pull machine 1 at $`u_1 + 1`$: at a newer result if $`u_1 + 1 < \sigma`$, or at $\sigma$ itself, where a close has it on machine 2. The hypothesis matters only at $`u_1 = 0`$. At $`u_1 = 0`$ and $\sigma = 1$, a close with $`e_1`$ a win occurs exactly when $`D_{n-1}(A, B + e_2) \ge 0 > D_{n-1}(A + \text{win}, B)`$, and by Lemma W this forces $`D_n(A, B) < 0`$. So the fact uses $`\pi_1`$'s own choice at $`u_1`$, or the hypothesis at $`u_1 = 0`$.
2. *Pairing.* Take a path that closes at $\sigma$ with $`e_2`$ a win, and turn $`e_2`$ into a loss, keeping all other results. The record of $`\pi_1`$ up to $\sigma$ does not contain $`e_2`$, so $`\pi_1`$ makes the same pulls. $`\pi_2`$ makes the same pulls up to $`u_2`$. From $`u_2 + 1`$ through $\sigma$ it chose machine 1 with $`e_2`$ a win, so $`D \ge 0`$ there, and Berry's Theorem 5.1 (Step 4) gives $`D \ge 0`$ with $`e_2`$ a loss: removing a pseudo-win from machine 2 and adding a pseudo-loss never lowers $D$. So the new path also closes at $\sigma$. Here a path of mass $q$ means a coupled state at $\sigma$ (counts and lacking results) with its mass, and the partner is the state with that machine 2 win turned into a loss. Given the other results, $`e_2`$ is a win with chance $`m_2`$, the machine 2 mean at the record $R$ of $`\pi_1`$, so the partner has mass $`q(1 - m_2)/m_2`$ for a path of mass $q$. Here $R$ is $`U_\sigma`$ without $`e_2`$. Since $f$ is a martingale in the results, the pair adds $`-(q/m_2)\, f(R)`$ to the close sum.

So the close sum is a sum of pieces $`-(q/m_2) f(R)`$ over the closes with $`e_2`$ a win, and $`-q\, f(U_\sigma)`$ over the remaining mass of the closes with $`e_2`$ a loss. `two_armed_split.py` checks that no loss-close state was short of its partners' mass, the check of fact 2 (0 short). The paired sum matches the close sum to a relative $`6.3 \times 10^{-15}`$, which checks only the martingale algebra. The negative close pieces that remain took at most 0.6% of the positive terms at each prior. The spreads with $G < 0$ carry the rest of the leftover. In this run all 11 sit at pull 1 or 2, with union record $(0, 1, 1, 0)$ or $(0, 2, 1, 0)$ (wins and losses on machine 1, then on machine 2), $p \le 0.151$ and $`s_2 / s_1 \ge 3.6`$. There $`\pi_1`$ stays on machine 1 after one or two losses, and $`\pi_2`$ stays on machine 2 after its forced first win, or returns to it at pull 2.

## Step 29. Which structure the conjecture needs

This step asks how far the conjecture extends beyond Beta priors. It proves nothing new, but it rules out two proof routes and points to the structure that a proof has to use.

For priors of any kind, write $A$ for machine 1's prior and $B$ for machine 2's; in this step $a(\theta)$ is the density or weights of $A$. At equal means, a Beta prior $B$ differs from $A$ by a *tilt*: $B$ has density proportional to $`a(\theta)\,\theta^{\alpha}(1 - \theta)^{\beta}`$ with $\alpha = p(s_2 - s_1)$ and $\beta = (1-p)(s_2 - s_1)$, the likelihood of $s_2 - s_1$ pulls at win frequency $p$. So machine 2 is machine 1 after extra pseudo-data that leaves the mean unchanged. Two weaker descriptions of the same pair fail, and the tilt description survives every test.

**Predictive weights (FALSE).** A Beta arm with concentration $s$ wins its next pull with chance $`w_k p + (1 - w_k) W/k`$ after $k$ pulls with $W$ wins, where $`w_k = s/(s + k)`$; so $`s_1 < s_2`$ means $`w^{(1)}_k < w^{(2)}_k`$ at every $k$, and both sequences fall. Replace them by any nonincreasing sequences in $[0, 1]$ with $`w^{(1)} \le w^{(2)}`$. Such arms come from no prior in general, since their predicted chances need not form a martingale, so this tests a claim about predictive rules rather than priors. The conjecture's conclusion can then fail: with $n = 8$, $p = 0.2097$, $`w^{(2)} = (1, 0.944, 0.867, 0.867, 0.867, 0.867, 0.867, 0.452)`$ for $k = 0, \dots, 7$, and $`w^{(1)}`$ equal to it except $`w^{(1)}_1 = 0.914`$, exact rational arithmetic gives $`D_8 = -2.428 \times 10^{-4}`$. An adversarial search found this after 2 million random pairs of such sequences had shown no failure. So a proof cannot use only the shape "machine 1 leans on its own past more"; it needs $`w_k = s/(s + k)`$.

**Convex order (FALSE).** Equal means and $s_1 < s_2$ make $B$ smaller than $A$ in convex order. That order alone is not enough. Let $A$ put weights $(0.313, 0.122, 0.114, 0.451)$ on $(0.044, 0.466, 0.772, 0.901)$, and let $B$ merge the two lowest atoms into one at their conditional mean. Then $B$ has the same mean, $B \le_{cx} A$, and exact rational arithmetic gives $`D_{10} = -0.00796`$.

**Pseudo-data tilts (tested, not proven).** For every prior $A$ on $(0, 1)$ and every $\alpha, \beta \ge 0$, let $B$ be $A$ tilted by $`\theta^{\alpha}(1 - \theta)^{\beta}`$. If the mean of $B$ is at most that of $A$, then $D_n(A, B) \ge 0$. For Beta $A$ with the mean preserved this is Berry's conjecture at equal means, to which Step 5 reduces the general case. [`long_horizons/generalizations.py`](long_horizons/generalizations.py) ([`results/generalizations.txt`](results/generalizations.txt), about 20 s) checks both counterexamples exactly and tests tilts of discrete priors with 3 to 6 atoms, $2 \le n \le 10$, $\alpha, \beta$ drawn from $[-5, 10]$, and the mean of $B$ at most that of $A$:

| exponents | tested | $D < 0$ |
|---|---|---|
| $\alpha, \beta \ge 0$ | 26,368 | 0 |
| one negative (a decreasing tilt, $\alpha < 0 \le \beta$, the only sign pattern of this kind that passes the mean condition) | 26,823 | 0 |
| both negative (a U-shaped tilt) | 6,699 | 333 |

One-off runs agree: 0 failures in about 250,000 tilts with $\alpha, \beta \ge 0$, in 290,169 tilts where the mean is exactly preserved, and in 3,508 adversarial searches over atoms, weights and exponents with $n \le 10$. Tilts of mixtures of two or three Beta priors, which are again such mixtures, gave none in 283,652 one-off cases with $n \le 12$. Moving every atom toward the mean, $\theta \mapsto p + \lambda(\theta - p)$ with the same weights, gave no failure in 663,354 one-off cases either. That map is not a tilt, so the tested claim may not be the largest true one. The tests also support the wider claim that allows one negative exponent.

**Unimodal likelihood ratio (tested, not proven).** Every tilt above with $\alpha, \beta \ge 0$ has a unimodal ratio $dB/dA$, and so does a decreasing tilt. The tests support the claim with only that property: *if $dB/dA$ is unimodal and the mean of $B$ is at most that of $A$, then $D_n(A, B) \ge 0$.* `generalizations.py` draws a random unimodal sequence of weight multipliers on the atoms of $A$ and keeps the draws where $B$'s mean does not exceed $A$'s. In one-off runs with 3 to 6 atoms and $2 \le n \le 10$ there was no failure in 144,536 such draws, in 171,666 draws with the means equal, or in 12,081 adversarial searches with the means equal. A unimodal ratio is a mixture of indicators of nested intervals, one for each level set, so $B$ is a mixture of $A$ conditioned on nested intervals. This is the structure that Lemma T handles with indicators. Fusion breaks it: the fused prior puts weight where $A$ has none, so it has no ratio $dB/dA$ at all. For Beta priors a nonincreasing ratio means $a_2 \le a_1$ and $b_2 \ge b_1$, which is Berry's proven case, so the open part of the conjecture is a ratio that rises and then falls. Unimodality cannot be dropped, even when $B$ is stochastically smaller than $A$ (exact, `generalizations.py` (c)): take atoms $3/200$, $53/200$, $39/50$ with weights $39/200$, $217/1000$, $147/250$ for $A$, and remove the middle atom for $B$, with weights $423/1000$, $0$, $577/1000$. Then $`B \le_{\mathrm{st}} A`$, the means are $0.519$ and $0.456$, and $D_6(A, B) = -0.0140$. One-off runs agree: with the mean of $B$ at most that of $A$ and 3 to 6 atoms, $3 \le n \le 11$, a ratio that is not unimodal failed at 12 of 8,849 draws with $`B \le_{\mathrm{st}} A`$ and 2,422 of 12,323 without; a unimodal ratio failed at none of 8,845.

Lemma T (Step 13) already uses the tilt: besides equal means $p = q$, it needs only that $dB/dA$ is a power of $\theta^p(1-\theta)^{1-p}$. For a general $A$ that tilt need not keep the mean, so Lemma T does not carry over as it stands. The spreading identity (Step 28) differentiates along the same tilt on machine 2's side and along its inverse on machine 1's side. The fusion example shows why some such structure is needed. The class of pairs $(A, B)$ in the tested claim is not closed under a pull of machine 1: a win lowers $\alpha$ by 1 and a loss lowers $\beta$, and a loss can also break the mean condition. So the claim gives no induction on $n$ by itself.

## What failed

**Lemma M** asked for more than Lemma S: that $D_n(A, B_s)$ itself never falls as $s$ grows when $p \ge q$. It is false. Take $n = 7$, $A = \mathrm{Beta}(0.9288, 11.7944)$ with $p \approx 0.0730$, and $q = 0.0715$. Exact rational arithmetic gives $D_7 = -0.040592$ at $s = 0.65$ and $D_7 = -0.041678$ at $s = 0.70$. Lemma M failed in 117 of 3,000 random sequences with $q$ just below $p$. Every drop started where $D_n \le 0$ and $s < a_1 + b_1$, a region where the conjecture says nothing. With the machines swapped, Lemma M is the equal-means case of Berry's (1972) Conjecture C. His note added in proof reports a counterexample to Conjecture C at $n = 3$, found by Charles Schoenfeldt, and suggests a repair: require that the arm with more data is not ahead afterwards. In our notation that is $D_n(A, B_{s'}) \ge 0$ at the larger concentration $s'$, which is close to Lemma S. Every failure had $p \le 0.18$ and began at $s \le 1.35$. The coarse grid has one prior with a mean that small, $\mathrm{Beta}(1, 9)$, and samples $s$ from 0.5 in steps of 0.25, so it missed them: the coarse $s$ grid catches 1 of the 117.

**H2** was Lemma M's companion: $T_2$ never rises when $p \ge q$. Take $n = 5$, $A = \mathrm{Beta}(0.3164, 7.1336)$ with $p \approx 0.0425$, and $q = 0.0419$. Exact arithmetic gives $T_2 = 0.0182236$ at $s = 1.20$ and $0.0182904$ at $s = 1.30$. $D_5$ is negative at both points, so this example does not test H2\*.

**H2\*** fails too. Take $n = 4$, $q = 3/8$ and $A = \mathrm{Beta}(6307/20000,\ 20193/20000)$, with mean $p = 119/500$ and $s_1 = 53/40$. $A$ is the belief after one loss from $\mathrm{Beta}(6307/20000,\ 193/20000)$, whose mean 0.970 is above $q$, so the induction of Step 3 meets this case on its way to Lemma S. Exact arithmetic at $s = 12.09, 12.10, \dots, 12.13$ gives the same $D_4 = 3.617 \times 10^{-3}$ at every point, while $T_2$ rises by $1.41 \times 10^{-6}$ at each step (`python invariants.py` prints both). Per step the loss part of $T_2$, $(1 - q)\max(-D_3(A, B_s^-), 0)$ with $D_3(A, B_s^-) \approx -0.004$, rises by $2.0 \times 10^{-5}$, and the win part, $q\max(-D_3(A, B_s^+), 0)$ with $D_3(A, B_s^+) \approx -0.114$, falls by $1.9 \times 10^{-5}$. Machine 2's outcomes never change a decision here: pulling machine 2 first earns $4q$, and after pulling machine 1 first the strategy pulls machine 2 only once machine 1 has lost its first pull, or at the last pull. So $D_4$ cannot depend on $s$, $T_1$ rises exactly as fast as $T_2$, and H1 holds. A one-off float search over $q > p$ with $n \le 12$ found $T_2$ rising where $D_n > 0$ in 32 of 108,098 sequences with $s_1 < 1$, a class the induction never reaches, and in 3 of 44,512 with $s_1 \ge 1$.

**Splitting $`T_2`$.** Write $`T_2 = q\,W + (1-q)\,L`$, where $W = \max(-D_{n-1}(A, B_s^+), 0)$ follows a win of machine 2 and $L = \max(-D_{n-1}(A, B_s^-), 0)$ a loss. With $p \ge q$, $L$ rose with $s$ in all 38 test sequences where it was nonzero (`invariants.py` at commit 9e8a03a; those sequences did not require $D_n > 0$). $L$ can also rise where $D_n > 0$. At $n = 2$, $A = \mathrm{Beta}(1, 1)$ and $q = 0.54$, exact arithmetic gives $D_2 = 0.023333$ at both $s = 20$ and $s = 21$, while $L$ rises from 0.014286 to 0.015455 and $T_2$ stays at exactly $1/25$. So the two terms cannot be bounded one at a time.

**Horizon monotonicity.** Fix machine 1 and give machine 2 at least as much data, $s_2 \ge s_1$. Let $\mu_h$ be the mean of machine 2 at which $D_h = 0$. $D_h$ falls as machine 2's mean rises (Berry and Fristedt 1985, Theorem 4.3.6), so $\mu_h$ is well defined, and $\mu_1$ is machine 1's mean. If $\mu_h$ never fell as $h$ grew, the conjecture would follow at once. It can fall. Take machine 1 as $\mathrm{Beta}(155583/400000,\ 434417/400000)$, with mean 0.2637 and $s_1 = 1.475$, and machine 2 with $s_2 = s_1 + 1/10$ and mean $120915/440228 \approx 0.27466$. Exact arithmetic gives $D_{15} = -1.21 \times 10^{-4}$, $D_{16} = 3.56 \times 10^{-5}$, $D_{17} = -3.02 \times 10^{-5}$ and $D_{18} = 5.36 \times 10^{-5}$. As the horizon runs from 15 to 18, the first pull goes to machine 2, 1, 2 and 1, and $\mu_{17} < \mu_{16}$. One-off searches, not in `invariants.py`, found drops of up to $1.1 \times 10^{-4}$ at gaps $s_2 - s_1$ up to 0.3. In floating point, with machine 1 $\mathrm{Beta}(0.303 \cdot 3.088,\ 0.697 \cdot 3.088)$ and a gap of 0.3, $\mu_{26}$ is $5.3 \times 10^{-6}$ below $\mu_{25}$. At gaps from 0.35 to 5 the searches found no drop: about 900 sequences of tie means checked to horizons between 30 and 63, and 98,000 more to horizon 8 or 16, with concentrations up to 5,000. Each drop spans at most about $10^{-4}$ in the mean, so random samples of the mean rarely land in one.

**Weaker forms of horizon monotonicity.** Two weaker statements would still give the conjecture at every $n$. The first, $\mu_h \ge \mu_{h-2}$, skips the parity wobble. The second asks only that $\mu_h$ never fall below its smallest value over the previous $k$ horizons; with Step 9, any $k \le 11$ would do. Both fail at small gaps. In one-off float searches with gaps from 0.02 to 0.3, $\mu_h < \mu_{h-2}$ in 73 of 1,899 sequences to horizon 40, by up to $1.3 \times 10^{-4}$. With machine 1 of mean 0.228, $s_1 = 1.168$ and a gap of 0.05, $\mu_{22}$ lies below $\mu_{11}, \dots, \mu_{21}$, so the second form needs $k \ge 12$ there (checked to horizon 150). The conjecture itself kept a wide margin in the same runs. In that case $(\mu_h - \mu_1)/(s_2 - s_1)$ rises from 0.052 at $h = 2$ to 0.205 at $h = 150$, while the drop at $h = 22$ is about 0.002 per unit gap. An induction over the horizon has to carry more than the sign of $D_h$.

**A submodularity shortcut.** $K_n$ would follow from the conjecture at horizon $n - 1$ if $D_h(A^+, B) + D_h(A, B^+) \ge D_h(A, B) + D_h(A^+, B^+)$, since both terms on the right are nonnegative there. The inequality fails in 256,127 of 535,371 random equal-mean cases with $s_1 \le s_2$ and $2 \le h \le 24$ (one-off float run), by up to 0.057.

## Evidence

From `python invariants.py`, saved in [`results/lemma-test.txt`](results/lemma-test.txt), the Step 8 rows from `python large_n.py`, saved in [`results/large-n.txt`](results/large-n.txt), and the Step 9 rows from `python boxes.py 8 9 10`, saved in [`results/boxes.txt`](results/boxes.txt), and from the $n = 11$ run in [`results/boxes-eleven.txt`](results/boxes-eleven.txt). Each sequence fixes $A$, $q$ and $n$ and runs $s$ over a grid. A step smaller than $10^{-12}$ counts as rounding.

| Claim | Test | Sequences | Failures |
|---|---|---|---|
| H1 | $q$ just below $p$, $s$ step 0.05 up to 16 | 3,000 | 0 |
| H1 | means within 25%, either order, $D > 0$ somewhere | 1,719 | 0 |
| H2\* (false, see [What failed](#what-failed)) | the same 1,719 sequences | 1,719 | 0 |
| Lemma W, $q \le p$ | no condition on $D$, half in the small-mean corner | 2,724 | 0 |
| Same with $q > p$ (not claimed) | as above | 3,276 | 14 |
| Win term $W$ alone never rises where $D > 0$ | the same 1,719 sequences | 1,719 | 0 |
| K_n | equal means, $s_1 \le s_2$, $n \le 30$ | 20,000 cases | 0 |
| $n = 4$ proof, every step (Step 6) | equal means, exact rationals | 300 cases | 0 |
| Lemma F and the $n = 6$ inequality (Step 7) | equal means, exact rationals, $h = 2, 3$ | 400 cases | 0 |
| $n = 7$ proof (Step 7) | equal means, exact rationals | 303 cases | 0 |
| Lemma 3 (Step 10): sign of $D_3$, bound $S$, last bracket, both polynomials | random priors, exact rationals; 3 planted code errors all caught | 3,000 cases | 0 |
| Lemma E (Step 11): pull count, extra reward, (E1), (E2) | random priors and stopping rules, exact rationals, $n \le 4$; 7 planted code errors all caught | 200 cases | 0 |
| Exact formula, $L_0 \ge 0$, claim P (Step 13) and the pair rule (Step 15) | exact rationals, $n \le 9$; 10 planted code errors all caught | 90 equal-mean cases, 15 with $v > 0$; 30 with unequal means, formula only | 0 |
| Lemma W and the mirror bound (Step 14) | equal means, exact rationals, $n \le 4$ | 60 cases | 0 |
| Rule for pairs with $v > 0$ (Step 15) | equal means, $n = 8$ to 22, `long_horizons/few_losses.py` | 920 pairs from 424,981 priors | 0 |
| Size of $D_n$ for small $b_1$ (Step 16), a comparison only | equal means, $n = 11$ to 60, `long_horizons/few_failures.py` | 5 values of $b_1$ | $D_n > 0$ in each case |
| First-order formula at small $s_2$ (Step 17) | exact rationals, `first_order_check` in `invariants.py`, $n = 2$ to 7 | 40 cases | 0 |
| Lemma K (Step 18) | exact rationals, `swap_bound_check` in `invariants.py`, up to 5 pulls; 4 planted code errors all caught | 400 cases | 0 |
| Size of $D_n$ for small $p$ (Step 18), a comparison only | equal means, $np = 0.5$, 2 and 5, $n \le 240$, `long_horizons/small_means.py` | 27 settings | $D_n > 0$ in each case |
| Sizes behind Step 19: lead, held records, early returns; a comparison only | equal means, $p \le 0.1$, $n \le 180$, `long_horizons/held_records.py` | 21 settings, 3 ratios $s_2/s_1$ each | no early return, ratios bounded |
| Tools of Step 21: variance, kurtosis, Lemma J, inequality (2) | exact rationals, `known_rate_check` in `invariants.py`, $n \le 12$; 8 of 10 planted code errors caught, the other two only weaken the bound | 200 cases | 0 |
| Lemmas Z and Y, both conditions of the proposition (Step 22) | floating point, `long_horizons/data_ratio.py` | 5,000, 400,000 and 2.5 million cases | 0 |
| Lemma I (Step 23) | exact rationals, `ray_check` in `invariants.py`, $n \le 9$ | 180 cases | 0 |
| Berry's criterion and the cases of Step 24 | exact rationals, `common_record_check` in `invariants.py`, $h \le 8$ and $n < 18$; 11 of 14 planted code errors caught, the others only weaken the test or stay within the slack of (U) | 200 pairs, 52,766 conditions | 0 |
| Size of the margin (Step 26) | floating point, `long_horizons/margin.py`, $h \le 40$ | 72 pairs | margin is 0.17 to 0.38 times $g\sqrt h/s^2$ |
| Path claims (a), (b) and (3) of Step 27 | floating point, `long_horizons/levels.py`, $11 \le n \le 40$ | 240 priors, 4.8 million pairs of stacks | 0 |
| Sums of Step 27 | exact rationals, `lag_sum_check` in `invariants.py`, $n \le 6$ | 60 priors, all stacks | 0 |
| Lemma G (Step 25) | exact rationals, `walk_check` in `invariants.py`, up to 7 pulls | 200 step laws | 0 |
| Claim P (Step 13) | equal means, $n = 7$ to 30, `long_horizons/transitive.py` | 30,229 pairs of history groups from 984,658 priors | 0 |
| Margin of claim P as $s_2 \to s_1$ (Step 13) | floating point, $m = 1$ family that minimizes it, $n = 28$ to 100, `long_horizons/claim_p_margin.py` | 5 horizons | 0, least $`c\,s_1 = 1.41`$ |
| Spreading identity (Step 28) | floating point, record form against a central difference, `long_horizons/spread.py` | 300 priors, $n \le 16$ | 0, largest relative gap $1.1 \times 10^{-7}$ |
| Spreading claim (Step 28) | equal means, $n \le 30$, half at $p = 1/2$, and a local search, `long_horizons/spread.py` | 3,000 priors and 80 searches | 0 |
| Spreading claim, long horizons (Step 28) | equal means, $n = 48$, 64, 96, 128, Bernstein form, `long_horizons/long_spread.py` | 383 draws | 0 |
| (OA) in martingale form, and $\sum P_x d_x$ over level sets of $c$ (Step 28) | random $(n, p, s)$, $3 \le n \le 40$, `long_horizons/one_armed.py` | 3,000 | 0 for (OA) and for lower sets; upper sets fail at 147 |
| Martingale split of $`D^{(1)}_n`$ and of the (OA) sum (Step 28) | floating point, against the record sum, $3 \le n < 50$, `long_horizons/one_armed_split.py` | 2,500 priors | 0, largest relative gap $`9.4 \times 10^{-13}`$ |
| Two-armed split of $\Phi$ (Step 28) | floating point, against the record form, $3 \le n \le 10$, `long_horizons/two_armed_split.py` | 1,500 priors | 0, largest relative gap $`1.5 \times 10^{-13}`$ |
| Pseudo-data tilts of discrete priors (Step 29) | floating point, 3 to 6 atoms, $2 \le n \le 10$, mean of $B$ at most that of $A$, `long_horizons/generalizations.py` | 53,191 with no exponent pair both negative | 0 |
| Unimodal ratio $dB/dA$, mean of $B$ at most that of $A$ (Step 29) | floating point, 3 to 6 atoms, $2 \le n \le 10$, `long_horizons/generalizations.py` | 30,060 | 0 |
| Claim E+, (OA) at any mean at least $`p`$ (Step 28) | random $`(h, p, m, s)`$, $`2 \le h \le 30`$, `long_horizons/one_armed.py` | 100,000 | 0, largest elasticity $`-0.198`$ |
| (OA), the one-armed limit of the spreading claim (Step 28) | grids of $s$, $3 \le n \le 40$, and points from one-off searches up to $n = 512$, `long_horizons/one_armed.py` | 60 pairs $(n, p)$ | 0, least $R^{(1)} = 0.0056$ at $n = 512$ |
| One-armed level inequality (Step 28) | optimal one-armed rule, $3 \le n \le 60$, 120 levels, `long_horizons/one_armed.py` | 40 triples $(n, p, s)$ | 0 there, but FALSE (exact, $n = 17$, 25, 26 and 36; $n = 25$ at $p = 1/2$) |
| Scale-free margin $R \ge 0$ (Step 28) | equal means, points from one-off local searches, $n \le 64$, evaluated by `long_horizons/long_spread.py` | 9 points | 0, least $R = 0.046$ |
| Opening-run part $\Phi_{\text{main}} \ge 0$ (Step 28) | equal means, $4 \le n \le 16$ and $n = 48$ to 128, `long_horizons/long_spread.py` | 783 draws | 0 |
| Flip inequality on $\theta_1, \theta_2 > 1/2$ (Step 28) | $p = 1/2$, $n \le 20$, $81 \times 81$ grid, `long_horizons/spread.py` | 3,000 priors | 0 |
| Eight-point inequality $I_1 + \rho I_2 \ge 0$ (Step 28) | $p = 1/2$, $n \le 22$, 120-point grid, `long_horizons/spread.py` | 3,000 priors | 5, at most $3.3 \times 10^{-3}$ |
| Level-orbit formula (Step 28) | against the integrand at every pair of 30 levels, `long_horizons/level_orbits.py` | 200 priors | 0, largest relative gap $6 \times 10^{-14}$ |
| Level-orbit bracket $\ge 0$ (Step 28) | any mean, $n \le 20$, 70 levels, `long_horizons/level_orbits.py` | 3,000 priors | 115, one at $p = 1/2$ |
| Row version of the bracket (Step 28) | as above | 3,000 priors | 1, at $p = 0.0313$ |
| $\Phi$ over every set of level pairs closed downward (Step 28) | as above, dynamic program | 3,000 priors | 0 (36 over sets closed upward) |
| Orbit identity for one pair of levels (Step 28) | against the bracket, 25 levels, `long_horizons/identical.py` | 60 priors | 0, largest relative gap $4 \times 10^{-16}$ |
| $g_{0+}$ never falls in either chance, identical priors (Step 28) | $n \le 22$, Bernstein coefficients, decisions of $v = 10^{-7} c$, both tie rules, `long_horizons/identical.py` | 2,000 priors | 0 |
| $g$ nondecreasing in $\theta_2$ (Step 28) | any mean, $n \le 22$, $81 \times 81$ grid, `long_horizons/spread.py` | 1,000 priors | 0 |
| Level-pair inequality $b_a \ge b_{n-a}$ (Step 28) | $p = 1/2$, $n \le 22$, `long_horizons/spread.py` | 491 priors | 0 |
| Lemma A, proven (Step 28) | every stack pair and change, $n \le 10$, both tie rules, `long_horizons/per_stack.py` | 1,300 rules | 0 |
| Per-x form (Step 28) | equal means, $s_1 \le s_2$, every stack pair, $n \le 10$, `long_horizons/per_stack.py` | 1,300 rules | 0 |
| Both-read inequality (Step 28) | as above, `long_horizons/per_stack.py` | 1,300 rules | 0 |
| Per-x form, optimal rule just past identical priors, long horizons (Step 28) | $n = 24$ and 28, one hill-climbed $x$ each, `long_horizons/per_stack.py` | 2 priors | false at both (chance form false at $n = 28$) |
| Lemma P, proven (Step 28) | path count against the two runs, every stack pair, $n \le 8$, `long_horizons/per_stack.py` | the rules above with $s_1 \le s_2$ and $n \le 8$ | 0 |
| Per-x form, rules with one index, SWW and C2 at every state (Step 28) | random staircases and mean-plus-bonus indices, $n \le 9$, `long_horizons/shared_index.py` | 1,189 rules | 0 (17 of 311 without C2) |
| Optimal identical-prior rules that fail C2, with no tie between different records, can be changed at unreachable states into that class (Step 28) | 2-SAT, $n \le 10$, both tie rules, `long_horizons/shared_index.py` | 148 of 5,000 rules | 0 that cannot |
| Per-x form at every rule of the one-index class (Step 28) | all rules, $n \le 6$, `long_horizons/every_rule.py` | 5,400 rules | 0 |
| Per-x form at random rules of the one-index class (Step 28) | $n = 10$, `long_horizons/every_rule.py` | 200 rules | 2 (false) |
| Opening runs: $G \ge (r_1 + r_2 - n)^+$, with equality for $n \le 6$, one-index class (Step 28) | all rules $n \le 6$, `long_horizons/opening_runs.py` | 5,400 rules | 0 |
| Cycle lemma: a cycle of comparisons at every stack pair with a positive excess (Step 28) | $n = 7$ and 8, `long_horizons/opening_runs.py` | 2,704 stack pairs | 0 |
| Fresh-arm lemma: no excess at class rules with FT (Step 28) | $n = 7$ and 8, `long_horizons/opening_runs.py` | 489 rules | 0 |
| Claim KB, optimal rule just past identical priors (Step 28) | $n$ from 32 to 64, one-off dynamic programs, floating point | 126 priors | 0 |
| Claim KB, optimal rule just past identical priors (Step 28) | $n = 64$, 96, 128, `long_horizons/long_kb.py`, floating point | 24 prior-horizon cases | 0 |
| Static index rules: closed forms for the lag, exact (Step 28) | $n$ from 3 to 8, `long_horizons/static_index.py` | 436,800 stack pairs | 0 |
| Claim KB: Bernstein coefficients of the lag rise in both indices, one-index class (Step 28) | all rules $n \le 6$ and 200 random at $n = 10$, `long_horizons/every_rule.py` | 5,600 rules | 0 |
| $G$ never falls when a machine 2 loss turns into a win, identical priors (Step 28) | every stack pair and change, $n \le 10$, decisions of $v = 10^{-7} c$, both tie rules, floating point, `long_horizons/per_stack.py` | 200 rules | 0 in these 200; false in general (exact fall at $n = 8$, same script) |
| $F_h(c, d) \ge 0$ for good offsets | equal means, $h < 13$, offsets of up to 6 outcomes | 18,171 pairs | 0 |
| Bad-branch conditions at needed triples (Step 8) | equal means, $n = 8$ to 20, `large_n.py` | 326,492 conditions | 0 |
| $F_h(c, d) \ge 0$ at needed triples (Step 8) | the same 3,250 cases | 1,031,922 triples | 0 |
| HM: tie mean never falls, gaps 1 to 3 | $h \le 20$, `large_n.py` | 250 cases | 0 |
| Bad-branch conditions, $n = 8$ to 10 (Step 9, a proof) | every prior, boxes with proven float bounds and exact rationals near 0 | 680 shapes, 761,679 boxes | 0 open |
| Bad-branch conditions, $n = 11$ (Step 9, a proof) | the same, with Lemma 4 for one shape | 566 shapes, 4,125,468 boxes | 0 open |
| Lemma 4 as coded (Step 9) | exact rationals: grid, random points and boxes; 20 planted code errors all caught | 216 grid points, 200 points, 200 boxes | 0 |
| Step 9's rules as coded: worst corner, rounding, float values, Berry's criterion, Lemma 2 | random boxes and points against exact rationals; 19 code errors all caught | 600 boxes, 700 points | 0 |
| Strict dominance (proven in Step 4) | equal concentration, $p > q$, $n < 30$ | 3,000 cases | 0, smallest $D_n / (p - q) = 0.144$ |
| Lemma M (false) | $q$ just below $p$ | 3,000 | 117 |
| Lemma M (false) | coarse grid, $p \ge q$ | 395 | 0 |
| Tie mean $\mu_h$ never falls as $h$ grows (false) | $s_2 = s_1 + 1/10$, exact rationals | 1 case | 1 |
| $V_n$ never rises in $s$ (Yu 2011a, a theorem) | coarse grid | 760 | 0 |

The identity matched the solver at 300 random states, with a largest error of $4.7 \times 10^{-15}$. Horizons stay at or below 30, and concentrations at or below 20 except in the K_n, offset-family, Step 8 and claim P tests, where they can be larger. A claim that holds there could still fail elsewhere, as Lemma M did.

## What is open

Steps 16 and 17 settle machine 1 priors with $p \ge p_0$ and $`b_1 \le b_*(p_0)`$, and with Step 14 they give one $N(p_0, S)$ for all priors with $p \ge p_0$ and $s_1 \le S$. Steps 18 and 19 settle priors with $s_- \le s_1 \le s_+$ and $`p \le p_*(s_-, s_+)`$. Step 20 settles every prior with $s_1 \le s_0$, so one $N(S)$ serves every prior with $s_1 \le S$. Step 22 settles each machine 1 prior against every machine 2 prior beyond an explicit amount of data, so the open cases have $s_2$ between $s_1$ and that amount. For each other machine 1 prior, Steps 9, 14 and 15 leave the horizons from $\max(12, \lfloor e \rfloor + \lfloor 2e \rfloor + 3)$, with $e = 1/(1 - p)$, up to some $N(A)$. The proofs do not say how large $N$ is. An explicit $N$ is the natural next goal, together with a treatment of the one edge where no single $N$ is known: $s_1$ very large with $b_1$ not small. There Step 14 still gives an $N(A)$ for each prior, and Step 24 covers horizons up to a multiple of $s_1^{1/3}$, or of $\sqrt{s_1}$ for a fixed rational $p$. Step 27 raises the exponent to $\frac{2}{3}$ at every mean away from 0 and 1, up to a logarithm and without explicit constants. Between that point and $N(A)$ the conjecture is open there. For each single horizon $n$, Step 24 leaves only pairs with $s_2 < \frac{4}{27}(n - 2)^3$. Four other claims are open, and any one of them would prove the conjecture: Lemma S (Step 1), K_n (Step 5), claim P (Step 13) and the spreading claim (Step 28). At mean $1/2$, Step 28 splits the spreading claim into smaller pieces that held in every test. The lag $g$ never falls as $\theta_2$ grows, and with the level-pair inequality this gives the flip inequality on the quadrant $\theta_1, \theta_2 \ge 1/2$. Where machine 2 is the good machine, the flip inequality fails at single points, so that region needs an average. The prior weight there is smaller by the factor $\rho$ of Step 28. Claim P asks for one weighted inequality between two values of $D_m$ with the same number of pulls left, at each pair of histories in the sum of Step 13. Step 8 reduces K_n to HM at gaps above 1 and the corner conditions, which leaves HM as the main gap on that route. Step 3 reduced Lemma S to H2\*, but H2\* is false. In its counterexample $T_1$ and $T_2$ rise at the same rate and $D_n$ stays constant. The proof of Step 2 shows why: $T_1 = Q_1 - C$ and $T_2 = Q_2 - C$, with the common part $C = p + q + \mathrm{E}\left[V_{n-2}(A', B')\right]$. There $C$ falls as $s$ grows while $Q_1$ and $Q_2$ stay fixed. So an argument for H1 has to work with $Q_1$ and $Q_2$ themselves: where $D_n > 0$, more data on machine 2 must not lower $Q_1$ by more than it lowers $Q_2$. Five facts about $T_2$ may still help.

- H2 holds at $n = 2$ for any means, so H2\* holds at $n = 2$. There $T_2 = \mathrm{E}\left[(m' - p)^+\right]$, where $m'$ is machine 2's mean after one pull: $m^+$ with probability $q$ and $m^-$ otherwise. As $s$ grows, both values move toward $q$ while their average stays $q$, and the average of a convex function such as $(x - p)^+$ cannot rise under that squeeze. The argument does not extend: past $n = 2$ the terms of $T_2$ are no longer of the form $(x - p)^+$, and H2 itself fails at $n = 5$.
- Where $D_n > 0$, the loss term is almost always zero: it was positive at 364 of 105,486 such test points. The win term $W$ alone never rose there. The counterexample to H2\* is one of the rare points with $L > 0$.
- A candidate claim about $W$, **Lemma W**: if $q \le p$, then $W(s)$ never rises as $s$ grows, with no condition on $D_n$. It held in 2,724 test sequences, half of them in the small-mean corner where Lemma M fails. With $q > p$ it rose in 14 of 3,276.
- $B_s^+$ and $B_s^-$ have the same concentration and differ by one pseudo-loss turned into a pseudo-win, so Zhang and Wu's Lemma 1 gives $D_{n-1}(A, B_s^+) \le D_{n-1}(A, B_s^-)$. Whenever $L > 0$, $W \ge L > 0$.
- As $s$ grows, $B_s^+$ drifts toward lower means and $B_s^-$ toward higher means, and the drifts cancel on average: $`q \, \frac{d m^+}{ds} + (1-q) \frac{d m^-}{ds} = 0`$, where $m^\pm$ are their means. This is the martingale property of the posterior mean.

**How much room HM has.** Write $Y$ for the machine with less data and $X$ for the one with more, with means $y$ and $x$. At a tie, $D_g(Y, X) = 0$, Theorem 4.3.6 of Berry and Fristedt (1985) gives $D_g(Y^-, X) \le 0 \le D_g(Y^+, X)$ and $D_g(Y, X^+) \le 0 \le D_g(Y, X^-)$, and the identity of Step 2 reduces to $`D_{g+1}(Y, X) = y\,D_g(Y^+, X) + x\,D_g(Y, X^+)`$. So HM at horizon $g + 1$ holds exactly when $`R = y\,D_g(Y^+, X) / (x\,|D_g(Y, X^+)|) \ge 1`$ at every tie. One-off float runs, not in any script, measured $\rho = (R - 1)/(1 - (s_Y + 1)/(s_X + 1))$, which divides by the relative gap. Over 24,019 random ties with gaps from 1 to 10 and $g \le 30$, the smallest $\rho$ was 0.002, at the smallest means sampled ($y \approx 0.003$). $\rho$ shrinks in proportion to $y$ when successes are rare: at $s_Y = 50$, a gap of 1 and $g = 10$ it was 0.0042 at $y = 0.005$ and 0.0010 at $y = 0.001$. It also falls with the horizon. At five fixed priors with gaps from 1 to 4, $\rho$ fell to between 0.009 and 0.012 at $g = 120$, and $g \rho$ stayed between 1.0 and 1.6 from $g = 48$ to 120. A proof of HM at every horizon would have to capture an effect that vanishes like $1/g$. The conjecture asks for less, but its own margin vanishes too: by Step 11, $D_n$ falls like $n^{-b_1/(1 + b_2)}$ when $b_1 < b_2$. In the case of [What failed](#what-failed), $\mu_h - \mu_1$ grows with $h$. At equal means with $p \le 0.7$ and $s_1 \ge 1$, $D_n$ divided by the gap falls once $n$ passes about 40 to 80 (one-off float runs in [`long_horizons/`](long_horizons/NOTES.md)).

## References

- D. A. Berry (1972). A Bernoulli two-armed bandit. *Annals of Mathematical Statistics* 43, 871 to 897. https://projecteuclid.org/euclid.aoms/1177692553
- D. A. Berry and B. Fristedt (1985). *Bandit Problems: Sequential Allocation of Experiments*. Chapman and Hall, London. https://doi.org/10.1007/978-94-015-3711-7
- R. N. Bradt, S. M. Johnson and S. Karlin (1956). On sequential designs for maximizing the sum of $n$ observations. *Annals of Mathematical Statistics* 27, 1060 to 1074.
- V. M. Joshi (1975). A conjecture of Berry regarding a Bernoulli two-armed bandit. *Annals of Statistics* 3, 189 to 202. https://doi.org/10.1214/aos/1176343007
- F. P. Kelly (1981). Multi-armed bandits with discount factor near one: the Bernoulli case. *Annals of Statistics* 9, 987 to 1001. https://doi.org/10.1214/aos/1176345578
- J. Zhang and P. Wu (2023). On the conjecture of Berry regarding a Bernoulli two-armed bandit. *Mathematics* 11(3), 733. https://www.mdpi.com/2227-7390/11/3/733
- Y. Yu (2011a). Prior ordering and monotonicity in Dirichlet bandits. https://arxiv.org/abs/1101.4903
- Y. Yu (2011b). Structural properties of Bayesian bandits with exponential family distributions. https://arxiv.org/abs/1103.3089
- R. Weber. Unsolved problems in OR. https://www.dpmms.cam.ac.uk/~rrw1/research/unsolved.html
