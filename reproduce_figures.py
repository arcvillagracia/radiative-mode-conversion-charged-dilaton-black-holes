from __future__ import annotations

import argparse
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from paper_equations import (  # noqa: E402
    C_MINUS,
    C_PLUS,
    C_SCALAR_EM,
    DELTA_HELICITY_MINUS,
    DELTA_HELICITY_PLUS,
    angular_power_equal_parity,
    critical_impact_parameter,
    entropy_bh,
    hawking_temperature,
    y30_sq,
)


def _save(fig, stem: str, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / f"{stem}.{ext}", bbox_inches="tight", dpi=300 if ext == "png" else None)
    plt.close(fig)


def fig05(out: Path):
    theta = np.linspace(0.0, np.pi, 721)
    density = C_SCALAR_EM * y30_sq(theta)
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    ax.plot(np.degrees(theta), density)
    ax.set_xlabel("Polar angle (degrees)")
    ax.set_ylabel("Reflected scalar fraction per steradian")
    ax.set_xlim(0, 180)
    ax.set_ylim(bottom=0)
    _save(fig, "fig05_scalar_emission_pattern", out)


def _phase_plot(out: Path, m: int, stem: str, deltas, labels):
    x = np.linspace(-1.0, 1.0, 1201)
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    for delta, label in zip(deltas, labels):
        ax.plot(x, angular_power_equal_parity(x, delta, m=m), label=label)
    ax.set_xlabel(r"$x=\cos\theta$")
    ax.set_ylabel(r"$(dP^{\rm out}_\gamma/d\Omega)/P_g^{\rm in}$ [sr$^{-1}$]")
    ax.set_xlim(-1, 1)
    ax.set_ylim(bottom=0)
    ax.legend(frameon=False)
    _save(fig, stem, out)


def fig06(out: Path):
    _phase_plot(out, 1, "fig06_m1_parity_interference", [0.0, np.pi/2, -np.pi/2], [r"$\delta=0$", r"$\delta=+\pi/2$", r"$\delta=-\pi/2$"])


def fig07(out: Path):
    _phase_plot(out, 3, "fig07_m3_parity_interference", [0.0, np.pi/2, -np.pi/2], [r"$\delta=0$", r"$\delta=+\pi/2$", r"$\delta=-\pi/2$"])


def fig08(out: Path):
    _phase_plot(out, 3, "fig08_prepared_helicity", [DELTA_HELICITY_PLUS, DELTA_HELICITY_MINUS], ["positive prepared helicity", "negative prepared helicity"])


def fig23(out: Path):
    a = np.linspace(0.0, 2.0, 801)
    bc = critical_impact_parameter(a)
    th = hawking_temperature(a)
    sbh = entropy_bh(a)
    bc0 = critical_impact_parameter(0.0)
    th0 = hawking_temperature(0.0)
    sbh0 = entropy_bh(0.0)
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    ax.plot(a, bc / bc0, label=r"$b_c(a)/b_c(0)$")
    ax.plot(a, th / th0, label=r"$T_H(a)/T_H(0)$")
    ax.plot(a, sbh / sbh0, label=r"$S_{BH}(a)/S_{BH}(0)$")
    ax.set_xlabel("Dilaton coupling a")
    ax.set_ylabel("Ratio to Reissner-Nordstrom limit")
    ax.set_xlim(0, 2)
    ax.set_ylim(bottom=0.99)
    ax.legend(frameon=False)
    _save(fig, "fig23_background_ratios", out)


def main():
    parser = argparse.ArgumentParser(description="Reproduce equation-driven P3A figures.")
    parser.add_argument("--figure", choices=["5", "6", "7", "8", "23", "all"], default="all")
    parser.add_argument("--out", type=Path, default=ROOT / "output")
    args = parser.parse_args()
    funcs = {"5": fig05, "6": fig06, "7": fig07, "8": fig08, "23": fig23}
    if args.figure == "all":
        for fn in funcs.values():
            fn(args.out)
    else:
        funcs[args.figure](args.out)


if __name__ == "__main__":
    main()
