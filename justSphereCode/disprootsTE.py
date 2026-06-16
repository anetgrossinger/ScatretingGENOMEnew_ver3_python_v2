"""
TE dispersion root finder (disprootsepi2 in original MATLAB).
Finds nroots eigenvalues Xnl for the TE polarisation.
"""
import numpy as np
from .besselzero import besselzero
from .apm import apm
from .newton import newton
from .sphrdispepinewtTE import sphrdispepinewtTE


def _contours(epis):
    """Build integration contour centres and radii around Bessel zeros."""
    abs_epis = np.abs(epis)
    dz   = np.diff(np.concatenate([[0], abs_epis, [abs_epis[-1]]]))
    temp = dz[:-1] + dz[1:]
    cen  = np.concatenate([[0], epis[:-1]]) + temp / 2
    rad  = temp / 2 * 3 / 4
    return cen, rad


def _search(sphr, epis, known_roots, cen, rad):
    """APM search in one contour, followed by Newton refinement."""
    crstol = 1e-5
    trustr = 10.0

    incs  = np.abs(cen - epis) < rad
    sings = epis[incs]
    incp  = np.abs(cen - known_roots) < rad if len(known_roots) else np.array([], dtype=bool)
    proots = known_roots[incp] if len(known_roots) else np.array([], dtype=complex)

    raw = apm(sphrdispepinewtTE, cen, rad, 1, 0, sings, proots, crstol, sphr)
    raw = np.sort_complex(raw)

    refined = []
    for r0 in raw:
        root, _ = newton(sphrdispepinewtTE, r0, trustr, sphr)
        if root != 0 and np.isfinite(root):
            refined.append(root)
    return np.array(refined, dtype=complex)


def disprootsTE(sphr, nroots):
    """
    Find nroots TE eigenvalues (Xnl) for the sphere described by sphr.

    Parameters
    ----------
    sphr   : SphereGeometry instance (sphr.orders must be set to angular order l)
    nroots : number of radial roots to find

    Returns
    -------
    roots : 1-D numpy array of length nroots
    """
    nroots  = int(nroots)
    ncntrs  = nroots + 1
    jzero   = besselzero(sphr.orders + 0.5, max(4, ncntrs + 1))
    epis    = jzero.copy()
    cen, rad = _contours(epis)

    droots = []
    for k in range(min(ncntrs, len(cen))):
        known = np.array(droots, dtype=complex)
        found = _search(sphr, epis, known, cen[k], rad[k])
        for r in found:
            if len(droots) == 0 or np.all(np.abs(r - np.array(droots)) > 1e-6):
                droots.append(r)
        if len(droots) >= nroots:
            break

    roots = np.array(droots, dtype=complex)

    # Purge zeros and near-duplicates
    roots = roots[np.abs(roots) > 1e-10]
    if len(roots) > 1:
        order = np.argsort(np.real(roots))
        roots = roots[order]
        keep  = np.concatenate([[True], np.abs(np.diff(roots)) > 1e-6])
        roots = roots[keep]

    # Snap to real axis if imaginary parts are negligible
    if len(roots) and np.all(np.abs(np.imag(roots)) / (np.abs(np.real(roots)) + 1e-300) < 1e-10):
        roots = np.real(roots).astype(complex)

    # Pad or trim to exactly nroots
    if len(roots) >= nroots:
        return roots[:nroots]
    return np.pad(roots, (0, nroots - len(roots)), constant_values=0.0)
