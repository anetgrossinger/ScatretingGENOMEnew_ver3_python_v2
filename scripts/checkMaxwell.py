#!/usr/bin/env python3
"""Check Maxwell interface conditions for the GENOME PW sphere example.

This script intentionally uses the same explicit sphere parameters as
example_PW.py instead of the old Palik_Au interpolation path.  The old way of
getting the sphere data is kept below as comments for reference.

What is checked here
--------------------
The original checkMaxwell.m tried to use a Cartesian finite-difference
Helmholtz check.  That is not the right check exactly on the sphere surface,
because epsilon is discontinuous at r=a and finite differences across the
interface mix inside/outside media.

For the sphere surface, Maxwell's source-free boundary conditions are the right
surface check:

    E_theta(out) - E_theta(in) = 0
    E_phi(out)   - E_phi(in)   = 0
    eps_bg * E_r(out) - eps_sphere * E_r(in) = 0

The sphere is non-magnetic here (mu=mui=1), so these are the electric-field
interface conditions on the surface.  The check evaluates the GENOME plane-wave
expansion directly at r=a from the inside and from the outside; it does not rely
on nearest Cartesian grid points.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.loadSphr import loadSphr
from justSphereCode.saveSphr import saveSphr
from fields.savePlaneWaveData import (
    _integrate_j2,
    _integrate_j2_r2,
    _te_field,
    _tm_field,
)


# -----------------------------------------------------------------------------
# Current explicit sphere configuration: mirrors example_PW.py
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class MaxwellCheckConfig:
    len_: int = 50
    accL: int = 12
    accN: int = 20
    maxL: int = 25
    maxN: int = 20
    lambda_: float = 633e-9
    permittivity: complex = 2.25 + 0.0j
    radius: float = 2e-6
    bg_Nindx: complex = 1.0 + 0.0j
    toCreateSphr: bool = False

    # Surface sampling.  The poles are avoided because spherical components have
    # coordinate singularities there even when the Cartesian field is regular.
    n_theta: int = 49
    n_phi: int = 96

    # Boundary-condition tolerance after normalizing by a global field scale.
    tolerance: float = 1e-6


# -----------------------------------------------------------------------------
# Old way of obtaining the sphere data, preserved/commented for reference.
# -----------------------------------------------------------------------------
# MATLAB original:
#
# data = load('Palik_Au.txt');
# data = epsiInterpulation(data(1:30,1:3),90);
# lambda = data(:,1);
# permittivity = data(:,2) + data(:,3)*1i;
# a = 2*10^-8;
# j = 40;
# k = 2*pi/lambda(j);
# Nindx = sqrt(permittivity(j));
# BG_Nindx = 1;
# range = [0,40*10^-9];
# len = 121;
# serialNum = 45;
# accL = 14;
# accN = 14;
# maxL = 15;
# maxN = 40;
# sphrG = saveSphr(maxL, maxN, a, k, Nindx(1), BG_Nindx, len, 'GEN');
# [ExGEN,EyGEN,EzGEN] = displayFieldData(..., 'Re');
# [ExGENim,EyGENim,EzGENim] = displayFieldData(..., 'Im');
# Ex = ExGEN + 1i*ExGENim; etc.
#
# Python equivalent if you need to revive that path later:
#   data = np.loadtxt(PROJECT_ROOT / 'scripts' / 'Palik_Au.txt')
#   data = epsiInterpulation(data[:30, :3], 90)  # if/when ported
#   lambda_ = data[j, 0]
#   permittivity = data[j, 1] + 1j * data[j, 2]
#   radius = 2e-8
#   k = 2*np.pi/lambda_
#   sphr = saveSphr(maxL, maxN, radius, k, np.sqrt(permittivity), 1.0, len_, 'GEN')


def complex_scalar(value):
    arr = np.asarray(value)
    if arr.shape == ():
        return arr.item()
    if arr.size == 1:
        return arr.reshape(()).item()
    raise ValueError(f"Expected scalar value, got shape {arr.shape}")


def surface_angles(n_theta: int, n_phi: int):
    """Return theta/phi mesh on the sphere, avoiding coordinate singular poles."""
    theta = np.linspace(1e-6, np.pi - 1e-6, int(n_theta))
    phi = np.linspace(0.0, 2*np.pi, int(n_phi), endpoint=False)
    return np.meshgrid(theta, phi, indexing="ij")


def load_or_create_sphere(cfg: MaxwellCheckConfig):
    k = 2*np.pi / complex_scalar(cfg.lambda_)
    Nindx = np.sqrt(complex_scalar(cfg.permittivity))
    bg = complex_scalar(cfg.bg_Nindx)

    if cfg.toCreateSphr:
        sphr = saveSphr(cfg.maxL, cfg.maxN, cfg.radius, k, Nindx, bg, cfg.len_, "GEN")
    else:
        try:
            sphr = loadSphr(cfg.maxL, cfg.maxN, cfg.radius, k, Nindx, bg, cfg.len_, "GEN")
        except FileNotFoundError:
            print("Sphere file was not found; creating it once with saveSphr(..., 'GEN').")
            sphr = saveSphr(cfg.maxL, cfg.maxN, cfg.radius, k, Nindx, bg, cfg.len_, "GEN")

    sphr.epi = complex_scalar(Nindx) ** 2
    if not sphere_roots_are_usable(sphr):
        print("Loaded sphere roots are unusable; regenerating with saveSphr(..., 'GEN').")
        sphr = saveSphr(cfg.maxL, cfg.maxN, cfg.radius, k, Nindx, bg, cfg.len_, "GEN")
        sphr.epi = complex_scalar(Nindx) ** 2
    return sphr


def sphere_roots_are_usable(sphr) -> bool:
    """The surface check needs finite, nonzero TE/TM roots."""
    te = np.asarray(sphr.Xnl_TE)
    tm = np.asarray(sphr.Xnl_TM)
    return bool(
        np.isfinite(te).all()
        and np.isfinite(tm).all()
        and not np.any(te == 0)
        and not np.any(tm == 0)
    )


def genome_pw_spherical_field_on_surface(sphr, cfg: MaxwellCheckConfig, outside: bool):
    """Evaluate the GENOME PW expansion at r=a from one side of the surface.

    Returns E_r, E_theta, E_phi arrays on the theta/phi surface mesh.
    The summation follows fields/savePlaneWaveData.py for the PW path, but uses
    a pure-surface mask: ext=False for the inside limit, ext=True for the outside
    limit.  That is what makes this a true boundary-condition check instead of a
    nearest-grid finite-difference check.
    """
    theta, phi = surface_angles(cfg.n_theta, cfg.n_phi)
    r = np.full_like(theta, float(sphr.a), dtype=float)
    ext = np.full(theta.shape, bool(outside), dtype=bool)

    coeffTE = (sphr.epi - sphr.ep) / ((sphr.Xnl_TE/sphr.a/sphr.k)**2 - sphr.epi)
    coeffTM = (sphr.epi - sphr.ep) / ((sphr.Xnl_TM/sphr.a/sphr.k)**2 - sphr.epi)

    l_vec = np.arange(1, cfg.accL + 1)
    coeff_angular = np.sqrt((2.0*l_vec + 1)*np.pi) * (1j ** l_vec)

    resR = np.zeros_like(theta, dtype=complex)
    resTh = np.zeros_like(theta, dtype=complex)
    resPhi = np.zeros_like(theta, dtype=complex)

    background_radial_k = sphr.k * np.sqrt(sphr.ep) * np.ones(cfg.maxL)
    l_orders = np.arange(1, cfg.maxL + 1)

    for n in range(1, cfg.accN + 1):
        intTETE = (
            _integrate_j2_r2(cfg.maxL, sphr.a, background_radial_k, sphr.Xnl_TE[:, n-1]/sphr.a)
            * sphr.AmE[:, n-1]
        )
        intTMTM = (
            _integrate_j2(l_orders, sphr.a, background_radial_k, sphr.Xnl_TM[:, n-1]/sphr.a)
            * sphr.AmH[:, n-1]
            * (sphr.Xnl_TM[:, n-1]/sphr.k/sphr.a)
        )

        for l in range(1, cfg.accL + 1):
            ca = coeff_angular[l-1]
            for m in (-1, 1):
                TEr, TEth, TEphi = _te_field(r, theta, phi, sphr, n, l, m, ext)
                TMr, TMth, TMphi = _tm_field(r, theta, phi, sphr, n, l, m, ext)

                common_te = intTETE[l-1] * coeffTE[l-1, n-1]
                common_tm = m * intTMTM[l-1] * coeffTM[l-1, n-1]

                resR += ca * (TEr*common_te - 1j*TMr*common_tm)
                resTh += ca * (TEth*common_te - 1j*TMth*common_tm)
                resPhi += ca * (TEphi*common_te - 1j*TMphi*common_tm)

    return resR, resTh, resPhi


def summarize_jump(name: str, jump: np.ndarray, reference_scale: float):
    abs_jump = np.abs(jump)
    normalized = abs_jump / max(reference_scale, np.finfo(float).eps)
    return {
        "name": name,
        "max_abs": float(np.nanmax(abs_jump)),
        "rms_abs": float(np.sqrt(np.nanmean(abs_jump**2))),
        "mean_abs": float(np.nanmean(abs_jump)),
        "max_norm": float(np.nanmax(normalized)),
        "rms_norm": float(np.sqrt(np.nanmean(normalized**2))),
    }


def print_summary(cfg: MaxwellCheckConfig, sphr, summaries):
    print("Maxwell surface check for GENOME PW sphere")
    print("------------------------------------------")
    print(f"radius a         : {sphr.a:g}")
    print(f"k                : {sphr.k:g}")
    print(f"eps sphere       : {sphr.epi:g}")
    print(f"eps background   : {sphr.ep:g}")
    print(f"maxL/maxN        : {cfg.maxL}/{cfg.maxN}")
    print(f"accL/accN        : {cfg.accL}/{cfg.accN}")
    print(f"surface samples  : {cfg.n_theta} x {cfg.n_phi}")
    print(f"tolerance        : {cfg.tolerance:g} normalized by global field scale")
    if hasattr(sphr, "referenceFile"):
        print(f"reference roots  : {sphr.referenceFile}")
    print()
    print("Boundary-condition residuals on r=a:")
    for item in summaries:
        status = "PASS" if item["max_norm"] <= cfg.tolerance else "FAIL"
        print(
            f"  {item['name']:<28} {status}  "
            f"max_abs={item['max_abs']:.6e}  "
            f"rms_abs={item['rms_abs']:.6e}  "
            f"max_norm={item['max_norm']:.6e}  "
            f"rms_norm={item['rms_norm']:.6e}"
        )


def main():
    cfg = MaxwellCheckConfig()
    sphr = load_or_create_sphere(cfg)

    if not sphere_roots_are_usable(sphr):
        raise RuntimeError("Sphere roots are still invalid after load/create; cannot run surface check.")

    Ein_r, Ein_th, Ein_phi = genome_pw_spherical_field_on_surface(sphr, cfg, outside=False)
    Eout_r, Eout_th, Eout_phi = genome_pw_spherical_field_on_surface(sphr, cfg, outside=True)

    # Use one global scale for pass/fail.  Pointwise relative errors are
    # misleading on nodal lines where the correct field component is near zero.
    global_field_scale = float(np.nanmax([
        np.nanmax(np.abs(Ein_r)), np.nanmax(np.abs(Ein_th)), np.nanmax(np.abs(Ein_phi)),
        np.nanmax(np.abs(Eout_r)), np.nanmax(np.abs(Eout_th)), np.nanmax(np.abs(Eout_phi)),
        1.0,
    ]))
    global_d_scale = float(np.nanmax([
        np.nanmax(np.abs(sphr.epi * Ein_r)),
        np.nanmax(np.abs(sphr.ep * Eout_r)),
        global_field_scale,
    ]))

    summaries = [
        summarize_jump("E_theta outside-inside", Eout_th - Ein_th, global_field_scale),
        summarize_jump("E_phi outside-inside", Eout_phi - Ein_phi, global_field_scale),
        summarize_jump("D_r outside-inside", sphr.ep * Eout_r - sphr.epi * Ein_r, global_d_scale),
    ]
    print_summary(cfg, sphr, summaries)

    if any(item["max_norm"] > cfg.tolerance for item in summaries):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
