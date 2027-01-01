# Referee report: two facts about closes (PROOF.md Step 28)

Date: 2027-01-01. Reviewer: independent AI referee agent with a fresh context, not a human expert. The lead saved this report.

**Verdict: MINOR.** Facts 1 and 2 are correct as stated, and so is the pair sum -(q/m2) f(R). The script implements the pairing correctly, and its output matches the text. All fixes below are applied.

## Derived independently
- Delta = 1 up to sigma, so the two lacking results are the last ones each strategy read. u1 = 0 and u2 = 0 are possible.
- Fact 1: for u1 >= 1, pi1's own choice (ties to machine 1) gives D >= 0. For u1 = 0 the hypothesis D_n >= 0 is needed. If e1 were a win, Lemma W would contradict either "last result read" or the close.
- Fact 2: Berry 5.1 is used in the right direction. Induction over pulls u2+1 to sigma keeps pi2 on machine 1, and pi1 does not depend on e2. The mass ratio (1 - m2)/m2 depends only on R, so it also holds for coupled states. The martingale step gives the pair sum.

## Fixes (applied)
1. State h = n - u1 >= 2.
2. Replace the unclear "fails without the hypothesis" sentence with the exact u1 = 0, sigma = 1 condition. The 26,218 arbitrary-prior count moved to the notes only, since no repo script reproduces it.
3. The 6.3e-15 match checks only the martingale algebra; the real check of fact 2 is "0 short".
4. At the pull-2 record (0,2,1,0), pi2 returns to machine 2; it does not stay there.
5. Say what a path of mass q means (a coupled state) and what its partner is.

## Computed
One run of long_horizons/two_armed_split.py (43.7 s) matched results/two-armed-split.txt and the PROOF.md figures.
