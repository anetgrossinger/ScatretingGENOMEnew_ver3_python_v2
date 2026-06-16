import numpy as np
from .SphericalBesselJ import SphericalBesselJ


def _psi(n, p):
    return p * SphericalBesselJ(n, p)


def _psitag(n, p):
    return (SphericalBesselJ(n, p)
            + 0.5 * p * (-SphericalBesselJ(n, p) / p
                         + SphericalBesselJ(n - 1, p)
                         - SphericalBesselJ(n + 1, p)))


def normalizationCoeffCalc(sphr, mode):
    """
    Compute normalisation coefficients A_nl for TE ('E') or TM ('M') modes.

    Parameters
    ----------
    sphr : SphereGeometry with Xnl_TE and Xnl_TM already populated
    mode : 'E' for TE, 'M' for TM

    Returns
    -------
    norm : (orders, ordersN) array of normalisation coefficients
    """
    # l index array  shape (orders, 1)  so broadcasting works over n
    l = np.arange(1, sphr.orders + 1).reshape(-1, 1)

    if mode == 'M':
        X     = sphr.Xnl_TM
        normA = sphr.a**3.0 / X**2
        elA   = 0.5 * (_psitag(l, X)**2
                       + _psi(l, X)**2
                       - l*(l + 1) * SphericalBesselJ(l, X)**2
                       + _psitag(l, X) * SphericalBesselJ(l, X))
    elif mode == 'E':
        X     = sphr.Xnl_TE
        normA = sphr.a**3.0 / X**2
        elA   = 0.5 * (_psitag(l, X)**2
                       + _psi(l, X)**2
                       - l*(l + 1) * SphericalBesselJ(l, X)**2
                       - _psitag(l, X) * SphericalBesselJ(l, X))
    else:
        raise ValueError(f"mode must be 'E' or 'M', got {mode!r}")

    norm = np.sqrt(1.0 / (normA * elA))
    return norm
