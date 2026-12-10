"""Figure S5: nonequilibrium switching of the silica melt (3300 K, 5 GPa) vs switching time t_s.

Top: dA_switch - dA_eq per step (mean +- standard error over four cycles, and the individual cycles),
with the uncertainty of the equilibrium value as a band. Bottom: dissipated energy Q with a 1/t_s line
through the point at the longest t_s.

Reads silica/output/melt_3300K_5GPa_noneq/{result.json,equilibrium_reference.json};
writes paper_data/figures/si/figure_s05_silica_melt_noneq_switching_time.pdf.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "silica" / "output" / "melt_3300K_5GPa_noneq"
OUT = ROOT / "paper_data" / "figures" / "si" / "figure_s05_silica_melt_noneq_switching_time.pdf"

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Times"],
                     "mathtext.fontset": "stix", "font.size": 9})
res = json.load(open(DATA / "result.json"))["steps"]
ref = json.load(open(DATA / "equilibrium_reference.json"))["steps"]
STEPS = [("soft_on", "00.soft_on", "Step 1: soft-core LJ on"), ("deep_on", "01.deep_on", "Step 2: DP on"),
         ("soft_off", "02.soft_off", "Step 3: soft-core LJ off")]

fig, axes = plt.subplots(2, 3, figsize=(7.4, 4.6), gridspec_kw={"height_ratios": [1.3, 1]})
for j, (key, rkey, title) in enumerate(STEPS):
    ax, bx = axes[0, j], axes[1, j]
    eq, eq_err = ref[rkey]["dA"], ref[rkey]["dA_err"]
    d = sorted(res[key].values(), key=lambda v: v["switch_time_ps"])
    ts = np.array([v["switch_time_ps"] for v in d])
    m = np.array([(v["dA"] - eq) * 1e3 for v in d])
    e = np.array([v["dA_err"] * 1e3 for v in d])
    q = np.array([v["Q"] * 1e3 for v in d])
    ax.axhspan(-eq_err * 1e3, eq_err * 1e3, color="0.85", lw=0, label="equilibrium HTI ($\\pm1\\sigma$)")
    ax.axhline(0, color="k", lw=0.6)
    for t, v in zip(ts, d):
        ax.plot(np.full(len(v["dA_cycles"]), t), (np.array(v["dA_cycles"]) - eq) * 1e3, "o", ms=2.8,
                mfc="none", mec="0.25", mew=0.8, zorder=5, label="individual cycles" if t == ts[0] else None)
    ax.errorbar(ts, m, yerr=e, fmt="o-", color="tab:red", ms=4.5, lw=1.0, capsize=2.5, alpha=0.45, zorder=3,
                label="mean $\\pm$ SEM (4 cycles)")
    ax.set_xscale("log")
    ax.set_xticks(ts)
    ax.set_xticklabels([f"{t:g}" for t in ts])
    ax.minorticks_off()
    ax.set_title(f"{title}\n$\\Delta A_\\mathrm{{eq}}$ = {eq:.5f} eV/atom", fontsize=9)
    bx.loglog(ts, q, "s-", color="tab:blue", ms=4, lw=1.0, label="$Q$")
    bx.loglog(ts, q[-1] * ts[-1] / ts, "k--", lw=0.8, label=r"$\propto 1/t_s$")
    bx.set_xticks(ts)
    bx.set_xticklabels([f"{t:g}" for t in ts])
    bx.minorticks_off()
    bx.set_xlabel(r"switching time $t_s$ [ps]")
axes[0, 0].set_ylabel(r"$\Delta A_\mathrm{switch}-\Delta A_\mathrm{eq}$ [meV/atom]")
axes[1, 0].set_ylabel("dissipated energy $Q$\n[meV/atom]")
lim = max(abs(np.array(a.get_ylim())).max() for a in axes[0])
for a in axes[0]:
    a.set_ylim(-lim, lim)
qlo = min(a.get_ylim()[0] for a in axes[1])
qhi = max(a.get_ylim()[1] for a in axes[1])
for a in axes[1]:
    a.set_ylim(qlo, qhi)
axes[0, 0].legend(fontsize=7, frameon=False, loc="lower right")
axes[1, 2].legend(fontsize=7, frameon=False, loc="lower left")
fig.tight_layout()
fig.savefig(OUT, dpi=200)
print("saved", OUT)
