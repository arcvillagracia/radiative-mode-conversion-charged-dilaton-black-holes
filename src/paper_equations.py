"""Reference equations for the P3A public reproduction package.

Author: Al Rey Villagracia
Affiliation: Department of Physics, De La Salle University, Manila, Philippines 0922
Email: al.villagracia@dlsu.edu.ph
"""
from __future__ import annotations

import numpy as np

PI = np.pi

# Paper parameter set used by Figs. 5-8.
C_PLUS = 0.0829344498
C_MINUS = 0.0530979553
C_SCALAR_EM = 0.5242898565
DELTA_SRC = 0.18695988
DELTA_HELICITY_PLUS = 1.75775621
DELTA_HELICITY_MINUS = -1.38383645


def y30_sq(theta: np.ndarray | float) -> np.ndarray:
    """Unit-normalized |Y_30|^2 used in Fig. 5."""
    theta = np.asarray(theta, dtype=float)
    c = np.cos(theta)
    return 7.0 / (4.0 * PI) * ((5.0 * c**3 - 3.0 * c) / 2.0) ** 2


def k31(x: np.ndarray | float) -> np.ndarray:
    """K(x) from Eq. (251) for l=3, m=1."""
    x = np.asarray(x, dtype=float)
    return 21.0 / (768.0 * PI) * (x**2 * (15.0 * x**2 - 11.0) ** 2 + (5.0 * x**2 - 1.0) ** 2)


def j31(x: np.ndarray | float) -> np.ndarray:
    """J(x) from Eq. (251) for l=3, m=1."""
    x = np.asarray(x, dtype=float)
    return 21.0 / (384.0 * PI) * x * (15.0 * x**2 - 11.0) * (5.0 * x**2 - 1.0)


def k33(x: np.ndarray | float) -> np.ndarray:
    """K_33(x) from Eq. (255)."""
    x = np.asarray(x, dtype=float)
    return 105.0 / (256.0 * PI) * (1.0 - x**2) ** 2 * (1.0 + x**2)


def j33(x: np.ndarray | float) -> np.ndarray:
    """J_33(x) from Eq. (255)."""
    x = np.asarray(x, dtype=float)
    return 105.0 / (128.0 * PI) * x * (1.0 - x**2) ** 2


def angular_power_equal_parity(
    x: np.ndarray | float,
    delta: float,
    *,
    m: int,
    c_plus: float = C_PLUS,
    c_minus: float = C_MINUS,
) -> np.ndarray:
    """Angular EM power density for equal incident parity energies.

    This is Eq. (251) for m=1 and its Eq. (255) m=3 analogue.
    """
    if m == 1:
        k, j = k31(x), j31(x)
    elif m == 3:
        k, j = k33(x), j33(x)
    else:
        raise ValueError("This reference package implements the paper's m=1 and m=3 cases.")
    return 0.5 * (c_plus + c_minus) * k - np.sqrt(c_plus * c_minus) * j * np.sin(delta)


def radial_parameters(a: np.ndarray | float, M: float = 1.0, Q: float = 0.8):
    """r_+, r_- from Eq. (E12), holding M and Q fixed."""
    a = np.asarray(a, dtype=float)
    disc = M * M - (1.0 - a * a) * Q * Q
    if np.any(disc <= 0.0):
        raise ValueError("Parameters must remain in the nonextremal real branch.")
    rp = M + np.sqrt(disc)
    rm = (1.0 + a * a) * Q * Q / rp
    return rp, rm


def lapse_f(r, a, rp, rm):
    r = np.asarray(r, dtype=float)
    a = np.asarray(a, dtype=float)
    return (1.0 - rp / r) * (1.0 - rm / r) ** ((1.0 - a * a) / (1.0 + a * a))


def areal_R(r, a, rm):
    r = np.asarray(r, dtype=float)
    a = np.asarray(a, dtype=float)
    return r * (1.0 - rm / r) ** (a * a / (1.0 + a * a))


def photon_orbit(a: np.ndarray | float, M: float = 1.0, Q: float = 0.8):
    """Exterior photon orbit from Eq. (E8)."""
    a = np.asarray(a, dtype=float)
    rp, rm = radial_parameters(a, M, Q)
    aa = a * a
    B = 3.0 * rp + (3.0 - aa) / (1.0 + aa) * rm
    rad = B * B - 32.0 * rp * rm / (1.0 + aa)
    if np.any(rad <= 0.0):
        raise ValueError("No real exterior photon-orbit branch for these parameters.")
    rph = (B + np.sqrt(rad)) / 4.0
    return rph, rp, rm


def critical_impact_parameter(a: np.ndarray | float, M: float = 1.0, Q: float = 0.8):
    """b_c from Eq. (E9)."""
    rph, rp, rm = photon_orbit(a, M, Q)
    fph = lapse_f(rph, a, rp, rm)
    Rph = areal_R(rph, a, rm)
    return Rph / np.sqrt(fph)


def hawking_temperature(a: np.ndarray | float, M: float = 1.0, Q: float = 0.8):
    """T_H from Eq. (E11)."""
    a = np.asarray(a, dtype=float)
    rp, rm = radial_parameters(a, M, Q)
    return (1.0 / (4.0 * PI * rp)) * (1.0 - rm / rp) ** ((1.0 - a * a) / (1.0 + a * a))


def entropy_bh(a: np.ndarray | float, M: float = 1.0, Q: float = 0.8):
    """S_BH from Eq. (E11)."""
    a = np.asarray(a, dtype=float)
    rp, rm = radial_parameters(a, M, Q)
    return PI * rp * rp * (1.0 - rm / rp) ** (2.0 * a * a / (1.0 + a * a))
