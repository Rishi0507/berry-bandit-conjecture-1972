"""Draw the README figures from the search code and the saved results. Run: python charts.py"""
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, LogNorm
from numba import njit

from berry import _meets_hypotheses, deep_search, new_stats

# Light-mode reference palette.
BLUE_RAMP = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
SERIES = ["#257de0", "#f47230", "#00b894"]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
ROOT = Path(__file__).parent
OUT = ROOT / "figures"

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 10,
    "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 1, "axes.axisbelow": True,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "lines.linewidth": 2, "lines.solid_capstyle": "round", "savefig.dpi": 200,
})


@njit(cache=True)
def coverage(N, lo, hi, bins):
    """Cases of the deep search from Beta(1,1) vs Beta(1,1) that Berry (1972) leaves open (a1 < a2),
    counted by pulls left n and by log10 of the odds a1/b1."""
    H = np.zeros((N + 1, bins), np.int64)
    width = (hi - lo) / bins
    for t in range(N):
        for i in range(t + 1):
            for j in range(t - i + 1):
                for k in range(t - i - j + 1):
                    a1, b1, a2, b2 = 1.0 + i, 1.0 + j, 1.0 + k, 1.0 + t - i - j - k
                    if a1 < a2 and _meets_hypotheses(a1, b1, a2, b2):
                        H[N - t, int((np.log10(a1 / b1) - lo) / width)] += 1
    return H


def coverage_map(N=500, step=5):
    lo, hi, bins = -2.75, 2.75, 55
    H = coverage(N, lo, hi, bins)[1:].reshape(N // step, step, bins).sum(axis=1)
    x, y = np.logspace(lo, hi, bins + 1), np.arange(0, N + 1, step) + 0.5
    fig, ax = plt.subplots(figsize=(8, 5))
    cmap = LinearSegmentedColormap.from_list("blue", BLUE_RAMP)
    mesh = ax.pcolormesh(x, y, np.ma.masked_equal(H, 0), cmap=cmap, norm=LogNorm(), rasterized=True)
    ax.set_xscale("log")
    odds = np.logspace(lo, np.log10(N - 1), 200)
    ax.plot(odds, odds + 1, color=INK2, linewidth=1.5, linestyle=(0, (6, 4)))
    ax.annotate("n = a1/b1 + 1: Zhang and Wu (2023)\nprove the cases below this line", xy=(120, 121),
                xytext=(0.7, 140), color=INK, fontsize=9, ha="center",
                bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor=AXIS),
                arrowprops=dict(arrowstyle="-", color=INK2, linewidth=1))
    ax.set(xlabel="odds of machine 1, a1/b1 (log scale)", ylabel="pulls left, n", ylim=(0, N))
    ax.set_title("Where the search looked: cases that Berry (1972) leaves open", pad=22)
    ax.text(0, 1.015, "500-pull search from Beta(1,1) vs Beta(1,1). Every shaded cell above the dashed line "
            "is outside both known proofs.", transform=ax.transAxes, color=INK2, fontsize=9, va="bottom")
    bar = fig.colorbar(mesh, ax=ax, pad=0.02)
    bar.set_label("checked cases in the cell", color=INK2)
    bar.outline.set_visible(False)
    ax.grid(False)
    save(fig, "coverage.png")
    return H.sum()


def margins(prior, horizons):
    """Q1 - Q2 at the given prior for each horizon."""
    out = []
    for n in horizons:
        counts, worst = new_stats()
        q1, q2 = deep_search(n, *map(float, prior), counts, worst)
        out.append(q1 - q2)
    return np.array(out)


def exploration_bonus(n_max=150):
    ns = np.arange(1, n_max + 1)
    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4.2), sharex=True)
    pairs = [((1, 1, 2, 2), "Beta(1,1) vs Beta(2,2)"), ((1, 1, 5, 5), "Beta(1,1) vs Beta(5,5)"),
             ((2, 1, 4, 2), "Beta(2,1) vs Beta(4,2)")]
    for (prior, name), color in zip(pairs, SERIES):
        m = margins(prior, ns)
        left.plot(ns, m, color=color, label=name)
        left.annotate(f"{m[-1]:.3f}", (ns[-1], m[-1]), xytext=(4, 0), textcoords="offset points",
                      va="center", fontsize=9, color=INK)
    left.set_title("Berry's conditions hold: equal means,\nmachine 1 tried less")
    left.set(xlabel="pulls left, n", ylabel="Q1 - Q2, extra expected wins\nfrom pulling machine 1 first")
    left.legend(frameon=False, fontsize=9, loc="lower right")
    left.set_ylim(bottom=0)

    m = margins((3, 2, 1, 1), ns)
    flip = int(ns[np.argmax(m < 0)])
    right.axhline(0, color=INK2, linewidth=1.5, linestyle=(0, (6, 4)))
    right.plot(ns, m, color=SERIES[0], label="Beta(3,2) vs Beta(1,1)")
    right.plot([flip], [m[flip - 1]], "o", color=SERIES[0], markersize=8, markeredgecolor="white", markeredgewidth=2)
    right.annotate(f"from n = {flip}, machine 2 is the better first pull", (flip, m[flip - 1]),
                   xytext=(12, 14), textcoords="offset points", fontsize=9, color=INK)
    right.set_title("Conditions fail: machine 1 looks better (0.6 vs 0.5)\nbut has more data (a + b: 5 vs 2)")
    right.set(xlabel="pulls left, n")
    right.legend(frameon=False, fontsize=9, loc="upper right")
    fig.tight_layout()
    save(fig, "exploration-bonus.png")
    return flip


def run_summary():
    names = {"grid-100": "Grid, whole numbers, n up to 99", "grid-30-quarters": "Grid, quarters, n up to 29",
             "grid-30-tenths": "Grid, tenths, n up to 29", "deep-500": "Long, whole numbers, n up to 500",
             "deep-400": "Long, whole numbers, n up to 400", "deep-300-half": "Long, halves, n up to 300"}
    rows = []
    for stem, label in names.items():
        text = (ROOT / "results" / (stem + ".txt")).read_text()
        unproven = int(re.search(r"\(([\d,]+) not covered", text).group(1).replace(",", ""))
        rows.append((unproven / 1e6, label))
    rows.sort()
    fig, ax = plt.subplots(figsize=(8, 3.4))
    y = np.arange(len(rows))
    ax.barh(y, [r[0] for r in rows], height=0.5, color=SERIES[0])
    for yi, (value, _) in zip(y, rows):
        ax.text(value + 4, yi, f"{value:.0f}M", va="center", fontsize=9, color=INK)
    ax.set_yticks(y, [r[1] for r in rows])
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("checked cases outside both known proofs, millions")
    ax.set_title("No counterexample in any run")
    ax.set_xlim(0, max(r[0] for r in rows) * 1.12)
    fig.tight_layout()
    save(fig, "runs.png")


def decay_rate():
    """Measured decay exponents of Q1 - Q2 and the proven long-run rate r, from results/decay-rate.txt."""
    rows = {}
    for line in (ROOT / "results" / "decay-rate.txt").read_text().splitlines():
        name, r, rates = re.match(r"(.+?)  r ([\d.]+)  exponents ([\d. ]+?)  D_n", line).groups()
        rows[name] = float(r), [float(x) for x in rates.split()]
    ns = [20, 40, 80, 160, 320]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    names = ["Beta(1, 1) vs Beta(1, 2)", "Beta(1, 0.5) vs Beta(1, 1)", "Beta(1, 0.1) vs Beta(1, 0.3)"]
    for name, color in zip(names, SERIES):
        r, rates = rows[name]
        ax.axhline(r, color=color, linewidth=1.5, linestyle=(0, (6, 4)))
        ax.plot(ns, rates, "o-", color=color, label=name, markersize=8, markeredgecolor="white", markeredgewidth=2)
        ax.annotate(f"proven rate {r:.3f}", (20, r), xytext=(0, 4), textcoords="offset points", fontsize=9, color=INK)
        ax.annotate(f"{rates[-1]:.3f}", (320, rates[-1]), xytext=(8, 0), textcoords="offset points",
                    va="center", fontsize=9, color=INK)
    ax.set_xscale("log", base=2)
    ax.set_xticks(ns, [f"{n} to {2 * n}" for n in ns])
    ax.set_xlim(18, 400)
    ax.set_ylim(0, 0.38)
    ax.set(xlabel="pulls left, n (log scale)", ylabel="decay exponent of Q1 - Q2")
    ax.set_title("The lead of machine 1 decays, at rates that climb toward the proven ones", pad=30)
    ax.legend(frameon=False, fontsize=9, loc="lower left", bbox_to_anchor=(-0.01, 0.995), ncols=3)
    fig.tight_layout()
    save(fig, "decay-rate.png")


def rays(p="0.5"):
    """The data ratio from which one computation settles the conjecture (Step 23), from results/rays.txt."""
    head, *rows = (ROOT / "results" / "rays.txt").read_text().splitlines()[1:]
    ns = [int(n) for n in head.split("=")[1].split()]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.axhline(1, color=INK2, linewidth=1.5, linestyle=(0, (6, 4)))
    ax.annotate("s2 = s1: below this line Berry's condition fails", (11, 1), xytext=(0, -13),
                textcoords="offset points", fontsize=9, color=INK)
    chosen = [r.split() for r in rows if r.split()[0] == p and r.split()[1] != "0.1"]
    for (_, s1, *ratios), color in zip(chosen, SERIES):
        ax.plot(ns, [float(x) for x in ratios], "o-", color=color, label=f"s1 = {float(s1):.0f}", markersize=8,
                markeredgecolor="white", markeredgewidth=2)
        ax.annotate(ratios[-1], (ns[-1], float(ratios[-1])), xytext=(8, 0), textcoords="offset points",
                    va="center", fontsize=9, color=INK)
    ax.set_xscale("log")
    ax.set_xticks(ns, ns)
    ax.minorticks_off()
    ax.set_xlim(10, 800)
    ax.set_ylim(0.7, 3.6)
    ax.set(xlabel="pulls left, n (log scale)", ylabel="s2 / s1, data of machine 2 over machine 1")
    ax.set_title(f"Above each line one computation settles the conjecture (mean {p})", pad=30)
    ax.legend(frameon=False, fontsize=9, loc="lower left", bbox_to_anchor=(-0.01, 0.995), ncols=3)
    fig.tight_layout()
    save(fig, "rays.png")


def horizon():
    """Horizons proven for every machine 2 at p = 1/2, against s1 (PROOF.md, Steps 9 and 24)."""
    s1 = np.logspace(0, 4, 200)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    lines = [(5 + 2 * np.sqrt(s1 + 2), "Step 24, mean 0.5: 5 + 2 sqrt(s1 + 2)"), (2 + 3 * (s1 / 2) ** (1 / 3), "Step 24, any mean near 0.5"),
             (np.full(200, 11.0), "Step 9: 11")]
    for (n, name), color in zip(lines, SERIES):
        ax.plot(s1, n, color=color, label=name)
        ax.annotate(f"{int(n[-1])}", (s1[-1], n[-1]), xytext=(6, 0), textcoords="offset points", va="center",
                    fontsize=9, color=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1,000", "10,000"])
    ax.set_yticks([5, 10, 20, 50, 100, 200], ["5", "10", "20", "50", "100", "200"])
    ax.minorticks_off()
    ax.set(xlabel="data on machine 1, s1 (log scale)", ylabel="pulls left, n (log scale)")
    ax.set_title("Horizons proven for every machine 2: all n up to each line", pad=30)
    ax.legend(frameon=False, fontsize=9, loc="lower left", bbox_to_anchor=(-0.01, 0.995), ncols=3)
    fig.tight_layout()
    save(fig, "horizon.png")


def proven_map(s1=100):
    """The pairs (s2, n) that PROOF.md settles for p = 1/2 and one s1 by explicit bounds: Steps 21, 22 and 24."""
    s2 = np.geomspace(s1, 1e8, 1500)
    step24 = s2 - s1 + 5 + 2 * np.sqrt(s2 + 2)
    step21 = np.exp(np.minimum(s2 / (45 * (s1 + 1) * 16), 60))
    step22 = s2 >= 1440 * 32 * (s1 + 1) * np.log(4 * (s1 + 2))
    top = 1e9
    proven = np.where(step22, top, np.minimum(np.maximum(step24, step21), top))
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.fill_between(s2, 1, proven, color=BLUE_RAMP[1], linewidth=0)
    ax.plot(s2, proven, color=SERIES[0])
    for x, y, text in ((1.5e5, 30, "Proven\nStep 24: every n up to\ns2 - s1 + 5 + 2 sqrt(s2 + 2)"),
                       (1.1e7, 3e6, "Proven\nSteps 21 and 22:\nmachine 2 has far\nmore data"),
                       (3e3, 3e6, "Open below an unknown N\nStep 14 proves every n >= N,\nand gives no value for N")):
        ax.text(x, y, text, ha="center", va="center", fontsize=9, color=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(s1, 1e8)
    ax.set_ylim(1, top)
    ax.minorticks_off()
    ax.set(xlabel="data on machine 2, s2 (log scale)", ylabel="pulls left, n (log scale)")
    ax.set_title(f"What the explicit bounds settle for p = 1/2 and s1 = {s1}")
    fig.tight_layout()
    save(fig, "proven-map.png")


def flip_map(n=16, s1=3.0, s2=12.0):
    """Step 28 at mean 1/2: g(th) - g(1 - th) on th1 + th2 > 1, with the prior's density as contours."""
    import sys
    sys.path.insert(0, str(ROOT / "long_horizons"))
    from spread import coef, lag, table
    m = 241
    T = (np.arange(m) + 0.5) / m
    G = lag(n, coef(n, table(n, 0.5, s1, s2)), T)
    X1, X2 = np.meshgrid(T, T, indexing="ij")
    F = np.ma.masked_where(X1 + X2 <= 1, (G - G[::-1, ::-1]) / np.abs(G).max())
    cmap = LinearSegmentedColormap.from_list("diverging", ["#ec4647", "#f5a3a3", "#efefef", "#9dc8f7", "#2370cd"])
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    mesh = ax.pcolormesh(T, T, F.T, cmap=cmap, vmin=-1, vmax=1, rasterized=True)
    dens = np.exp((s1 / 2 - 1) * np.log(X1 * (1 - X1)) + (s2 / 2 - 1) * np.log(X2 * (1 - X2)))
    dens = np.ma.masked_where(X1 + X2 <= 1, dens / dens.max())
    ax.contour(T, T, dens.T, levels=[0.1, 0.4, 0.8], colors=INK2, linewidths=1)
    ax.plot([0.5, 0.5], [0.5, 1], color=INK, linewidth=1, linestyle=(0, (4, 3)))
    ax.plot([0.5, 1], [0.5, 0.5], color=INK, linewidth=1, linestyle=(0, (4, 3)))
    ax.plot([0, 1], [1, 0], color=AXIS, linewidth=1)
    for x, y, text in ((0.75, 0.86, "both above 1/2:\nholds everywhere"), (0.80, 0.30, "machine 1 good:\nholds almost\neverywhere"),
                       (0.27, 0.84, "machine 2 good:\noften fails"), (0.27, 0.27, "mirror image\nof the upper half,\nnot needed")):
        ax.text(x, y, text, ha="center", va="center", fontsize=9, color=INK,
                bbox=dict(facecolor="white", alpha=0.75, edgecolor="none", pad=2))
    ax.set_aspect("equal")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.grid(False)
    ax.set(xlabel="true chance of machine 1, the one with less data", ylabel="true chance of machine 2")
    ax.set_title(f"Lag minus lag with every result flipped, n = {n}, s1 = {s1:g}, s2 = {s2:g}")
    ax.text(0.02, 0.02, "grey lines: prior weight", transform=ax.transAxes, fontsize=8, color=INK2)
    bar = fig.colorbar(mesh, ax=ax, shrink=0.8)
    bar.set_label("share of the largest lag (blue: flip inequality holds)", color=INK2)
    bar.outline.set_visible(False)
    fig.tight_layout()
    save(fig, "flip.png")


def corner_margin():
    """Step 28: least scale-free margin found, times n, at the corner s1 n ~ 2.4, from results/one-armed.txt
    (one unknown arm) and results/long-spread.txt (two arms)."""
    def read(name, pattern):
        rows = [re.search(pattern, line) for line in (ROOT / "results" / name).read_text().splitlines()]
        return [(int(m[1]), float(m[2]), float(m[3])) for m in rows if m]
    one = [(n, r) for n, x, r in read("one-armed.txt", r"^n = (\d+), p = [\d.e-]+, s = [\d.e-]+ \(s n = ([\d.]+)\): R = [\d.]+, n R = ([\d.]+)") if x < 3]
    two = [(n, r) for n, x, r in read("long-spread.txt", r"^n = (\d+), p = [\d.e-]+, s1 = ([\d.e-]+), s2 = [\d.e-]+: D = [\d.e+-]+, R = [\d.]+, n R = ([\d.]+)")
           if n * x < 3]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for rows, color, text, offset, va in ((one, SERIES[0], "one unknown arm\n(machine 2 known)", (10, 0), "center"),
                                         (two, SERIES[1], "two arms,\nmachine 2 with much data", (0, -14), "top")):
        n, r = zip(*rows)
        ax.plot(n, r, "o-", color=color, markersize=8, markeredgecolor="white", markeredgewidth=2)
        ax.annotate(f"{text}: {r[-1]:.2f}", (n[-1], r[-1]), xytext=offset, textcoords="offset points", va=va,
                    ha="left" if va == "center" else "center", fontsize=9, color=INK)
    ax.set_xscale("log", base=2)
    ax.set_xticks([16, 32, 64, 128, 256, 512], ["16", "32", "64", "128", "256", "512"])
    ax.set_xlim(13, 1600)
    ax.set_ylim(0, 3.6)
    ax.set(xlabel="pulls, n (log scale)", ylabel="n times least margin R found")
    ax.set_title("Least margin found is about 2.9/n and stayed positive (one arm to n = 512, two arms to n = 64)")
    ax.plot([13, 540], [2.865, 2.865], color=INK2, linewidth=1.5, linestyle=(0, (6, 4)))
    ax.annotate("heuristic limit 2.865", (13.5, 2.865), xytext=(0, -12), textcoords="offset points", fontsize=9, color=INK2)
    ax.text(14, 0.12, "R = 0 would break the claim", fontsize=9, color=INK2)
    fig.tight_layout()
    save(fig, "corner-margin.png")


def margin_rates():
    """Step 28: least one-armed margin found against n, in the corner (s n ~ 2.4) and at s = 1, from results/one-armed.txt."""
    lines = (ROOT / "results" / "one-armed.txt").read_text().splitlines()
    rows = [re.search(r"^n = (\d+), p = [\d.e-]+, s = [\d.e-]+ \(s n = ([\d.]+)\): R = ([\d.]+)", line) for line in lines]
    corner = [(int(m[1]), float(m[3])) for m in rows if m and float(m[2]) < 3]
    fixed = [(int(m[1]), float(m[2])) for m in (re.search(r"^s = 1, n = (\d+): least R on the grid ([\d.]+)", line) for line in lines) if m]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for rows, color, text in ((fixed, SERIES[0], "s = 1"), (corner, SERIES[1], "corner, s n near 2.4")):
        n, r = zip(*rows)
        ax.plot(n, r, "o-", color=color, markersize=8, markeredgecolor="white", markeredgewidth=2)
        ax.annotate(text, (n[-1], r[-1]), xytext=(10, 0), textcoords="offset points", va="center", fontsize=9, color=INK)
    x = np.array([14, 560])
    for y, text in ((2.865 / x, "2.865/n (heuristic)"), (1.86 / np.sqrt(x), "1.86/sqrt(n) (fit)")):
        ax.plot(x, y, color=INK2, linewidth=1.5, linestyle=(0, (6, 4)))
        ax.annotate(text, (x[0], y[0]), xytext=(4, 6), textcoords="offset points", fontsize=9, color=INK2)
    ax.set_xscale("log", base=2); ax.set_yscale("log")
    ax.set_xticks([16, 32, 64, 128, 256, 512], ["16", "32", "64", "128", "256", "512"])
    ax.set_xlim(13, 1600)
    ax.set(xlabel="pulls, n (log scale)", ylabel="least margin R found (log scale)")
    ax.set_title("One unknown arm: the least margin falls like 1/n in the corner and like 1/sqrt(n) at s = 1")
    fig.tight_layout()
    save(fig, "margin-rates.png")


def margin_law():
    """Step 28: least one-armed margin found, times sqrt(n / s), against s, from results/one-armed.txt."""
    lines = (ROOT / "results" / "one-armed.txt").read_text().splitlines()
    fixed = [m for m in (re.search(r"^s = ([\d.]+), n = (\d+): least R on (?:the|a log) grid ([\d.]+)", line) for line in lines) if m]
    rows = [re.search(r"^n = (\d+), p = [\d.e-]+, s = ([\d.e-]+) \(s n = ([\d.]+)\): R = [\d.]+, n R = ([\d.]+)", line) for line in lines]

    corner = sorted((float(m[2]), float(m[4]) / np.sqrt(int(m[1]) * float(m[2]))) for m in rows if m and float(m[3]) < 3)   # n R / sqrt(n s)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    series = [(sorted((float(m[1]), np.sqrt(int(m[2]) / float(m[1])) * float(m[3])) for m in fixed if int(m[2]) == n), SERIES[i], f"n = {n}, fixed s")
              for i, n in enumerate((64, 128))] + [(corner, SERIES[2], "corner, s near 2.4/n,\nn = 512 to 16")]
    for rows, color, text in series:
        s, y = zip(*rows)
        ax.plot(s, y, "o-", color=color, markersize=8, markeredgecolor="white", markeredgewidth=2)
        end = 0 if text.startswith("corner") else -1
        ax.annotate(text, (s[end], y[end]), xytext=(0, -16) if end == 0 else (10, 0), textcoords="offset points",
                    va="top" if end == 0 else "center", ha="left", fontsize=9, color=INK)
    ax.plot([0.003, 40], [1.86, 1.86], color=INK2, linewidth=1.5, linestyle=(0, (6, 4)))
    ax.annotate("1.86", (0.0032, 1.86), xytext=(0, 6), textcoords="offset points", fontsize=9, color=INK2)
    ax.set_xscale("log")
    ax.set_xlim(0.003, 300); ax.set_ylim(0, 2.6)
    ax.set(xlabel="prior data on the unknown arm, s (log scale)", ylabel="sqrt(n / s) times least margin R found")
    ax.set_title("One unknown arm: the least margin found is within about 10% of 1.86 sqrt(s / n) at every s tried")
    fig.tight_layout()
    save(fig, "margin-law.png")


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    print("coverage map cases:", f"{coverage_map():,}")
    print("exploration bonus flips at n =", exploration_bonus())
    run_summary()
    decay_rate()
    rays()
    horizon()
    proven_map()
    flip_map()
    corner_margin()
    margin_rates()
    margin_law()
    print("figures written to", OUT.resolve())
