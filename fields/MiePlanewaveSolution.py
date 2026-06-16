"""Mie-theory plane-wave scattering data generation.

This is an idiomatic NumPy replacement for the broken SMOP translation of
fields/MiePlanewaveSolution.m.  It computes the Mie plane-wave field on the
same cubic grid layout used by savePlaneWaveData.py and writes MAT files through
saveFieldData.py when saveMode includes bit 2.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.special import lpmv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.loadSphr import loadSphr
from justSphereCode.SphericalBesselJ import SphericalBesselJ
from justSphereCode.SphericalHankelH1 import SphericalHankelH1
from justSphereCode.DSphericalBesselJ import DSphericalBesselJ
from justSphereCode.DSphericalHankelH import DSphericalHankelH
from .saveFieldData import saveFieldData


def _cart2sph(x, y, z):
    hxy = np.hypot(x, y)
    r = np.hypot(hxy, z)
    az = np.arctan2(y, x)
    el = np.arctan2(z, hxy)
    return az, el, r


def _my_sph2cart(r_field, th_field, phi_field, th, phi):
    s1 = np.sin(th); c1 = np.cos(th)
    s2 = np.sin(phi); c2 = np.cos(phi)
    x = s1*c2*r_field + c1*c2*th_field - s2*phi_field
    y = s1*s2*r_field + c1*s2*th_field + c2*phi_field
    z = c1*r_field - s1*th_field
    return x, y, z


def _legendre_plm(l, m, x):
    if abs(m) > l:
        return np.zeros_like(x, dtype=complex)
    return lpmv(m, l, x)


def _cot(x):
    with np.errstate(divide="ignore", invalid="ignore"):
        return 1 / np.tan(x)


def _safe_div(num, den):
    with np.errstate(divide="ignore", invalid="ignore"):
        return num / den


def _rho(r, sphr, epi, ext):
    return sphr.k * np.sqrt(epi) * r * (~ext) + sphr.k * np.sqrt(sphr.ep) * r * ext


def _mo_field(r, th, phi, sphr, l, m, epi):
    ext = r >= sphr.a
    rho = _rho(r, sphr, epi, ext)
    p = _legendre_plm(l, m, np.cos(th))
    p_next = _legendre_plm(l, m + 1, np.cos(th))
    angular_th = _safe_div(m * np.cos(m * phi) * p, np.sin(th))
    angular_phi = -np.sin(m * phi) * (m * _cot(th) * p + p_next)
    z_j = SphericalBesselJ(l, rho)
    z_h = SphericalHankelH1(l, rho)
    zero = np.zeros_like(r, dtype=complex)
    return (zero,
            angular_th * z_j,
            angular_phi * z_j,
            zero.copy(),
            ext * angular_th * z_h,
            ext * angular_phi * z_h)


def _ne_field(r, th, phi, sphr, l, m, epi):
    ext = r >= sphr.a
    rho = _rho(r, sphr, epi, ext)
    p = _legendre_plm(l, m, np.cos(th))
    p_next = _legendre_plm(l, m + 1, np.cos(th))
    angular_r = l * (l + 1) * np.cos(m * phi) * p
    angular_phi = _safe_div(-m * np.sin(m * phi) * p, np.sin(th))
    angular_th = np.cos(m * phi) * (m * _cot(th) * p + p_next)

    z_j = SphericalBesselJ(l, rho)
    dz_j = DSphericalBesselJ(l, rho)
    z_h = SphericalHankelH1(l, rho)
    dz_h = DSphericalHankelH(l, rho)
    radial_j = _safe_div(z_j, rho)
    radial_h = _safe_div(z_h, rho)
    tang_j = radial_j + dz_j
    tang_h = radial_h + dz_h
    return (angular_r * radial_j,
            angular_th * tang_j,
            angular_phi * tang_j,
            ext * angular_r * radial_h,
            ext * angular_th * tang_h,
            ext * angular_phi * tang_h)


def _coeff_at(coeff, l):
    arr = np.asarray(coeff, dtype=complex)
    return arr.reshape(-1)[int(l) - 1]


def _add_ei(l, acc_r, acc_th, acc_phi, coeff1, coeff2, mr, mth, mphi, nr, nth, nphi):
    c1 = _coeff_at(coeff1, l)
    c2 = _coeff_at(coeff2, l)
    factor = (1j ** l) * (2.0 * l + 1.0) / (l * (l + 1.0))
    acc_r = acc_r + factor * (c1 * mr - 1j * c2 * nr)
    acc_th = acc_th + factor * (c1 * mth - 1j * c2 * nth)
    acc_phi = acc_phi + factor * (c1 * mphi - 1j * c2 * nphi)
    return acc_r, acc_th, acc_phi


def MiePlanewaveSolution(maxN, accN, maxL, accL, a, k, bg_Nindx, sphr_Nindx,
                         len_, range_, saveMode=2, jones=None, dD=None,
                         serialNum=1, noAdditions=False):
    """Compute/save Mie plane-wave electric field for one or more L cutoffs.

    accL may be a scalar or sequence.  Each requested cutoff is saved with
    serialNum, serialNum+1, ... when MAT output is enabled.
    """
    maxN = int(maxN); maxL = int(maxL); len_ = int(len_)
    accL_values = np.asarray(accL, dtype=int).reshape(-1)
    if accL_values.size == 0:
        accL_values = np.array([int(accL)], dtype=int)
    range_ = np.asarray(range_, dtype=float).ravel()
    if range_.size == 1:
        range_ = np.array([-float(range_[0]), float(range_[0])], dtype=float)

    sphr = loadSphr(maxL, maxN, a, k, sphr_Nindx, bg_Nindx, len_, 'MIEPW')
    x = np.linspace(range_[0], range_[1], sphr.len)
    X, Y, Z = np.meshgrid(x, x, x, indexing='xy')
    phi, elev, r = _cart2sph(X, Y, Z)
    th = np.pi/2 - elev
    ext = r > sphr.a

    EiR = np.zeros_like(r, dtype=complex)
    EiTh = np.zeros_like(r, dtype=complex)
    EiPhi = np.zeros_like(r, dtype=complex)
    ELR = np.zeros_like(r, dtype=complex)
    ELTh = np.zeros_like(r, dtype=complex)
    ELPhi = np.zeros_like(r, dtype=complex)
    ESR = np.zeros_like(r, dtype=complex)
    ESTh = np.zeros_like(r, dtype=complex)
    ESPhi = np.zeros_like(r, dtype=complex)

    a_coeff = sphr.AmE
    b_coeff = sphr.BmE
    c_coeff = sphr.AmH
    d_coeff = sphr.BmH
    ones = np.ones(maxL, dtype=complex)
    out_index = int(serialNum)
    next_save = 0
    last_cart = None

    for l in range(1, int(np.max(accL_values)) + 1):
        m = 1
        MrJ, MthJ, MphiJ, MrH, MthH, MphiH = _mo_field(r, th, phi, sphr, l, m, sphr.epi)
        NrJ, NthJ, NphiJ, NrH, NthH, NphiH = _ne_field(r, th, phi, sphr, l, m, sphr.epi)
        MrJi, MthJi, MphiJi, _, _, _ = _mo_field(r, th, phi, sphr, l, m, sphr.ep)
        NrJi, NthJi, NphiJi, _, _, _ = _ne_field(r, th, phi, sphr, l, m, sphr.ep)

        if not noAdditions:
            EiR, EiTh, EiPhi = _add_ei(l, EiR, EiTh, EiPhi, ones, ones,
                                       MrJi, MthJi, MphiJi, NrJi, NthJi, NphiJi)
        ELR, ELTh, ELPhi = _add_ei(l, ELR, ELTh, ELPhi, c_coeff, d_coeff,
                                   MrJ * (~ext), MthJ * (~ext), MphiJ * (~ext),
                                   NrJ * (~ext), NthJ * (~ext), NphiJ * (~ext))
        ESR, ESTh, ESPhi = _add_ei(l, ESR, ESTh, ESPhi, -b_coeff, -a_coeff,
                                   MrH, MthH, MphiH, NrH, NthH, NphiH)

        if next_save < accL_values.size and l == accL_values[next_save]:
            Ex, Ey, Ez = _my_sph2cart(EiR * ext + ESR * ext + ELR * (~ext),
                                      EiTh * ext + ESTh * ext + ELTh * (~ext),
                                      EiPhi * ext + ESPhi * ext + ELPhi * (~ext),
                                      th, phi)
            last_cart = (Ex, Ey, Ez)
            if int(saveMode) & 2:
                saveFieldData(sphr, Ex, Ey, Ez, 'MIEPW', maxN, l, range_, 0,
                              np.array([0, 0, 1], dtype=complex),
                              np.array([0, 0, 0], dtype=complex), out_index)
                print(f"MiePlanewaveSolution saved MIEPW serial {out_index} at L={l}")
                out_index += 1
            next_save += 1

    return last_cart if last_cart is not None else (EiR, EiTh, EiPhi)


if __name__ == '__main__':
    pass
