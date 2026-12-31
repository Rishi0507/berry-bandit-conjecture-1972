# Referee report: two-armed split (PROOF.md Step 28, "Two coupled strategies")

Date: 2026-12-31. Reviewer: independent AI referee agent with a fresh context, not a human expert. The lead saved this report because the referee does not write files.

**Verdict: MINOR.** The theorem and its proof are correct. The referee rebuilt each step and found no false statement and no gap it could not close. Fixes 1 to 6 below are all applied.

## Derived independently
- Merge: Delta_1 = 1 and Delta moves by +-1. Once Delta_t = 0 with t >= 1, both strategies hold the same record and the same number of pulls left, so Delta stays at 0 and never goes negative.
- c_t is F_t-measurable. Each record is a prefix of the union, and the positions read depend only on earlier results, so the likelihood factorizes into the product of the Beta posteriors of U_t.
- Cov(theta, ell(theta)) = (p - m)/S, via psi(a+1) = psi(a) + 1/a. f(U) equals the weight H of the record form, and f(U_0) = 0 at equal means.
- The split regroups Phi = E[(Delta_n - 1) phi].

## Fixes
1. "If Delta_t = 0" needs t >= 1. Also say that Delta moves in steps of +-1 from Delta_1 = 1.
2. Give the reason the posterior is the Beta posterior of U_t: the likelihood factorizes. Define F_t by the prefix values.
3. Say that G depends on F_sigma only through the coupled state.
4. Say that the constant 1 contributes E[phi] = f(U_0) = 0. Note that the theorem holds at every v for this tie rule.
5. The script does not print "Phi never negative": it follows from the printed ratio 0.079 < 1. The run time is 41 s.
6. (Script) Guard the division at a prior with no positive term.

## Checks
- Tie rule: `r >= 0` in the script and `D >= 0` in `spread.py`, which matches the text.
- Rerun of `long_horizons/two_armed_split.py`: reproduced `results/two-armed-split.txt` exactly.
- Own brute force: enumerated full stacks at 40 priors, n 3 to 6. E[phi Delta_n], the sum of c_t f(U_t) and the split matched `spread.phi` to 1.3e-13. Delta never went negative, and every close lacked a loss.
- Not checked: the 4,603-prior one-off sample, the 300,000-state growth, and the close-lacks-a-loss claim (tested only).
