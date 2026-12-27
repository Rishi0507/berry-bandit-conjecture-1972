# Berry's two-armed bandit conjecture (1972)

This repository holds a computer search for counterexamples to Berry's conjecture, a proof for horizons up to 11, a proof for every horizon when one machine has enough extra data, a proof for long horizons, for each fixed machine 1 and every machine 2, a proof for horizons up to $3/(1 - p)$, where $p$ is machine 1's mean, a proof for every horizon when machine 1 has few enough pseudo-losses, a proof for every horizon when machine 1 rarely wins or has almost no data behind it, a proof with explicit constants for every horizon when machine 2 has far more data, a proof for each horizon once machine 1 has enough data, also with explicit constants, and an unfinished attempt at the full conjecture. The search checked about 2.08 billion cases, about 810 million of them outside both known proofs (the runs overlap), and found no counterexample.

## The problem

You face two slot machines. Each pays 1 or 0, and you do not know either win rate. You get $n$ pulls and want as many expected wins as possible, with no discounting.

You describe what you believe about machine $i$ with a $\mathrm{Beta}(a_i, b_i)$ distribution. Its mean is $a_i / (a_i + b_i)$. The sum $a_i + b_i$ says how much data stands behind that mean. After a win you add 1 to $a_i$, and after a loss you add 1 to $b_i$.

```mermaid
flowchart LR
    S["Machine belief<br/>Beta(a, b)"] --> P["Pull it"]
    P -->|"win, prob. a/(a+b)"| W["Beta(a+1, b)"]
    P -->|"loss"| L["Beta(a, b+1)"]
```

Berry conjectured: if machine 1 looks at least as good as machine 2 and you have no more data on it, pull machine 1 first.

Precisely, let $Q_i$ be the best expected number of wins when you pull machine $i$ first and play optimally afterwards. The conjecture says that for every $n \ge 1$,

$$\frac{a_1}{a_1+b_1} \ge \frac{a_2}{a_2+b_2} \quad \text{and} \quad a_1+b_1 \le a_2+b_2 \quad \Longrightarrow \quad Q_1 \ge Q_2.$$

## History

```mermaid
flowchart LR
    A["1972<br/>Berry states it"] --> B["1975<br/>Joshi's proof"]
    B --> G["1985<br/>Error found,<br/>still open"]
    G --> C["1992<br/>Discounted case<br/>proven"]
    C --> D["2011<br/>Yu: monotonicity"]
    D --> E["2023<br/>Zhang and Wu:<br/>partial proof"]
    E --> F["2026<br/>This search"]
```

- **1972.** Berry [states the conjecture](https://projecteuclid.org/euclid.aoms/1177692553).
- **1975.** Joshi publishes [a proof in the Annals of Statistics](https://projecteuclid.org/journals/annals-of-statistics/volume-3/issue-1/A-Conjecture-of-Berry-Regarding-A-Bernoulli-Two-Armed-Bandit/10.1214/aos/1176343007.full).
- **1985.** Berry and Fristedt's book *Bandit Problems* reports an error in Joshi's proof, which Joshi accepted, and calls the conjecture unresolved. The book also solves the case $n = 2$, using a criterion of Bradt, Johnson and Karlin (1956).
- **1992.** Gittins and Wang [show](https://doi.org/10.1214/aos/1176348788) that the version with an infinite horizon and discounting holds.
- **2011.** Yu [shows](https://arxiv.org/abs/1101.4903) that, with the mean fixed, the value never rises as the prior weight grows.
- **2023.** Jichen Zhang and Panyu Wu [show](https://www.mdpi.com/2227-7390/11/3/733) that the conjecture is equivalent to its equal-means case and prove it when $n \le a_1/b_1 + 1$. They cite Berry's result that $a_1 \ge a_2$ settles every $n$.
- **Open.** Weber [lists the conjecture](https://www.dpmms.cam.ac.uk/~rrw1/research/unsolved.html) among unsolved problems.
- **2026.** The search here finds no counterexample.

## What this repo found

"Outside known proofs" counts the cases with $a_1 < a_2$ and $n > a_1/b_1 + 1$.

| Run | Command | Cases | Outside known proofs | Violations | Time |
|---|---|---|---|---|---|
| Grid, whole numbers | `grid 100` | 491,812,634 | 189,797,004 | 0 | 14.5 s |
| Grid, quarters | `grid 30 0.25,0.5,0.75,1` | 287,782,673 | 75,071,756 | 0 | 10.2 s |
| Grid, tenths | `grid 30 0.1,0.3,0.6,1` | 286,760,826 | 73,293,889 | 0 | 9.5 s |
| Deep, whole numbers | `deep 500` | 660,248,825 | 308,509,700 | 0 | 27.5 s |
| Deep, whole numbers | `deep 400` | 271,390,281 | 125,164,065 | 0 | 12.2 s |
| Deep, halves | `deep 300 0.5 0.5 0.5 0.5` | 86,362,219 | 38,415,489 | 0 | 4.6 s |

The saved output of each run is in [`results/`](results).

![Cases outside both known proofs, by run](figures/runs.png)

![Map of the cases checked by the 500-pull search](figures/coverage.png)

The map covers the cases of the 500-pull search with $a_1 < a_2$, the ones Berry's result leaves open.

![Advantage of pulling machine 1 first as the number of pulls grows](figures/exploration-bonus.png)

On the left, Berry's conditions hold and $Q_1 - Q_2$ stays at or above zero for up to 150 pulls. On the right they fail: machine 1 has the higher mean but more data, and from 8 to 150 pulls you do better to pull machine 2 first.

## Method

With no pulls left, $V_0 = 0$. With $n$ pulls left and $p_1 = a_1/(a_1+b_1)$,

```math
Q_1 = p_1 \big(1 + V_{n-1}(a_1+1, b_1, a_2, b_2)\big) + (1-p_1)\, V_{n-1}(a_1, b_1+1, a_2, b_2),
```

$Q_2$ is the same for machine 2, and $V_n = \max(Q_1, Q_2)$. [`berry.py`](berry.py) solves this recursion with Numba and reports a violation when a case meets the conditions and $Q_2$ exceeds $Q_1$ by more than $10^{-9}$.

It searches in two ways:

- **Grid mode** tries priors on a grid of offsets plus whole numbers, at each horizon below $L$.
- **Deep mode** starts from one prior and checks each state you can reach from it, with horizons up to $N$. It keeps one depth layer at a time, so memory grows as $N^3$.

```mermaid
flowchart TD
    R["Bellman recursion"] --> G["Grid mode<br/>many priors"]
    R --> D["Deep mode<br/>long horizons"]
    E["Exact solver<br/>in fractions"] -->|"checks"| G
    E -->|"checks"| D
```

[`test_berry.py`](test_berry.py) compares both modes on small sizes with an exact solver that uses Python fractions. It also checks case counts against those recorded from a first implementation in Java.

## Proof attempt

[PROOF.md](PROOF.md) proves the conjecture for horizons $n \le 11$ and all priors: $n \le 7$ by hand, and $n = 8$ to $11$ by a computer proof. For every $n \ge 6$, it proves the conjecture when machine 2 has at least $n - 6$ more observations than machine 1. For each machine 1 prior, it proves the conjecture at every large enough $n$ and for every machine 2 prior, without saying how large $n$ has to be. It also proves it for every $n \le 3/(1 - p)$, where $p$ is machine 1's mean. When $b_1$ is small enough, with machine 1's mean bounded below, it proves the conjecture at every $n$ and for every machine 2 prior. It does the same when $s_1$ is small enough, and when $s_1 \le S$ and machine 1's mean is small enough for $S$. With explicit constants, it proves the conjecture at every $n$ once machine 2 has enough data, and the amount depends on machine 1's prior only. It also proves the conjecture at horizon $n$ for every machine 1 with $s_1 \ge \frac{4}{27}(n - 2)^3$ and every machine 2. For $n \ge 3$, the published proofs we found cover horizon $n$ only when $p \ge (n-1)/n$, unless $a_1 \ge a_2$. We found none for the remaining priors. Berry (1972) supported the conjecture only by searches for counterexamples, and Berry and Fristedt (1985) still call it unresolved. The $n = 2$ case follows from a 1956 criterion of Bradt, Johnson and Karlin.

For longer horizons, PROOF.md reduces the conjecture to any one of four claims: Lemma S, K_n, claim P and the spreading claim. All four pass every numerical test but have no proof, so **this is not a proof of the conjecture**. The other steps are proven, including a strict form of Berry's dominance theorem. K_n says that at equal means, a win helps the machine with less data more than it helps the machine with more data.

Lemma S says that once machine 1 is ahead, giving machine 2 more data at the same mean never shrinks machine 1's lead. An induction on the number of pulls derived Lemma S from a stronger claim, H2\*, which turned out false at $n = 4$ (exact counterexample in PROOF.md), so the diagram below draws that step dotted. Lemma S itself held in every test. The induction uses an identity $D_n = T_1 - T_2$ for the advantage $D_n = Q_1 - Q_2$, due to Berry (1972) and stated in [Yu (2011)](https://arxiv.org/abs/1103.3089), equations 7 to 9, and [Zhang and Wu (2023)](https://www.mdpi.com/2227-7390/11/3/733), equation 12. An earlier version rested on a stronger Lemma M. PROOF.md gives an exact counterexample to it.

Step 8 extends the K_n route to every horizon. It proves the conjecture for all $n$ from two claims that held in every test but have no proof. HM says that when one machine has more than one observation's worth of extra data and is at least as good a first pull, it stays so with one pull fewer. The corner conditions are the inequalities that the HM step does not reach: 23 of the 326,492 conditions checked. The HM statement fails at small gaps, exactly at 1/10 and in floating point at 0.3. At gaps above 1, HM already implies the conjecture for priors whose concentrations differ by more than 1, so HM is the hard part. In 3,250 random cases up to $n = 20$, both claims held everywhere the argument uses them.

Step 9 proves $n = 8$ to $11$ with [`boxes.py`](boxes.py). It cuts the space of priors into boxes and settles each box. Either Berry's criterion holds at all 8 corners of the box, or the value of $D$ at the box's worst corner is at least 0, which bounds $D$ on the whole box. The script computes both in floating point with a proven error bound, and in exact rational arithmetic near 0. Boxes that fail split in 8. At $n = 10$ that took 665,593 boxes and 57 seconds, with none left open. At $n = 11$ one condition reaches 0 at the prior $p = 1/7$, $a = b = 14/3$, so no box around that prior can pass, and at $n = 12$ the next member of the same family turns negative. A closed form for that family shows the switch happens exactly at $n = 11$. So the route cannot prove every prior past $n = 11$. Lemma 4 of Step 9 settles the $n = 11$ condition near its zero, and with it `boxes.py` proves $n = 11$: 4,125,468 boxes in 402 seconds, none open. An independent review found Lemma 4 sound, and no human expert has checked it.

Step 10 proves the conjecture for every horizon $n$ once $s_2 - s_1 \ge \max(0, n - 6)$. In the K_n route, two closed-form lemmas settle one family of conditions at horizon 2 and one at horizon 3, and each other condition compares machines whose data differ by at least $\max(0, h - 4)$, where $h$ is the condition's horizon. So the theorem at lower horizons settles every condition, and the induction closes without HM. For priors whose concentrations differ by $\Gamma$, the conjecture holds for every horizon up to $\max(11, \Gamma + 6)$.

Step 11 looks at long horizons. If machine 1 has fewer pseudo-losses, $b_1 < b_2$, then $D_n$ is positive for every large enough $n$ and falls at the rate $n^{-r}$ with $r = b_1/(1 + b_2)$. Berry's conditions force $b_1 < b_2$ unless the priors are equal, so any fixed pair of priors can violate his conjecture at only finitely many horizons. The result also settles his Conjecture A for each fixed pair of Beta priors with $b_1 \ne b_2$: once enough pulls are left, pull the machine with fewer pseudo-losses. The proof compares strategies by moving machine 1's pulls to the front, which changes the reward only through the number of pulls each machine gets.

Step 12 makes the bound uniform. Fix machine 1 and a distance $\gamma > 0$. One $N$ then works for every machine 2 prior that meets Berry's conditions and has a mean lower by at least $\gamma$ or at least $\gamma$ more data. So at long horizons the conjecture can fail only when the two priors are close to each other.

Step 13 gives an exact formula for $D_n$ at equal means, the case that decides the conjecture. Compare two plans. One pulls machine 1 until a stopping rule fires and then turns to machine 2. The other does the same with the machines swapped. The formula splits $D_n$ into two terms that are proven nonnegative and a sum over pairs of histories. Claim P says that each pair adds a nonnegative amount, and it would prove the conjecture for every horizon. It held at all 30,229 pairs met in a random run up to $n = 30$ ([`results/transitive.txt`](results/transitive.txt)).

Step 14 closes the case that Step 12 leaves, where the two priors are close. Compare the best strategy that starts with machine 2 against its mirror image, which starts with machine 1. Their pull counts agree unless one machine is held almost to the end. That happens mainly when a machine is near-perfect, and extra data on machine 2 makes that rarer for machine 2 by a factor that grows with $\log n$. The result: for each machine 1 prior there is an $N$ such that the conjecture holds for every $n \ge N$, whatever machine 2's prior is.

Step 15 uses the formula of Step 13 at shorter horizons. If $n \le 3/(1 - p)$, no pair of histories has enough losses to count against machine 1, so $D_n$ is at least the main term. If machine 2 were as good a first pull, the main term would be positive, a contradiction. The published range is $n \le 1/(1 - p)$. At $p = 0.9$ the proven range grows from 10 pulls to 32.

Step 16 gives the first machine 1 priors in this repository with no open horizon. For each $`a_* > 0`$ there is a $`b_* > 0`$ such that the conjecture holds at every horizon and for every machine 2 prior once $`a_1 \ge a_*`$ and $`b_1 \le b_*`$. Step 15 covers horizons up to $3s_1/b_1$. Past that point machine 1's failure rate is spread over so many orders of magnitude that the gain in Step 14's comparison beats the loss at every horizon. The proof gives no usable value of $`b_*`$.

Step 17 covers the case where you know almost nothing about machine 1. For each $p_0 > 0$ the conjecture holds at every horizon once machine 1's mean is at least $p_0$ and $b_1$ is small enough, whatever $a_1$ is. It also follows that one $N$ serves all machine 1 priors with mean at least $p_0$ and at most $S$ pseudo-observations.

Steps 18 and 19 turn to a machine 1 that rarely wins. Fix a range for $s_1$. Once machine 1's mean $p$ is small enough, the conjecture holds at every horizon and for every machine 2 prior. Step 18 covers $n \le X/p$ for any fixed $X$, and Step 19 the longer horizons. With Steps 14 and 17, one $N$ then serves every machine 1 prior with $s_1$ in that range, whatever its mean. The proofs do not say how small $p$ or how large $N$ has to be.

Step 20 lets $s_1$ go to 0. If you know almost nothing about machine 1, so that $s_1 \le s_0$ for some fixed $s_0 > 0$, the conjecture holds at every horizon and for every machine 2 prior, whatever machine 1's mean is. It follows that one $N(S)$ serves every machine 1 prior with $s_1 \le S$. The proof gives no usable value of $s_0$. No single $N$ is known when $s_1$ is very large with $b_1$ not small.

Steps 21 and 22 give explicit constants. Write $P = p(1 - p)$. The conjecture holds at horizon $n$ once $s_2 \ge 45(s_1 + 1)\log n/P^2$, and at every horizon once $s_2 \ge 1440(s_1 + 1)\log((s_1 + 2)/P)/(P^2(1 - p))$. If machine 2 has that much data, its win rate is almost known, and machine 1 is worth a test against a known rate a little above $p$. The constants are crude: at $p = 1/2$ and $s_1 = 1$ the second bound asks for about 229,000 observations.

Step 23 computes a much better bound for one machine 1 and one horizon at a time. The bound never falls as machine 2 gets more data, so one positive value settles every larger $s_2$ and every lower mean. In floating point, a ratio $s_2/s_1$ between 1.2 and 3.6 was enough for the 12 machine 1 priors and 9 horizons tried ([`results/rays.txt`](results/rays.txt)).

![Data ratio from which one computation settles the conjecture](figures/rays.png)

Step 24 covers every machine 2 when machine 1 has enough data for the pulls left. For every mean $p$, the conjecture holds for $n \le 2 + 3(s_1/(4(1 - p)))^{1/3}$. For a mean $p = u/v$ in lowest terms it holds for $n \le 3 + 2\sqrt{s_1/((1 - p)v)}$. At $p = 1/2$ that improves to $5 + 2\sqrt{s_1 + 2}$, so 25 pulls at $s_1 = 100$ and 205 pulls at $s_1 = 10^4$. The proof settles the conditions of the K_n route with a criterion of Berry: a machine whose mean stays at least as high after any results the two machines could share is the better pull. With the earlier steps, any counterexample at a given horizon $n \ge 11$ would have to sit in a bounded range of priors.

![Horizons proven for every machine 2, against the data on machine 1](figures/horizon.png)

The next chart puts the explicit bounds together for one machine 1, with mean 1/2 and $s_1 = 100$. The white region is open up to the unknown $N$ of Step 14.

![Pairs of machine 2 data and pulls left that the explicit bounds settle](figures/proven-map.png)

Step 25 asks how large the lead is when $s_1$ is far larger than $n$. The bandit then becomes a race of two random walks, and there the matching statement has a short proof for every horizon: when two payouts start level, start with the one that takes the larger steps. For nearly equal priors the lead is at least about $\kappa_n(1/s_1 - 1/s_2)$, with a formula for $\kappa_n \ge p(1 - p)$.

Steps 26 and 27 go further when $s_1$ is large, without explicit constants. Step 26 proves that the best plan is close to short-sighted: with $h$ pulls left, the machine with the higher mean is the right pull as soon as the means differ by more than a small margin, whichever machine has more data. Step 27 follows two mirror-image plans, one that starts with each machine, until they meet. For every mean away from 0 and 1 and every machine 2, it proves the conjecture up to a horizon of order $s_1^{2/3}$, up to a logarithm.

Step 28 moves data from machine 1 to machine 2 and keeps the total fixed, at equal means. Multiply the advantage by the two Beta normalizing constants. Its derivative along that path is then an average of the lag between the two best plans against one fixed weight, and it contains no other value of $D_n$. The spreading claim says this average is never negative, which gives the conjecture at every horizon. It held at every prior tested up to 36 pulls, and, with the lag computed in floating point, without sampling, from its average over results with given numbers of wins, at every random prior tested at 48, 64, 96 and 128 pulls (383 in a script, 2,309 more in one-off runs). At mean 1/2 the weight changes sign when every result is flipped. The lag then has to be longer than with flipped results on average, and it was longer at every grid point where both chances exceed 1/2. In the tests it failed mostly where machine 2, the machine with more data, is the good one, and that region carries less prior weight.

On the quadrant where both chances exceed 1/2, the flip follows from two tested statements. The first says the lag never shrinks as machine 2's chance rises. The second is a counting inequality on machine 1's results with machine 2 a fair coin. For fixed results, the lag counts the lattice paths that repeat the best plan's choice at every point they reach (Lemma P, proven). Turning a machine 2 loss into a win never adds a machine 1 pull to either plan (Lemma A, proven). So the first statement reduces to one inequality over the results that both plans read. That inequality held in every test inside Berry's region, and fails outside it at 3 and 4 pulls.

At any mean, describe each chance by its likelihood level. Group the pairs of chances into orbits of eight points: two levels, each with one chance on either side of the mean, given to the two machines both ways. The average then becomes an integral over pairs of levels. For one pair of levels the integrand is exactly a sum, with nonnegative weights, of differences of the lag, each the lag at one point minus the lag at a point below it in both chances, plus one term that vanishes when both machines have the same amount of data. So at identical priors the conjecture holds to first order at every horizon if the lag of the decisions just past identical priors never shrinks as either chance rises. That monotonicity held at 6,781 identical priors up to 22 pulls, and it has no proof. Away from identical priors the integrand can be negative, but in the tests its integral over each set of level pairs closed downward in both levels stayed nonnegative.

At identical priors where no two different records tie, the best rule just past equality compares the two machines through one index, away from equal records, and stays with a winner. In tests up to 10 pulls it also kept its choice when the machine it did not choose lost, wherever both states can be reached. Where that failed at states neither plan reaches, a 2-SAT check found replacement decisions there for every tested rule. In tests of rules with one index and these two properties, the lag averaged over both machines' results with given numbers of wins never fell as either number grew: all 5,400 such rules up to 6 pulls, and random ones up to 11 (Claim KB in [PROOF.md](PROOF.md), Step 28). A proof of that statement, which is about decision rules alone, would give the first-order result at identical priors without such ties, wherever the replacement exists (tested, not proven). The stronger version, averaging over machine 2's results alone, fails for such rules at 10 pulls, and the version for single sets of results fails at identical priors at 8 pulls. Three pieces are proven. If one index serves both machines, ignores the time and never drops when a loss becomes a win (as a Gittins index does), the lag equals the amount by which the two opening runs, each machine's stretch at or above the common starting index (machine 2: strictly above), together exceed the horizon, so it never falls result by result. Call the rules with one index and the two properties above the class. In it, the lag is at least this excess length of the two paths' opening runs, which never falls. Any lag above that needs the comparisons the two paths make to form a cycle, which no time-free index without ties between different records can produce. For the optimal rule just past identical priors, a lag above the opening-run term appeared at 2 of 496 random priors and at the 8-pull counterexample; there the largest one-step fall of its average (a Bernstein coefficient) was 5.4% of the opening-run term's rise.

A sharper criterion is proven for rules that are antisymmetric where the records differ. Say that a record beats another at time t if the rule, after t pulls, picks the machine holding it, and write |Y| for the number of results in a record Y. The lag can exceed the opening-run term only if some record Y beats the untried machine at time |Y|, the untried machine beats a record R at time |R|, and Y fails to beat R at time |Y| + |R|. In floating-point grid tests, the optimal rule just past identical priors kept that transitivity up to 7 pulls and broke it from 8, more often as the horizon grew. Dynamic programs over states now compute these averages from exact formulas in floating point, with no list of results, up to 128 pulls. There the averaged lag of the optimal rule still never fell (one-off runs and a script, at 8 to 53 priors per horizon), and the excess fell by at most 15.6% of the opening-run term's rise at the same step. Averaging over machine 2's results alone fails for the optimal rule itself at 24 pulls, so a proof has to average over both machines.

![The flip inequality at one prior with mean 1/2](figures/flip.png)

In one-off searches the scale-free margin $R$ of the spreading claim (PROOF.md Step 28) was smallest where machine 1 has almost no data ($s_1 n \approx 2.4$), machine 2 has much more, and the mean is small. In that corner the claim implies a statement about one unknown arm against a known arm with the same mean (proven). That one-armed statement is open too, with three proven partial results. It holds wherever the optimal rules for $n$ and $n - 1$ pulls agree before the last pull, about 39% of random cases. More generally, it holds wherever each record at which the two rules part early gets back to a mean of at least $p$ after one more win. That covers the four tightest windows checked, and few priors at long horizons. Its extension to any mean of at least $p$ goes through an induction on the horizon, except at a loss that takes the mean below $p$. The least margins found for the two agree up to 64 pulls, where the two-armed searches stop, and fall like $2.9/n$. The one-armed searches go on to 512 pulls, the last point from a scan in $s$ at a fixed mean, and stay positive. A heuristic expansion (PROOF.md Step 28) predicts, assuming one unproven step, that $n$ times the least margin in that window tends to 2.865, the dashed line. The points come from one-off local searches in floating point, so the true least margin could be lower. For large enough $n$ the corner needs no proof, since Step 20 covers $s_1 \le s_0$ (with no value of $s_0$). At fixed $s_1 = 1$ the one-armed margin falls more slowly, like $1.8/\sqrt n$ up to 256 pulls, so a proof where $s_1 > s_0$ would need that precision.

![Least margin found, times n, for one and two unknown arms](figures/corner-margin.png)

On log axes the two regimes separate. In the corner the least margin found sits on the heuristic $2.865/n$. At $s = 1$ it falls like $1/\sqrt n$; the dashed line $1.86/\sqrt n$ is a fit to the three points the script finds, at 32 to 128 pulls.

![Least one-armed margin found against n, in the corner and at s = 1](figures/margin-rates.png)

Scaled by $\sqrt{n/s}$, the least margins found at fixed $s$ from 0.1 to 30 and in the corner all sit close to 1.86. So in these searches the least margin stays within about 10% of $1.86\sqrt{s/n}$ when $s$ is well below $n$; at $s$ close to $n$ the constant drops to about 1.5. Searches with two unknown arms at $s_1 = 1$ suggest the same law with a constant near 1.6, at $s_2$ a little above $n s_1$ (1.61, 1.58 and 1.58 at 32, 64 and 128 pulls, the last from a one-off run). If that holds, a proof of the spreading claim where $s_1 > s_0$ needs relative precision of order $\sqrt{s_0/n}$.

![The least one-armed margin found, times the square root of n over s, against s](figures/margin-law.png)

![Measured decay rate of the lead of machine 1, against the proven rates](figures/decay-rate.png)

The last chart shows the exponent measured between $n$ and $2n$. It rises toward the proven rate and has not reached it at 640 pulls, so the runs agree with the theorem without confirming the rate.

```mermaid
flowchart LR
    I["Identity<br/>Berry 1972"] -.-> S["Lemma S<br/>tested, unproven"]
    S --> C["Conjecture"]
    D["Strict dominance<br/>proven"] --> C
    K["K_n, all priors<br/>n ≤ 11 proven,<br/>open beyond"] --> C
    M["HM and corners<br/>tested, unproven"] -->|"Step 8"| K
    B["Computer proof<br/>n = 8 to 11"] -->|"Step 9"| K
    G["Every n when<br/>s2 − s1 ≥ n − 6<br/>proven"] -->|"Step 10"| C
    N["Every machine 2,<br/>every n ≥ N(A)<br/>proven"] -->|"Steps 11, 12, 14"| C
    F["Every machine 2,<br/>n ≤ 3/(1 − p)<br/>proven"] -->|"Step 15"| C
    E["Every machine 2,<br/>every n, small b1<br/>proven"] -->|"Steps 16, 17"| C
    R["Every machine 2,<br/>every n, small s1<br/>or small p<br/>proven"] -->|"Steps 18 to 20"| C
    X["Every n, if s2 is<br/>large, explicit<br/>proven"] -->|"Steps 21, 22"| C
    Q["Every machine 2,<br/>if s1 is large for n<br/>proven"] -->|"Steps 24, 27"| C
    P["Claim P<br/>tested, unproven"] -->|"Step 13"| C
    SP["Spreading claim<br/>tested, unproven"] -->|"Step 28"| C
```

## Run it

You need Python 3.12. On Linux and macOS, create the venv with `python3`. `grid 100` needs about 1.6 GB of memory (two arrays of $100^4$ doubles) and `deep 500` about 2 GB (two arrays of $501^3$ doubles).

```bash
git clone https://github.com/Rishi0507/berry-bandit-conjecture-1972.git
cd berry-bandit-conjecture-1972
python -m venv .venv              # Linux and macOS: python3 -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

python -m pytest -q              # tests
python berry.py grid 100         # grid search
python berry.py deep 500         # deep search
python charts.py                 # redraw figures/
python invariants.py             # numerical tests behind PROOF.md
python large_n.py                # needed-triples check, PROOF.md Step 8
python long_horizons/rate.py     # decay rates, PROOF.md Step 11 (6 min)
python long_horizons/transitive.py  # exact formula and claim P, PROOF.md Step 13 (40 s)
python long_horizons/claim_p_margin.py  # margin of claim P as the gap closes, PROOF.md Step 13 (2 min)
python long_horizons/spread.py   # spreading claim, PROOF.md Step 28 (60 s)
python long_horizons/per_stack.py   # lag monotone in theta2, one stack at a time, and where that fails, PROOF.md Step 28 (20 s)
python long_horizons/shared_index.py   # the same for rules with one index for both machines, PROOF.md Step 28 (80 s)
python long_horizons/static_index.py   # lag of an index rule that ignores the time, closed form, PROOF.md Step 28 (30 s)
python long_horizons/opening_runs.py   # the lag as opening runs plus a small excess from cycles, PROOF.md Step 28 (50 s)
python long_horizons/long_kb.py        # Claim KB for the optimal rule at 64 to 128 pulls, PROOF.md Step 28 (35 s)
python long_horizons/long_spread.py    # the spreading claim at 48 to 128 pulls, and its opening-run part, PROOF.md Step 28 (50 s)
python long_horizons/one_armed.py      # the one-armed limit (OA) of the spreading claim: level inequality, martingale form, corner and fixed-s margins, Claim E+, the margin law, its Poisson limit and the two-armed windows, PROOF.md Step 28 (2 min)
python long_horizons/one_armed_split.py  # (OA) as a sum with almost no negative terms, from two martingales, PROOF.md Step 28 (40 s)
python long_horizons/every_rule.py     # every rule of that class up to 6 pulls, random ones at 10, Claim KB, PROOF.md Step 28 (40 s)
python long_horizons/level_orbits.py   # the spreading claim by likelihood level, any mean, PROOF.md Step 28 (45 s)
python long_horizons/identical.py      # one pair of levels, and the lag at identical priors, PROOF.md Step 28 (30 s)
python long_horizons/near_diagonal.py  # gain and loss near equal priors, PROOF.md Step 14 (1 min)
python long_horizons/few_losses.py  # pairs behind PROOF.md Step 15 (45 s)
python long_horizons/few_failures.py  # size of D_n for small b1, PROOF.md Step 16 (20 s)
python long_horizons/small_means.py  # size of D_n for small p, PROOF.md Step 18 (20 s)
python long_horizons/held_records.py  # sizes behind PROOF.md Step 19 (50 s)
python long_horizons/data_ratio.py  # inequalities behind PROOF.md Step 22 (5 s)
python long_horizons/rays.py     # settled data ratios, PROOF.md Step 23 (1 min)
python long_horizons/walks.py    # size of the lead, PROOF.md Step 25 (5 s)
python long_horizons/margin.py   # mean gap that offsets more data, PROOF.md Step 26 (10 s)
python long_horizons/levels.py   # path claims of PROOF.md Step 27 (10 s)
python boxes.py                  # proof of n = 8, PROOF.md Step 9; boxes.py 8 9 10 adds n = 9 and 10 (80 s), boxes.py 11 adds n = 11 (7 min)
```

## Limits

- The search uses floating point with a tolerance of $10^{-9}$. A difference smaller than that counts as a tie. The tenths grid records a smallest margin of -2.220e-16, which is rounding.
- A search can disprove the conjecture, but it cannot prove it.
- The grids and horizons are finite. A counterexample could sit beyond them.

## References

- D. A. Berry (1972). [A Bernoulli two-armed bandit](https://projecteuclid.org/euclid.aoms/1177692553). *Annals of Mathematical Statistics* 43, 871 to 897.
- Joshi (1975). [A conjecture of Berry regarding a Bernoulli two-armed bandit](https://projecteuclid.org/journals/annals-of-statistics/volume-3/issue-1/A-Conjecture-of-Berry-Regarding-A-Bernoulli-Two-Armed-Bandit/10.1214/aos/1176343007.full). *Annals of Statistics* 3(1). Berry and Fristedt (1985, p. 236) report an error in it.
- D. A. Berry and B. Fristedt (1985). [*Bandit Problems: Sequential Allocation of Experiments*](https://doi.org/10.1007/978-94-015-3711-7). Chapman and Hall, London.
- R. N. Bradt, S. M. Johnson and S. Karlin (1956). On sequential designs for maximizing the sum of $n$ observations. *Annals of Mathematical Statistics* 27, 1060 to 1074.
- Y. Yu (2011). [Prior ordering and monotonicity in Dirichlet bandits](https://arxiv.org/abs/1101.4903).
- Y. Yu (2011). [Structural properties of Bayesian bandits with exponential family distributions](https://arxiv.org/abs/1103.3089).
- J. C. Gittins and Y.-G. Wang (1992). [The learning component of dynamic allocation indices](https://doi.org/10.1214/aos/1176348788). *Annals of Statistics* 20, 1625 to 1636.
- F. P. Kelly (1981). [Multi-armed bandits with discount factor near one: the Bernoulli case](https://doi.org/10.1214/aos/1176345578). *Annals of Statistics* 9, 987 to 1001.
- J. Zhang and P. Wu (2023). [On the conjecture of Berry regarding a Bernoulli two-armed bandit](https://www.mdpi.com/2227-7390/11/3/733). *Mathematics* 11(3), 733.
- R. Weber. [Unsolved problems in OR](https://www.dpmms.cam.ac.uk/~rrw1/research/unsolved.html).
