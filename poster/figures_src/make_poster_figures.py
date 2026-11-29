"""Poster versions of two report figures: the same data and colours, larger type, panels stacked.

  python poster/figures_src/make_poster_figures.py . poster/figures     (from the repository root; needs matplotlib)

REPO is the repository root; the numbers come from results/test_p12/report.json and
results/posthoc/readtime_a_test.json, readtime_b_test.json and bigreader_test.json.
"""
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
BLUE, ORANGE, GRAY, INK, MUTED, GRID = "#0072B2", "#D55E00", "#78909C", "#263238", "#546E7A", "#E3E8EB"
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
    "font.size": 11, "axes.labelsize": 11, "xtick.labelsize": 10.5, "ytick.labelsize": 11,
    "legend.fontsize": 10.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "pdf.fonttype": 42, "savefig.dpi": 300})


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}", facecolor="white", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def point(ax, y, entry, color, key="mean", marker="o", filled=True, size=7.5):
    mean = 100 * entry[key]
    lo, hi = (100 * v for v in entry["ci95"])
    ax.plot([lo, hi], [y, y], color=color, lw=1.7, solid_capstyle="butt", zorder=2)
    ax.plot(mean, y, marker=marker, ms=size, mec=color, mew=1.7, mfc=color if filled else "white", zorder=3)
    return mean, hi


def axes_rows(ax, labels, limits):
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(len(labels) - 0.5, -0.5)
    ax.set_xlim(*limits)
    ax.grid(axis="x", color=GRID, lw=0.9, zorder=0)
    ax.tick_params(axis="y", length=0, pad=7)


def main_results():
    data = load("results/test_p12/report.json")["accuracy"]
    rows = [("noop", "Initial memory only"), ("zero_shot", "Zero-shot prompt"), ("six_shot", "Six-shot prompt"),
            ("sft", "SFT (3 seeds)"), ("gold", "Gold memory")]
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    axes_rows(ax, [label for _, label in rows], (40, 100))
    for i, (cond, _) in enumerate(rows):
        for arm, dy, color, marker in (("crud", -0.17, BLUE, "o"), ("scope", 0.17, ORANGE, "s")):
            mean, hi = point(ax, i + dy, data[cond][arm]["all"], color, key="accuracy", marker=marker)
            ax.text(hi + 0.9, i + dy, f"{mean:.1f}", va="center", ha="left", fontsize=10, color=INK)
            print(f"main {cond:9s} {arm:5s} {mean:.1f}")
    ax.set_xlabel("Test QA accuracy (%)")
    fig.legend([Line2D([], [], color=BLUE, marker="o", lw=1.7, ms=7.5),
                Line2D([], [], color=ORANGE, marker="s", lw=1.7, ms=7.5)],
               ["CRUD", "Scope-aware"], loc="lower center", bbox_to_anchor=(0.62, 0.9), ncol=2,
               frameon=False, columnspacing=1.6, handlelength=1.6)
    save(fig, "poster_main_results")


def readtime():
    a4 = load("results/posthoc/readtime_a_test.json")["by_unit"]["episode"]["all"]
    b4 = load("results/posthoc/readtime_b_test.json")["sets"]["sft"]["by_unit"]["episode"]["all"]
    big = load("results/posthoc/bigreader_test.json")["larger"]
    a30 = big["a"]["by_unit"]["episode"]["all"]
    b30 = big["b"]["sets"]["sft"]["by_unit"]["episode"]["all"]
    panels = [
        ("(a) Memory vs. raw history",
         [("history", "Raw history", GRAY), ("sft_crud", "CRUD memory", BLUE), ("sft_scope", "Scope-aware memory", ORANGE)],
         a4, a30, (50, 94)),
        ("(b) Same scope-aware memories, other displays",
         [("original", "Original display", ORANGE), ("sentences", "As CRUD sentences", ORANGE),
          ("compact", "Compact display", ORANGE), ("crud", "CRUD's own memory", BLUE)],
         b4, b30, (76, 94)),
    ]
    fig, axes = plt.subplots(2, 1, figsize=(4.4, 4.25), gridspec_kw={"height_ratios": [3, 4], "hspace": 0.95})
    for ax, (title, rows, small, large, lim) in zip(axes, panels):
        axes_rows(ax, [label for _, label, _ in rows], lim)
        for i, (key, _, color) in enumerate(rows):
            mean, hi = point(ax, i - 0.16, small[key], color, marker="o", filled=True)
            mean30, hi30 = point(ax, i + 0.16, large[key], color, marker="s", filled=False, size=7)
            ax.text(max(hi, hi30) + 0.6, i, f"{mean:.1f}", va="center", ha="left", fontsize=10, color=INK)
            print(f"readtime {key:9s} 4B {mean:.1f}  30B {mean30:.1f}")
        ax.set_title(title, loc="left", fontsize=11, color=INK, weight="bold", pad=9, x=-0.52)
        ax.set_xlabel("Test QA accuracy (%)")
    fig.legend([Line2D([], [], color=INK, marker="o", lw=1.7, ms=7.5),
                Line2D([], [], color=INK, marker="s", mfc="white", lw=1.7, ms=7)],
               ["4B reader (values shown)", "30B-A3B reader"], loc="lower center", bbox_to_anchor=(0.5, 0.965),
               ncol=2, frameon=False, columnspacing=1.6, handlelength=1.6)
    save(fig, "poster_readtime")


main_results()
readtime()
print("wrote poster_main_results and poster_readtime (PDF and PNG)")
