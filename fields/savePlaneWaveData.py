"""GENOME plane-wave scattering data generation, matching fields/savePlaneWaveData.m."""
import numpy as np
from scipy.special import jv, lpmv, factorial

from justSphereCode.loadSphr import loadSphr
from justSphereCode.SphericalBesselJ import SphericalBesselJ
from justSphereCode.SphericalHankelH1 import SphericalHankelH1
from justSphereCode.DSphericalBesselJ import DSphericalBesselJ
from justSphereCode.DSphericalHankelH import DSphericalHankelH
from .saveFieldData import saveFieldData


def _as_1d(x, dtype=complex):
    arr = np.asarray(x, dtype=dtype)
    if arr.shape == ():
        arr = arr.reshape(1)
    return arr.ravel()


def _cart2sph(x, y, z):
    hxy = np.hypot(x, y)
    r = np.hypot(hxy, z)
    az = np.arctan2(y, x)
    el = np.arctan2(z, hxy)
    return az, el, r


def _legendre_plm(l, m, x):
    x = np.asarray(x)
    if abs(m) > abs(l):
        return np.zeros_like(x, dtype=complex)
    if m >= 0:
        return lpmv(m, l, x)
    mp = -m
    return ((-1) ** mp) * factorial(l - mp, exact=False) / factorial(l + mp, exact=False) * lpmv(mp, l, x)


def _ylm(l, m, th, phi):
    if l < abs(m):
        return np.zeros_like(th, dtype=complex)
    norm = np.sqrt((2*l + 1) / (4*np.pi) / factorial(l + m, exact=False) * factorial(l - m, exact=False))
    return norm * _legendre_plm(l, m, np.cos(th)) * np.exp(1j * m * phi)


def _dylm(l, m, th, phi):
    ylm = _ylm(l, m, th, phi)
    ylm_p = _ylm(l, m + 1, th, phi)
    coeff = np.sqrt((l - m) * (l + m + 1))
    return m / np.tan(th) * ylm + coeff * np.exp(-1j * phi) * ylm_p


def _xlm(th, phi, l, m):
    denom = np.sqrt(l * (l + 1))
    with np.errstate(divide='ignore', invalid='ignore'):
        xlm_th = -m * _ylm(l, m, th, phi) / np.sin(th) / denom
    xlm_phi = -1j * _dylm(l, m, th, phi) / denom
    return xlm_th, xlm_phi


def _integrate_j2(l, a, coeff1, coeff2):
    l = np.asarray(l, dtype=float)
    coeff1 = np.asarray(coeff1, dtype=complex)
    coeff2 = np.asarray(coeff2, dtype=complex)
    def psi(n, p):
        return p * SphericalBesselJ(n, p)
    def psitag(n, p):
        return SphericalBesselJ(n, p) + 0.5*p*(-SphericalBesselJ(n, p)/p + SphericalBesselJ(n-1, p) - SphericalBesselJ(n+1, p))
    return (coeff1*psi(l, coeff1*a)*psitag(l, coeff2*a) - coeff2*psi(l, coeff2*a)*psitag(l, coeff1*a)) / coeff1 / coeff2 / (coeff1**2 - coeff2**2)


def _integrate_j2_r2(maxL, a, coeff1, coeff2):
    l = np.arange(1, int(maxL) + 1, dtype=float)
    coeff1 = np.asarray(coeff1, dtype=complex)
    coeff2 = np.asarray(coeff2, dtype=complex)
    fac = a*np.pi/4/np.sqrt(coeff1*coeff2)/(coeff1**2 - coeff2**2)
    return fac * (coeff2*jv(0.5 + l, a*coeff1)*(jv(-0.5 + l, a*coeff2) - jv(1.5 + l, a*coeff2))
                  + coeff1*jv(0.5 + l, a*coeff2)*(jv(1.5 + l, a*coeff1) - jv(-0.5 + l, a*coeff1)))


def _fnl(r, sphr, n, l, mode, ext):
    if mode == 'E':
        normce = sphr.AmE[l-1, n-1]
        xnl = sphr.Xnl_TE[l-1, n-1]
    else:
        normce = sphr.AmH[l-1, n-1]
        xnl = sphr.Xnl_TM[l-1, n-1]
    coeff_jh = (SphericalBesselJ(l, xnl)
                / SphericalHankelH1(l, sphr.k*sphr.a*np.sqrt(sphr.ep))
                * SphericalHankelH1(l, sphr.k*r*np.sqrt(sphr.ep)))
    spbj = SphericalBesselJ(l, xnl*r/sphr.a)
    return (np.where(ext, coeff_jh, spbj)) * normce


def _dfnl(r, sphr, n, l, mode, ext):
    if mode == 'E':
        normce = sphr.AmE[l-1, n-1]
        xnl = sphr.Xnl_TE[l-1, n-1]
    else:
        normce = sphr.AmH[l-1, n-1]
        xnl = sphr.Xnl_TM[l-1, n-1]
    coeff_jh = (SphericalBesselJ(l, xnl)
                / SphericalHankelH1(l, sphr.k*sphr.a*np.sqrt(sphr.ep))
                * DSphericalHankelH(l, sphr.k*r*np.sqrt(sphr.ep)))
    spbj = DSphericalBesselJ(l, xnl*r/sphr.a)
    return (np.where(ext, coeff_jh, spbj)) * normce


def _te_field(r, th, phi, sphr, n, l, m, ext):
    R = np.zeros_like(r, dtype=complex)
    if l < m:
        return R, R.copy(), R.copy()
    xlm_th, xlm_phi = _xlm(th, phi, l, m)
    fnl = _fnl(r, sphr, n, l, 'E', ext)
    return R, xlm_th * fnl, xlm_phi * fnl


def _tm_field(r, th, phi, sphr, n, l, m, ext):
    if l < m:
        z = np.zeros_like(r, dtype=complex)
        return z, z.copy(), z.copy()
    xnl = sphr.Xnl_TM[l-1, n-1]
    rho = xnl/sphr.a*r*(~ext) + np.sqrt(sphr.ep)*r*sphr.k*ext
    xlm_th, xlm_phi = _xlm(th, phi, l, m)
    ylm = _ylm(l, m, th, phi)
    coeff = 1/(xnl/sphr.a/np.sqrt(sphr.ep))*(~ext) + 1/sphr.k*ext
    with np.errstate(divide='ignore', invalid='ignore'):
        fnl_div_r = _fnl(r, sphr, n, l, 'M', ext) / rho
    fnl_div_r = np.nan_to_num(fnl_div_r, nan=0.0, posinf=0.0, neginf=0.0)
    dfnl = _dfnl(r, sphr, n, l, 'M', ext)
    R = -coeff*np.sqrt(l*(l+1))*fnl_div_r*ylm
    Th = -coeff*1j*xlm_phi*(fnl_div_r + dfnl)
    Phi = coeff*1j*xlm_th*(fnl_div_r + dfnl)
    return R, Th, Phi


def _my_sph2cart(rField, thField, phiField, th, phi):
    s1 = np.sin(th); s2 = np.sin(phi); c1 = np.cos(th); c2 = np.cos(phi)
    X = s1*c2*rField + c1*c2*thField - s2*phiField
    Y = s1*s2*rField + c1*s2*thField + c2*phiField
    Z = c1*rField - s1*thField
    return X, Y, Z


def savePlaneWaveData(maxN, accN, maxL, accL, a, k, bg_Nindx, sphr_Nindx,
                      len_, range_, saveMode, rD, dD, firstIndx, noAdditions=False):
    # saveMode: 1 csv, 2 mat, 3 both.  The Python port supports MAT output.
    maxN = int(maxN); maxL = int(maxL); accL = int(accL); len_ = int(len_)
    accN_values = np.asarray(accN, dtype=int).ravel()
    if accN_values.size == 0:
        accN_values = np.array([int(accN)])
    a_values = _as_1d(a, complex)
    k_values = _as_1d(k, complex)
    bg_values = _as_1d(bg_Nindx, complex)
    sphr_values = _as_1d(sphr_Nindx, complex)
    range_ = np.asarray(range_, dtype=float).ravel()
    dD = np.asarray(dD, dtype=complex).ravel()
    if dD.size == 0:
        dD = np.array([1, 0, 0], dtype=complex)

    E0 = 1.0
    l_vec = np.arange(1, accL + 1)
    coeff_angular = np.sqrt((2.0*l_vec + 1)*np.pi) * (1j ** l_vec)

    x = np.linspace(range_[0], range_[1], len_)
    y = np.linspace(range_[0], range_[1], len_)
    z = np.linspace(range_[0], range_[1], len_)
    X, Y, Z = np.meshgrid(x, y, z, indexing='xy')
    phi, elev, r = _cart2sph(X, Y, Z)
    th = np.pi/2 - elev

    for a_val in a_values:
        for kindx, k_val in enumerate(k_values):
            for bg_val in bg_values:
                sphr_index = min(kindx, len(sphr_values)-1)
                sphr_n = sphr_values[sphr_index]
                sphr = loadSphr(maxL, maxN, a_val, k_val, sphr_n, bg_val, len_, 'GEN')
                ext = r >= sphr.a
                sphr.epi = sphr_n ** 2
                coeffTE = (sphr.epi - sphr.ep) / ((sphr.Xnl_TE/sphr.a/sphr.k)**2 - sphr.epi)
                coeffTM = (sphr.epi - sphr.ep) / ((sphr.Xnl_TM/sphr.a/sphr.k)**2 - sphr.epi)
                out_index = int(firstIndx)
                resR = np.zeros_like(r, dtype=complex)
                resTh = np.zeros_like(r, dtype=complex)
                resPhi = np.zeros_like(r, dtype=complex)
                for n in range(1, int(accN_values[-1]) + 1):
                    intTETE = _integrate_j2_r2(maxL, sphr.a,
                                               sphr.k*np.sqrt(sphr.ep)*np.ones(maxL),
                                               sphr.Xnl_TE[:, n-1]/sphr.a) * sphr.AmE[:, n-1]
                    intTMTM = (_integrate_j2(np.arange(1, maxL + 1), sphr.a,
                                             sphr.k*np.sqrt(sphr.ep)*np.ones(maxL),
                                             sphr.Xnl_TM[:, n-1]/sphr.a)
                                * sphr.AmH[:, n-1]
                                * (sphr.Xnl_TM[:, n-1]/sphr.k/sphr.a))
                    for l in range(1, accL + 1):
                        for m in (-1, 1):
                            TEr, TEth, TEphi = _te_field(r, th, phi, sphr, n, l, m, ext)
                            TMr, TMth, TMphi = _tm_field(r, th, phi, sphr, n, l, m, ext)
                            common_te = intTETE[l-1] * coeffTE[l-1, n-1]
                            common_tm = m * intTMTM[l-1] * coeffTM[l-1, n-1]
                            ca = coeff_angular[l-1]
                            resR += ca * (TEr*common_te - 1j*TMr*common_tm)
                            resTh += ca * (TEth*common_te - 1j*TMth*common_tm)
                            resPhi += ca * (TEphi*common_te - 1j*TMphi*common_tm)
                    Ex, Ey, Ez = _my_sph2cart(resR, resTh, resPhi, th, phi)
                    if n in accN_values and (int(saveMode) & 2):
                        saveFieldData(sphr, Ex, Ey, Ez, 'GENPW', n, accL, range_, 0,
                                      np.array([0, 0, 1], dtype=complex),
                                      np.array([0, 0, 0], dtype=complex), out_index)
                        out_index += 1
    return None
