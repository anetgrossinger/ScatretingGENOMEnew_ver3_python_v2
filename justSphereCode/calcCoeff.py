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


def calcCoeff(sphr):
    """Mie plane-wave coefficients preserving complex permittivities."""
    m = np.sqrt(np.asarray(sphr.epi, dtype=complex) / np.asarray(sphr.ep, dtype=complex))
    l = _orders_column(sphr.orders)
    x = np.full((int(sphr.orders), 1), sphr.k * sphr.a * np.sqrt(np.asarray(sphr.ep, dtype=complex)), dtype=complex)
    mu0 = sphr.mu
    mu1 = sphr.mui
    tmp1 = mu0 * m**2

    mx = m * x
    a = (tmp1 * pJJ(mx, x, l) - mu1 * pJJ(x, mx, l)) / (tmp1 * pJH(x, mx, l) - mu1 * pHJ(x, mx, l))
    b = (mu1 * pJJ(mx, x, l) - mu0 * pJJ(x, mx, l)) / (mu1 * pJH(x, mx, l) - mu0 * pHJ(x, mx, l))
    c = (mu1 * pJH(x, x, l) - mu1 * pHJ(x, x, l)) / (mu1 * pJH(x, mx, l) - mu0 * pHJ(x, mx, l))
    d = (mu1 * m * pJH(x, x, l) - mu1 * m * pHJ(x, x, l)) / (tmp1 * pJH(x, mx, l) - mu1 * pHJ(x, mx, l))
    return a, b, c, d
