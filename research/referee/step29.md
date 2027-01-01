# Referee report: Step 29 (which structure the conjecture needs)

Date: 2027-01-01. Reviewer: independent AI referee agent with a fresh context, not a human expert. The lead saved this report.

**Verdict: MINOR.** Both counterexamples are correct. The referee recomputed them independently in exact rationals with its own solver: D_8 = -2.42836e-4, which stays negative for p from 0.209 to 0.21, and D_10 = -0.0079579. The weight form reproduces the Beta arm. Both sequences are nonincreasing with w1 <= w2. The fusion B has the same mean, and B <=_cx A holds at every kink. The tilt description of equal-mean Beta pairs is right, and the table matches the script output (18.7 s).

## Fixes (applied)
1. Arms from general weight sequences come from no prior, since their predictions are not a martingale. So (a) refutes a claim about predictive rules.
2. Lemma T also needs p = q; for general A the tilt need not keep the mean. Avoid the clash with the density name alpha.
3. Call the both-negative tilt "U-shaped", not "B more spread".
4. Only decreasing tilts pass the mean filter, so write "decreasing" instead of "monotone". Say which claim is meant (alpha, beta >= 0), and note that the tests support the wider one.
5. "Is not the largest true one" should read "may not be".
6. Script: assert the Beta check against a Beta solver, and fix the run time in the docstring.
Also applied: a loss can break the mean condition; Step 28 uses an inverse tilt on machine 1's side.

## Not reproduced by the repo
The one-off counts: 2 million weight pairs, the tilt samples, 3,508 searches, 663,354 contractions, and 283,652 Beta-mixture tilts.
