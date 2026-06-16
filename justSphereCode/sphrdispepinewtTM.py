import numpy as np
from .SphericalBesselJ import SphericalBesselJ
from .SphericalHankelH1 import SphericalHankelH1
from .DSphericalHankelH import DSphericalHankelH

def sphrdispepinewtTM(xnl, sphr):
    """
    Ratio f(xnl)/f'(xnl) for TM dispersion (Newton step).
    Used by APM and Newton's method for root finding.
    """
    l = sphr.orders
    kperp = sphr.a * sphr.k * np.sqrt(sphr.ep)
    bessj  = SphericalBesselJ(l,     xnl)
    bessjp = SphericalBesselJ(l + 1, xnl)
    constpart = (kperp * DSphericalHankelH(l, kperp) / SphericalHankelH1(l, kperp) + 1.0) / kperp**2
    num = xnl * bessj * (-(1 + l - constpart * xnl**2) * bessj + xnl * bessjp)
    den = (2 + 2*l + xnl**2) * bessj**2 - (2*l + 3) * xnl * bessj * bessjp + xnl**2 * bessjp**2
    with np.errstate(divide='ignore', invalid='ignore'):
        return num / den
