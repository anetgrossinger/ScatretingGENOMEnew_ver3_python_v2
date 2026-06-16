from .SphericalHankelH1 import SphericalHankelH1

def DSphericalHankelH(l, r):
    """Derivative of the spherical Hankel function of the first kind."""
    return SphericalHankelH1(l - 1, r) - (l + 1) / r * SphericalHankelH1(l, r)
