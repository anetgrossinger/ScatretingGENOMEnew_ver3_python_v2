import numpy as np
from scipy.special import jv

def SphericalBesselJ(nu, z):
    """Spherical Bessel function of the first kind j_nu(z)."""
    z = np.asarray(z, dtype=complex)
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.sqrt(np.pi / (2.0 * z)) * jv(nu + 0.5, z)
