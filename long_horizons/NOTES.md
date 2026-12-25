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
