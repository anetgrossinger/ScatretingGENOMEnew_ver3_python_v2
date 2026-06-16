import numpy as np
from .SphericalBesselJ import SphericalBesselJ
from .SphericalHankelH1 import SphericalHankelH1
from .DSphericalBesselJ import DSphericalBesselJ
from .DSphericalHankelH import DSphericalHankelH

def sphrdispTE(sphr, xnl=None):
    """TE dispersion relation. Returns (detm, hrat)."""
    if xnl is None:
        xnl = sphr.a * sphr.k * np.sqrt(sphr.epi)
    l = sphr.orders
    kperp = sphr.a * sphr.k * np.sqrt(sphr.ep)
    jrat = DSphericalBesselJ(l, xnl) * xnl / SphericalBesselJ(l, xnl)
    hrat = DSphericalHankelH(l, kperp) / SphericalHankelH1(l, kperp) * kperp
    detm = jrat - hrat
    return detm, hrat
