import numpy as np
from .SphericalBesselJ import SphericalBesselJ
from .SphericalHankelH1 import SphericalHankelH1
from .DSphericalHankelH import DSphericalHankelH

def sphrdispepinewtTE(xnl, sphr):
    """
    Ratio f(xnl)/f'(xnl) for TE dispersion (Newton step).
    Used by APM and Newton's method for root finding.
    """
    l = sphr.orders
    kperp = sphr.a * sphr.k * np.sqrt(sphr.ep)
    bessj  = SphericalBesselJ(l,     xnl)
    bessjp = SphericalBesselJ(l + 1, xnl)
    constpart = DSphericalHankelH(l, kperp) / SphericalHankelH1(l, kperp) * kperp
    num = bessj * ((constpart - l) * bessj + xnl * bessjp)
    den = xnl * bessj**2 - (2*l + 1) * bessj * bessjp + xnl * bessjp**2
    return num / den
