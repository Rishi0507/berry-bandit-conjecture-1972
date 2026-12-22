# Proof attempt

**Status: not a proof of the conjecture.** Steps 5 and 6 prove it for horizons $n \le 4$ and all priors. Published proofs cover $n = 3$ only when $p \ge 2/3$ and $n = 4$ only when $p \ge 3/4$, unless $a_1 \ge a_2$. We found no published proof for the remaining priors. The $n = 2$ case is short and likely known. For every horizon, the conjecture follows from either of two claims that hold in every numerical test: H2\* (Steps 1 to 3) or K_n (Step 5). The other steps are proven, including a strict form of Berry's dominance theorem (Step 4). An earlier version of this file rested on Lemma M, which turned out to be false. The section [What failed](#what-failed) gives the counterexample.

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
    H1["H1<br/>max(D, 0)<br/>never falls<br/>as s grows"]
    LS["Lemma S<br/>H1 when p ≥ q"]
    SD["Strict dominance<br/>D > 0 when p > q<br/>at equal concentration"]
    MON["Monotonicity<br/>Berry 1972"]
    KN["K_n<br/>proven for n ≤ 4"]
    C["Berry's conjecture"]
    ID --> H1
    ID --> SD
    MON --> SD
    H2 --> H1
    H1 --> LS
    LS --> C
    SD --> C
    KN --> C
    classDef proven fill:#e3f2e6,stroke:#0aac23,color:#191919
    classDef tested fill:#fff4d6,stroke:#f2a600,color:#191919
    classDef goal fill:#e6f0fc,stroke:#257de0,color:#191919
    class ID,H1,LS,SD,MON proven
    class H2,KN tested
    class C goal
```

Green boxes are proven, with H1 and Lemma S resting on H2\*. Yellow boxes hold in every test: H2\* has no proof, and K_n has one only for $n \le 4$. Blue is the goal.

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

The proof uses Berry's monotonicity theorem (Berry 1972, Theorem 5.1, quoted as Theorem 1 in Zhang and Wu 2023, for real parameters). $D_n$ never falls when machine 1 gains pseudo-wins, and never rises when machine 1 gains pseudo-losses. Swapping the machines negates $D_n$, so $D_n$ never rises when machine 2 gains pseudo-wins and never falls when machine 2 gains pseudo-losses.

**Proof.** Induction on $n$, with the claim for every pair of priors that meets the conditions. At $n = 1$, $D_1 = p - q$. The mean $a/(a+b)$ rises with $a$ and falls with $b$, strictly, and the priors differ, so $p > q$. For $n \ge 2$, use the identity of Step 2.

- $A^+ = \mathrm{Beta}(a_1 + 1, b_1)$ and $B$ meet the conditions, so $D_{n-1}(A^+, B) > 0$ by induction, and $T_1 \ge p \, D_{n-1}(A^+, B)$.
- $A$ and $B^- = \mathrm{Beta}(a_2, b_2 + 1)$ meet them too, so $D_{n-1}(A, B^-) > 0$ and the loss term of $T_2$ is zero. With $D_{n-1}(A, B^+) = -D_{n-1}(B^+, A)$, this leaves $T_2 = q \max\big(D_{n-1}(B^+, A), 0\big)$.
- Turn machine 1 from $B^+$ into $A^+$ through $\mathrm{Beta}(a_1 + 1, b_2)$: first add $a_1 - a_2$ pseudo-wins, then remove $b_2 - b_1$ pseudo-losses. Then turn machine 2 from $A$ into $B$ through $\mathrm{Beta}(a_2, b_1)$: first remove $a_1 - a_2$ pseudo-wins, then add $b_2 - b_1$ pseudo-losses. Each move is one use of monotonicity, and none of them lowers machine 1's advantage, so $D_{n-1}(B^+, A) \le D_{n-1}(A^+, A) \le D_{n-1}(A^+, B)$.

Because $\max(x, 0)$ is nondecreasing in $x$ and $D_{n-1}(A^+, B) > 0$, $T_2 \le q \max\big(D_{n-1}(A^+, B), 0\big) = q \, D_{n-1}(A^+, B)$. So $D_n = T_1 - T_2 \ge (p - q) \, D_{n-1}(A^+, B) > 0$. $\square$

Lemma D strengthens Berry's dominance theorem (his Theorem 6.4) to a strict inequality. Berry's Theorem 5.2, a strict form of his monotonicity theorem, may give it directly. The proof above needs only Theorem 5.1.

## Step 5. The conjecture holds for n ≤ 3

> **Theorem.** Berry's conjecture holds for $n \le 3$ and all real Beta priors.

Zhang and Wu (2023, Theorems 6 and 7) prove the conjecture for $n \le a_1/b_1 + 1$, and Berry (1972) proves it for $a_1 \ge a_2$. Together they cover $n = 2$ only when $p \ge 1/2$ or $a_1 \ge a_2$, and $n = 3$ only when $p \ge 2/3$ or $a_1 \ge a_2$. We found no published proof for the other priors at $n = 3$. Berry (1972) and Berry and Fristedt (1985) were not checked for one.

For a prior with mean $m$ and concentration $t$, write $m^+ = \frac{mt + 1}{t + 1}$, $m^- = \frac{mt}{t + 1}$, $m^{++} = \frac{mt + 2}{t + 2}$ and $m^{+-} = \frac{mt + 1}{t + 2}$ for its mean after a win, a loss, two wins, and a win then a loss. $m^+$ and $m^{++}$ fall as $t$ grows with $m$ fixed, because $\frac{mt + k}{t + k}$ moves toward $m$. Also $\mathrm{E}[\theta^2] = m \, m^+$.

**n = 1.** $D_1 = p - q \ge 0$.

**n = 2.** The identity gives $D_2 = p(p^+ - q)^+ + (1-p)(p^- - q)^+ - q(q^+ - p)^+ - (1-q)(q^- - p)^+$. With $p \ge q$, $p^+ > q$ and $q^- < p$, so $D_2 \ge p(p^+ - q) - q(q^+ - p)^+$. If $q^+ \le p$, this is positive. Otherwise $D_2 \ge p p^+ - q q^+ = \mathrm{E}[\theta_1^2] - \mathrm{E}[\theta_2^2]$. $\mathrm{E}[\theta^2] = \frac{m(mt + 1)}{t + 1}$ rises with $m$ and falls with $t$, so $p \ge q$ and $s_1 \le s_2$ make it nonnegative. $\square$

**n = 3.** Zhang and Wu's Theorem 3 reduces the conjecture to equal means. The reduction works one horizon at a time through Berry's Theorem 5.1, used as in Step 4. With $\theta = (p - q) s_2$, add $\theta$ pseudo-wins to machine 2, then remove $\theta$ pseudo-losses. Neither step raises $D_n$, and together they move $B$ to $\mathrm{Beta}(p s_2, (1 - p) s_2)$. So take $q = p$ and $s_1 \le s_2$.

- $B^-$ has a mean below $p$ and concentration $s_2 + 1 > s_1$, so the case $n = 2$ gives $D_2(A, B^-) \ge 0$, and the loss term of $T_2$ vanishes.
- With $q^+ \le p^+$ and $q^- < p$, the formula for $D_2$ gives $D_2(A^+, B) = p^+(p^{++} - p) + (1 - p^+)(p^{+-} - p)^+ > 0$.
- With $p^- < p < q^+ < q^{++}$, it gives $D_2(A, B^+) = p(p^+ - q^+) - q^+(q^{++} - p) - (1 - q^+)(q^{+-} - p)^+$.

So $D_3 \ge p \, D_2(A^+, B) - p \max\big(-D_2(A, B^+), 0\big) \ge p \min\big(D_2(A^+, B), S\big)$, where $S = D_2(A^+, B) + D_2(A, B^+)$. For any $t$, $\frac{mt + 1}{t + 2} > m$ exactly when $m < 1/2$, so $p^{+-} > p$ and $q^{+-} > p$ both hold when $p < 1/2$, and neither when $p \ge 1/2$.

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

Published proofs cover $n = 4$ only when $p \ge 3/4$ or $a_1 \ge a_2$. We found no published proof for the other priors, but Berry (1972) and Berry and Fristedt (1985) were not checked. By the K_n route of Step 5 and the case $n = 3$, you need only $K_4 \ge 0$ at equal means $p$ with $s_1 \le s_2$. Write $a = s_1$ and $b = s_2$. A string of signs on a mean lists outcomes in order, so $p^{+-}$ is machine 1's mean after a win and then a loss. Write $M(X, Y) = \max(D_2(X, Y), 0)$ and $N(X, Y) = \max(-D_2(X, Y), 0)$.

**Expansion.** The identity at $n = 3$, applied to both terms of $K_4 = D_3(A^+, B) + D_3(A, B^+)$, gives

$$\begin{aligned} K_4 = {} & p^+ M(A^{++}, B) + (1 - p^+) M(A^{+-}, B) - p N(A^+, B^+) - (1 - p) N(A^+, B^-) \\ & + p M(A^+, B^+) + (1 - p) M(A^-, B^+) - q^+ N(A, B^{++}) - (1 - q^+) N(A, B^{+-}). \end{aligned}$$

$A^+$ has at least the mean and at most the concentration of both $B^+$ and $B^-$, so the case $n = 2$ removes both $N$ terms with $A^+$. Dropping $(1 - p) M(A^-, B^+) \ge 0$ leaves $K_4 \ge T_a + T_b + T_c$, with

$$T_a = p^+ M(A^{++}, B) - q^+ N(A, B^{++}), \qquad T_b = (1 - p^+) M(A^{+-}, B) - (1 - q^+) N(A, B^{+-}), \qquad T_c = p \, D_2(A^+, B^+) \ge 0.$$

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

At $n = 5$ the same expansion needs $G$ and $H$ at horizon 3, where $D_3$ has no short closed form.

## What failed

**Lemma M** asked for more than Lemma S: that $D_n(A, B_s)$ itself never falls as $s$ grows when $p \ge q$. It is false. Take $n = 7$, $A = \mathrm{Beta}(0.9288, 11.7944)$ with $p \approx 0.0730$, and $q = 0.0715$. Exact rational arithmetic gives $D_7 = -0.040592$ at $s = 0.65$ and $D_7 = -0.041678$ at $s = 0.70$. Lemma M failed in 117 of 3,000 random sequences with $q$ just below $p$. Every drop started where $D_n \le 0$ and $s < a_1 + b_1$, a region where the conjecture says nothing. Every failure had $p \le 0.18$ and began at $s \le 1.35$. The coarse grid has one prior with a mean that small, $\mathrm{Beta}(1, 9)$, and samples $s$ from 0.5 in steps of 0.25, so it missed them: the coarse $s$ grid catches 1 of the 117.

**H2** was Lemma M's companion: $T_2$ never rises when $p \ge q$. Take $n = 5$, $A = \mathrm{Beta}(0.3164, 7.1336)$ with $p \approx 0.0425$, and $q = 0.0419$. Exact arithmetic gives $T_2 = 0.0182236$ at $s = 1.20$ and $0.0182904$ at $s = 1.30$. $D_5$ is negative at both points, so H2\* is untouched.

**Splitting $T_2$.** Write $T_2 = q\,W + (1-q)\,L$, where $W = \max(-D_{n-1}(A, B_s^+), 0)$ follows a win of machine 2 and $L = \max(-D_{n-1}(A, B_s^-), 0)$ a loss. With $p \ge q$, $L$ rose with $s$ in all 38 test sequences where it was nonzero (`invariants.py` at commit 9e8a03a; those sequences did not require $D_n > 0$). $L$ can also rise where $D_n > 0$. At $n = 2$, $A = \mathrm{Beta}(1, 1)$ and $q = 0.54$, exact arithmetic gives $D_2 = 0.023333$ at both $s = 20$ and $s = 21$, while $L$ rises from 0.014286 to 0.015455 and $T_2$ stays at exactly $1/25$. So the two terms cannot be bounded one at a time.

## Evidence

From `python invariants.py`, saved in [`results/lemma-test.txt`](results/lemma-test.txt). Each sequence fixes $A$, $q$ and $n$ and runs $s$ over a grid. A step smaller than $10^{-12}$ counts as rounding.

| Claim | Test | Sequences | Failures |
|---|---|---|---|
| H1 | $q$ just below $p$, $s$ step 0.05 up to 16 | 3,000 | 0 |
| H1 | means within 25%, either order, $D > 0$ somewhere | 1,719 | 0 |
| H2\* | the same 1,719 sequences | 1,719 | 0 |
| Lemma W, $q \le p$ | no condition on $D$, half in the small-mean corner | 2,724 | 0 |
| Same with $q > p$ (not claimed) | as above | 3,276 | 14 |
| Win term $W$ alone never rises where $D > 0$ | the same 1,719 sequences | 1,719 | 0 |
| K_n | equal means, $s_1 \le s_2$, $n \le 30$ | 20,000 cases | 0 |
| $n = 4$ proof, every step (Step 6) | equal means, exact rationals | 300 cases | 0 |
| Strict dominance (proven in Step 4) | equal concentration, $p > q$, $n < 30$ | 3,000 cases | 0, smallest $D_n / (p - q) = 0.144$ |
| Lemma M (false) | $q$ just below $p$ | 3,000 | 117 |
| Lemma M (false) | coarse grid, $p \ge q$ | 395 | 0 |
| $V_n$ never rises in $s$ (Yu 2011a, a theorem) | coarse grid | 760 | 0 |

The identity matched the solver at 300 random states, with a largest error of $4.7 \times 10^{-15}$. Horizons stay below 30, and concentrations at or below 20 except in the K_n test, where machine 2's can be larger. A claim that holds there could still fail elsewhere, as Lemma M did.

## What is open

Two claims are open, and either one would prove the conjecture: H2\* and K_n (Step 5). For H2\*, you need machine 1's lead to cap how fast $T_2$ can grow. Five facts may help.

- H2 holds at $n = 2$ for any means, so H2\* does too. There $T_2 = \mathrm{E}\left[(m' - p)^+\right]$, where $m'$ is machine 2's mean after one pull: $m^+$ with probability $q$ and $m^-$ otherwise. As $s$ grows, both values move toward $q$ while their average stays $q$, and the average of a convex function such as $(x - p)^+$ cannot rise under that squeeze. The argument does not extend: past $n = 2$ the terms of $T_2$ are no longer of the form $(x - p)^+$, and H2 itself fails at $n = 5$.
- Where $D_n > 0$, the loss term is almost always zero: it was positive at 364 of 105,486 such test points. The win term $W$ alone never rose there. So H2\* comes close to a claim about $W$ alone, and the rare points with $L > 0$ need their own argument.
- A candidate for the claim about $W$, **Lemma W**: if $q \le p$, then $W(s)$ never rises as $s$ grows, with no condition on $D_n$. It held in 2,724 test sequences, half of them in the small-mean corner where Lemma M fails. With $q > p$ it rose in 14 of 3,276, so H2\* for $q > p$ needs the condition $D_n > 0$.
- $B_s^+$ and $B_s^-$ have the same concentration and differ by one pseudo-loss turned into a pseudo-win, so Zhang and Wu's Lemma 1 gives $D_{n-1}(A, B_s^+) \le D_{n-1}(A, B_s^-)$. Whenever $L > 0$, $W \ge L > 0$.
- As $s$ grows, $B_s^+$ drifts toward lower means and $B_s^-$ toward higher means, and the drifts cancel on average: $q \, \frac{d m^+}{ds} + (1-q) \frac{d m^-}{ds} = 0$, where $m^\pm$ are their means. This is the martingale property of the posterior mean.

## References

- D. A. Berry (1972). A Bernoulli two-armed bandit. *Annals of Mathematical Statistics* 43, 871 to 897. https://projecteuclid.org/euclid.aoms/1177692553
- J. Zhang and P. Wu (2023). On the conjecture of Berry regarding a Bernoulli two-armed bandit. *Mathematics* 11(3), 733. https://www.mdpi.com/2227-7390/11/3/733
- Y. Yu (2011a). Prior ordering and monotonicity in Dirichlet bandits. https://arxiv.org/abs/1101.4903
- Y. Yu (2011b). Structural properties of Bayesian bandits with exponential family distributions. https://arxiv.org/abs/1103.3089
- R. Weber. Unsolved problems in OR. https://www.dpmms.cam.ac.uk/~rrw1/research/unsolved.html
