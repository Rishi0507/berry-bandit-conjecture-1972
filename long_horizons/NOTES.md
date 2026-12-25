# Long horizons: how D_n behaves as n grows

Session of 2026-12-23. One-off float runs, scripts in this folder
Run from this folder, for example `python longD2.py 1 2 1.1 2.2 20 320` or `python ghm.py 1 1.1 25`. The Gaussian scripts need scipy.
(`longD2.py`: layered numba DP, checked against the lru DP and D_2 = E[th1^2] - E[th2^2]).

## 1. Dead ends tested today

- Swap argument. For pi optimal among policies that pull arm 2 first, D_n >= Q^{swap pi} - Q^{pi}, and at equal priors that bound is 0. The bound is far below 0 once s2 > s1 (114 of 300 random cases had Q^{swap pi} < Q^{pi} by more than D_n). A policy tuned to (A, B) does badly with the priors swapped.
- Convexity. With pi_1, pi_2 optimal in each first-pull class, Lemma S at s follows from convexity in theta2 of H = r_{pi2} - r_{pi1}. H is not convex on [0, 1] in 86 of 223 cases with D > 0, mostly near theta2 = 0.
- Index dominance. "nu_m(A) >= nu_m(B) for every m <= n implies D_n >= 0" (finite-horizon one-armed indices) fails in 20 of 40 stress cases, all with s2 < s1. With s2 >= s1 it held (0 of 60), but there it is equivalent to the conjecture, given one-armed monotonicity (Yu A, Cor. 2).

## 2. The margin shrinks at long horizons

Equal means p, A = Beta(p s1, (1-p) s1), B = Beta(p(s1+g), (1-p)(s1+g)), g = 0.01. Values of D_n / g:

| p | s1 | n = 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|---|
| 0.05 | 1 | 0.0196 | 0.0223 | 0.0244 | 0.0238 | 0.0230 |
| 0.333 | 1 | 0.1385 | 0.1368 | 0.1320 | 0.1252 | 0.1154 |
| 0.333 | 10 | 0.0058 | 0.0064 | 0.0066 | 0.0059 | 0.0030 |
| 0.5 | 3 | 0.0433 | 0.0477 | 0.0432 | 0.0401 | 0.0339 |
| 0.7 | 0.5 | 0.3519 | 0.4048 | 0.4477 | 0.4802 | 0.5041 |
| 0.9 | 1 | 0.1410 | 0.1746 | 0.2047 | 0.2309 | 0.2534 |

So the earlier note that the conjecture's margin grows with h holds only for some priors (large p or small s1). For p <= 0.7 and s1 >= 1 it falls after n of about 40 to 80.

- Beta(1, 2) vs Beta(1.1, 2.2): D_n = 0.00868 (n = 20), 0.00627 (320), 0.00549 (480), 0.00500 (640). About -0.0013 per doubling of n. If that went on, D would cross 0 near n = 10^4. Too slow to compute directly (DP cost ~ n^4/24).
- p = 1/3, s1 = 10, g = 0.01: D_n falls in steps (lattice effects): 6.2e-5 at n = 150, 3.0e-5 at 280 to 320, 2.9e-5 at 360, 2.6e-5 at 560. It flattens, which looks like decay to 0 from above, not a sign change.
- Berry's Conjecture A (least failures) predicts D_n > 0 for large n whenever b1 < b2. Equal means with s1 < s2 gives b1 < b2, so Conjecture A predicts no sign change. PROOF.md, Step 11 now proves this for Beta priors, with the decay rate n^(-b1/(1 + b2)). `rate.py` measures that rate.

## 3. Diffusion scaling

Scale s1, g and n by the same k, at p = 1/3:

| k | s1 | g | n | D_n | sqrt(s1) D_n |
|---|---|---|---|---|---|
| 1 | 2 | 0.4 | 40 | 2.042e-2 | 2.887e-2 |
| 2 | 4 | 0.8 | 80 | 1.403e-2 | 2.805e-2 |
| 4 | 8 | 1.6 | 160 | 9.188e-3 | 2.599e-2 |
| 8 | 16 | 3.2 | 320 | 5.480e-3 | 2.192e-2 |
| 16 | 32 | 6.4 | 640 | 3.792e-3 | 2.145e-2 |

With n/s1 = 10 instead: 2.785e-2, 3.059e-2, 2.923e-2, 2.587e-2, 2.551e-2.

sqrt(s1) D_n settles, so with n, s1 and g growing together the problem has a Gaussian (Brownian) limit with a positive first-pull advantage. In the Gaussian bandit (unit noise, Normal priors) the posterior variance after t pulls is 1/(tau + t) whatever the data, so "more data" means more precision, and D depends only on m1 - m2, tau1, tau2 and n. Yu B (arXiv 1103.3089, Section 8) lists the two-armed version for exponential families, Normal included, as a conjecture, proved only under geometric discounting via the Gittins index. So the Gaussian analogue is open too, but has no lattice effects.

Sources: https://arxiv.org/abs/1103.3089 , https://arxiv.org/abs/1906.10173 (Jacko survey, Conjecture A), Kelly (1981), Ann. Statist. 9, 987-1001 (least failures as discount -> 1).

## 4. Gaussian model tests

Script `gauss.py`: unit noise, priors N(m_i, 1/tau_i). D_n depends only on delta = m1 - m2, tau1, tau2. Grid DP over delta with Gauss-Hermite (60 nodes), storing U - m delta^+ so the tails are 0. Check: D_2(0) = (sigma1 - sigma2)/sqrt(2 pi), matched to 3e-5; halving the grid step changes D_n by about 1e-5 to 3e-4.

- Conjecture G (delta >= 0, tau2 >= tau1 => D_n >= 0): 0 failures, and Lemma S (max(D, 0) nondecreasing in tau2 for delta >= 0): 0 falls. 30 random sequences, n 3 to 12, tau1 = 0.3 + Exp(2), 11 values of tau2 from tau1 e^-1 to tau1 e^1.5, every delta >= 0 on the grid.
- HM fails. tau1 = 1, tau2 = 1.1: the tie delta_h (D_h = 0) falls from -0.0196 (h = 2) to -0.05853 (h = 17), then rises to -0.05745 at h = 18 (fine grid; coarse grid -0.05822 -> -0.05738). The conjecture's margin D_h(0) peaks at 0.0381 near h = 12 and falls to 0.0295 at h = 25.
- HM held at tau2 = 1.4 and 2.5 (tau1 = 1, h <= 25, coarse grid): no rise. Same pattern as Bernoulli (HM fails below gap ~0.3, holds above).

## 5. The leading constant (heuristic, 2026-12-25)

PROOF.md, Step 11 gives the order n^(-r), r = b1/(1 + b2), for b1 < b2. A heuristic gives the constant too.

- With many pulls left, machine 1's loss rate eta gets known at almost no cost. A test of machine 2 that runs to its first loss costs 1 expected win. It gains n E(eta - zeta)^+. So machine 1 is kept for good when eta < x_n, where n E(x_n - zeta)^+ = 1.
- Write G = (eta/x_n)^(1 + b2) for the gain of a test. If machine 2 goes first, it loses with probability 1 - q and is then dropped. After a win the test goes on when G > q. Pulling it first therefore costs 1 - q - (G - q)^+.
- Averaging over eta < x_n gives D_n ~ P(eta < x_n) (1 - q^(1 + r)) / (1 + r).

D_n divided by this prediction, from `constant.py`:

| Priors | n = 20 | 40 | 80 | 160 | 320 | 640 |
|---|---|---|---|---|---|---|
| Beta(1, 0.1) vs Beta(1, 0.3) | 0.898 | 0.916 | 0.928 | 0.938 | 0.946 | 0.953 |
| Beta(1, 0.3) vs Beta(1, 0.6) | 0.757 | 0.799 | 0.833 | 0.861 | 0.885 | 0.904 |
| Beta(1, 0.5) vs Beta(1, 1) | 0.660 | 0.719 | 0.769 | 0.812 | 0.850 | 0.880 |
| Beta(1, 1) vs Beta(1, 2) | 0.483 | 0.558 | 0.629 | 0.694 | 0.752 | 0.804 |
| Beta(1, 2) vs Beta(2, 4) | 0.248 | 0.313 | 0.383 | 0.454 | 0.539 | 0.623 |
| Beta(1, 2) vs Beta(1.5, 3) | 0.206 | 0.295 | 0.392 | 0.465 | 0.536 | 0.608 |

The ratios climb toward 1 in all six rows, with no fitted number. That is weak evidence, because the approach need not be monotone. In a one-off run with eta known, Beta(1, 1) for machine 2 and G = 0.9, the formula gives a lead of 0.100, and the computed lead was 0.118, 0.193 and 0.179 at n = 500, 8,000 and 100,000. So the ratios in the table could pass 1 before they settle.

## 6. A formula for the case that is left: B close to A

Step 12 leaves long horizons open only for B close to A. Let pi1 and pi2 pull machine 1 and machine 2 first and play optimally afterwards, with ties broken the same way, on the same stacks of results. Plot each strategy by its pull counts (i, j).

- After t pulls both sit on the line i + j = t, pi1 with the larger i. The difference changes by at most 1 per pull, so they meet before they can cross. Once they meet they know the same results, so they stay together. Hence G = N1(pi1) - N1(pi2) >= 0 in every outcome.
- By Lemma E's reward formula, D_n = E[(theta1 - theta2) G].
- At equal means p, let B have t observations and let L(theta2) = p log theta2 + (1 - p) log(1 - theta2), minus its mean. The envelope theorem gives dD_n/dt = E[L(theta2) (theta1 - theta2) G] wherever the derivative exists. Lemma S at equal means says this is >= 0 where D_n > 0.
- One-off exact run over 60 equal-mean priors with n <= 5: G >= 0 in every outcome, the formula for D_n exact, the derivative within 8e-8 of a finite difference.

Plan. D_n = 0 at B = A, so a positive derivative near A would close the case. L is large and negative only where theta2 is near 0 or 1. When machine 2 is great and pi2 stays with it, that adds about log n times n^(-r) to the derivative. The other outcomes should add O(n^(-r)). What is missing is a bound of that order on E[|theta1 - theta2| G], which needs the sign of D at the states where the two strategies have not met yet.
