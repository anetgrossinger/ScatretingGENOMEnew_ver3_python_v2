import numpy as np
from scipy.special import hankel1

def SphericalHankelH1(nu, z):
    """Spherical Hankel function of the first kind h^(1)_nu(z)."""
    z = np.asarray(z, dtype=complex)
    return np.sqrt(np.pi / (2.0 * z)) * hankel1(nu + 0.5, z)
