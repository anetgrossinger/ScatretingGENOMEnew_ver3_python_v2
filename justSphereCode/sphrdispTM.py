import numpy as np
from .SphericalBesselJ import SphericalBesselJ
from .SphericalHankelH1 import SphericalHankelH1
from .DSphericalBesselJ import DSphericalBesselJ
from .DSphericalHankelH import DSphericalHankelH

def sphrdispTM(sphr, xnl=None):
    """TM dispersion relation. Returns (detm, hrat)."""
    if xnl is None:
        xnl = sphr.a * sphr.k * np.sqrt(sphr.epi)
    l = sphr.orders
    kperp = sphr.a * sphr.k * np.sqrt(sphr.ep)
    with np.errstate(divide='ignore', invalid='ignore'):
        jrat = (1.0 + DSphericalBesselJ(l, xnl) * xnl / SphericalBesselJ(l, xnl)) / xnl ** 2
    hrat = (kperp * DSphericalHankelH(l, kperp) / SphericalHankelH1(l, kperp) + 1.0) / kperp ** 2
    detm = jrat - hrat
    return detm, hrat
