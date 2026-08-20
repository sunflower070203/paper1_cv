"""Generate Fig. 1: data-budget accuracy curves on NEU (few-shot) + CIFAR-10 control.

All numbers are taken from docs/results.md (verified training logs).
Run with the bundled Python runtime (has matplotlib):
    <bundled-python> paper/make_fig1.py
Outputs paper/figs/fig1_fewshot_curve.pdf and .png.
"""

from __future__ import annotations

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "figs")
os.makedirs(OUT_DIR, exist_ok=True)

# x positions (per-class training images on NEU)
N = np.array([20, 50, 100, 229])

# mean val acc over seeds (20/50: 3 seeds; 100/229: seed 0)
# std is None where only one seed was run.
methods = {
    "none": {
        "mean": np.array([88.89, 93.80, 97.22, 99.72]),
        "std": [1.83, 1.16, None, None],
    },
    "SE": {
        "mean": np.array([91.48, 97.22, 98.89, 99.72]),
        "std": [0.80, 1.73, None, None],
    },
    "CBAM": {
        "mean": np.array([92.50, 97.31, 99.17, 99.44]),
        "std": [1.82, 0.43, None, None],
    },
    "Improved (ours)": {
        "mean": np.array([93.33, 97.69, 99.17, 99.44]),
        "std": [0.97, 1.40, None, None],
    },
}

ORDER = ["none", "SE", "CBAM", "Improved (ours)"]
STYLE = {
    "none": dict(color="#7f7f7f", marker="o", ls="--", lw=1.4),
    "SE": dict(color="#4c72b0", marker="s", ls="-", lw=1.4),
    "CBAM": dict(color="#dd8452", marker="^", ls="-", lw=1.4),
    "Improved (ours)": dict(color="#c44e52", marker="D", ls="-", lw=1.8),
}

plt.rcParams.update(
    {
        "font.size": 8,
        "axes.labelsize": 9,
        "axes.titlesize": 9,
        "legend.fontsize": 7.5,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "axes.linewidth": 0.8,
        "font.family": "DejaVu Sans",
    }
)

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), dpi=300)

# ---- left: accuracy vs data budget ----
ax = axes[0]
for name in ORDER:
    m = methods[name]
    s = STYLE[name]
    ax.plot(N, m["mean"], label=name, **s)
    yerr = np.array(
        [
            (v if v is not None else 0.0) for v in m["std"]
        ]
    )
    has_std = np.array([v is not None for v in m["std"]])
    ax.errorbar(
        N[has_std],
        m["mean"][has_std],
        yerr=yerr[has_std],
        fmt="none",
        ecolor=s["color"],
        elinewidth=1.0,
        capsize=2.5,
    )
ax.set_xscale("log")
ax.set_xticks(N)
ax.set_xticklabels(["20", "50", "100", "229\n(full)"])
ax.set_xlabel("Training images per class (log scale)")
ax.set_ylabel("Validation accuracy (%)")
ax.set_ylim(86, 100.5)
ax.set_title("(a) NEU few-shot curve")
ax.grid(True, which="both", axis="y", ls=":", lw=0.5, alpha=0.6)
ax.legend(loc="lower right", frameon=True, framealpha=0.9)

# ---- right: accuracy gap relative to SE ----
ax = axes[1]
se = methods["SE"]["mean"]
gaps = {
    "none": methods["none"]["mean"] - se,
    "CBAM": methods["CBAM"]["mean"] - se,
    "Improved (ours)": methods["Improved (ours)"]["mean"] - se,
}
for name in ["Improved (ours)", "CBAM", "none"]:
    ax.plot(N, gaps[name], label=name, **STYLE[name])
ax.axhline(0.0, color="k", ls=":", lw=0.8)
ax.set_xscale("log")
ax.set_xticks(N)
ax.set_xticklabels(["20", "50", "100", "229\n(full)"])
ax.set_xlabel("Training images per class (log scale)")
ax.set_ylabel("Accuracy gap vs SE (pp)")
ax.set_ylim(-4.0, 2.6)
ax.set_title("(b) Gap to SE narrows with data")
ax.grid(True, which="both", axis="y", ls=":", lw=0.5, alpha=0.6)
ax.legend(loc="lower right", frameon=True, framealpha=0.9)
ax.annotate(
    "+1.85 pp",
    xy=(20, 1.85),
    xytext=(26, 1.85),
    fontsize=7.5,
    color="#c44e52",
)

fig.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "fig1_fewshot_curve.pdf"))
fig.savefig(os.path.join(OUT_DIR, "fig1_fewshot_curve.png"), dpi=300)
print("saved", os.path.join(OUT_DIR, "fig1_fewshot_curve.pdf"))
print("saved", os.path.join(OUT_DIR, "fig1_fewshot_curve.png"))
