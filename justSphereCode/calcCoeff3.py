import numpy as np

from .DSphericalBesselJ import DSphericalBesselJ
from .DSphericalHankelH import DSphericalHankelH
from .SphericalBesselJ import SphericalBesselJ
from .SphericalHankelH1 import SphericalHankelH1


def _orders_column(l):
    return np.arange(1, int(l) + 1, dtype=float).reshape(-1, 1)


def pJH(x, y, l):
    return SphericalBesselJ(l, y) * (SphericalHankelH1(l, x) + x * DSphericalHankelH(l, x))


def pHJ(x, y, l):
    return SphericalHankelH1(l, x) * (SphericalBesselJ(l, y) + y * DSphericalBesselJ(l, y))


def pJJ(x, y, l):
    return SphericalBesselJ(l, x) * (SphericalBesselJ(l, y) + y * DSphericalBesselJ(l, y))


def calcCoeff3(sphr):
    """Mie point-source inside coefficients preserving complex permittivities."""
    ep = np.asarray(sphr.ep, dtype=complex)
    epi = np.asarray(sphr.epi, dtype=complex)
    m = np.sqrt(epi / ep)
    l = _orders_column(sphr.orders)
    kR = np.full((int(sphr.orders), 1), sphr.k * sphr.a * np.sqrt(ep), dtype=complex)
    k1R = m * kR
    mu0 = 1.0
    mu1 = 1.0
    eps = mu0 * m**2

    a = mu0 / (mu1 * pHJ(kR, k1R, l) - mu0 * pJH(kR, k1R, l))
    b = ep * mu0 / (eps * pJH(kR, k1R, l) - mu1 * pHJ(kR, k1R, l))
    c = (1j / ep / mu0 * mu1 / sphr.k * epi / sphr.a) / (mu1 * pHJ(kR, k1R, l) - mu0 * pJH(kR, k1R, l))
    d = (1j * ep * mu0 / mu1 / sphr.k / epi / sphr.a / np.sqrt(ep)) / (eps * pJH(kR, k1R, l) - mu1 * pHJ(kR, k1R, l))
    return a, b, c, d
