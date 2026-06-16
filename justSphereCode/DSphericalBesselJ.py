from .SphericalBesselJ import SphericalBesselJ

def DSphericalBesselJ(l, r):
    """Derivative of the spherical Bessel function of the first kind."""
    return SphericalBesselJ(l - 1, r) - (l + 1) / r * SphericalBesselJ(l, r)
