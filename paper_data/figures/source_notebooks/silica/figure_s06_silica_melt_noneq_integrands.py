"""Figure S6: integrands of the nonequilibrium switching of the silica melt (3300 K, 5 GPa).

Forward (lambda 0->1) and backward (1->0) integrands, averaged over four cycles and lambda bins, at
t_s = 1 ns (step 1) and 2 ns (steps 2 and 3), with the equilibrium HTI integrand (points).

Reads silica/output/melt_3300K_5GPa_noneq/integrands.csv;
writes paper_data/figures/si/figure_s06_silica_melt_noneq_integrands.pdf.
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "silica" / "output" / "melt_3300K_5GPa_noneq" / "integrands.csv"
OUT = ROOT / "paper_data" / "figures" / "si" / "figure_s06_silica_melt_noneq_integrands.pdf"

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Times"],
                     "mathtext.fontset": "stix", "font.size": 9})
STEPS = {"00.soft_on": "Step 1: soft-core LJ on", "01.deep_on": "Step 2: DP on",
         "02.soft_off": "Step 3: soft-core LJ off"}
rows = list(csv.DictReader(open(DATA)))


def get(step, kind, col):
    return np.array([float(r[col]) for r in rows if r["step"] == step and r["kind"] == kind])


fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.6))
for ax, (step, title) in zip(axes, STEPS.items()):
    ts = next(float(r["switching_time_ps"]) for r in rows if r["step"] == step and r["kind"] == "forward")
    for kind, c, lab in (("forward", "tab:red", r"switching, $\lambda: 0\to1$"),
                         ("backward", "tab:blue", r"switching, $\lambda: 1\to0$")):
        ax.plot(get(step, kind, "lambda"), get(step, kind, "dU_dlambda_eV_atom"), color=c, lw=1.0, label=lab)
    ax.errorbar(get(step, "equilibrium", "lambda"), get(step, "equilibrium", "dU_dlambda_eV_atom"),
                yerr=get(step, "equilibrium", "sem_eV_atom"), fmt="o", ms=2.0, color="k", elinewidth=0.6,
                label="equilibrium HTI", zorder=3)
    if step == "00.soft_on":
        ax.set_yscale("symlog", linthresh=1)
    ax.set_title(f"{title}\n$t_s$ = {ts / 1000:g} ns", fontsize=9)
    ax.set_xlabel(r"$\lambda$")
    ax.set_xlim(0, 1)
axes[0].set_ylabel(r"$\langle\partial U/\partial\lambda\rangle$ [eV/atom]")
axes[2].legend(fontsize=7, frameon=False, loc="best")
fig.tight_layout()
fig.savefig(OUT, dpi=200)
print("saved", OUT)
