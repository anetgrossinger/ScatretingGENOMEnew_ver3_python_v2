"""
TM dispersion root finder (disprootsepi3 in original MATLAB).
Finds nroots eigenvalues Xnl for the TM polarisation.
"""
import numpy as np
from .besselzero import besselzero
from .apm import apm
from .newton import newton
from .sphrdispepinewtTM import sphrdispepinewtTM
from .sphrdispTM import sphrdispTM


def _f0roots(x0, hfunc, N=6):
    """
    Newton-Raphson for  hfunc * x * sin(x) - cos(x) = 0.
    Gives initial guesses for TM roots on the complex plane.
    """
    x = np.asarray(x0, dtype=complex).ravel()
    for _ in range(N):
        fx  = hfunc * x * np.sin(x) - np.cos(x)
        dfx = hfunc * (np.sin(x) + x * np.cos(x)) + np.sin(x)
        x   = x - fx / dfx
    order = np.argsort(np.real(x))
    return x[order]


def _contours_new(sings):
    """Contours centred between consecutive singularity estimates."""
    dz  = np.diff(sings)
    cen = sings[1:] - dz / 2
    rad = np.abs(dz) * 1.05
    if len(rad):
        rad[0] *= 0.5
        cen[0] *= 1.5
    return cen, rad


def _search(sphr, epis, known_roots, cen, rad):
    """APM search in one contour for TM, followed by Newton refinement."""
    crstol = 1e-5
    trustr = 5.0

    incs   = np.abs(cen - epis) < rad
    sings  = epis[incs]
    incp   = np.abs(cen - known_roots) < rad if len(known_roots) else np.array([], dtype=bool)
    proots = known_roots[incp] if len(known_roots) else np.array([], dtype=complex)

    raw = apm(sphrdispepinewtTM, cen, rad, 1, 0, sings, proots, crstol, sphr)

    refined = []
    for r0 in raw:
        root, iters = newton(sphrdispepinewtTM, r0, trustr, sphr)
        if root != 0 and np.isfinite(root):
            refined.append(root)
    return np.array(refined, dtype=complex)


def _search_plasmonic(sphr, epis, known_roots, cen, rad):
    """Separate APM search specifically for the plasmonic (complex) root."""
    crstol = 1e-5
    trustr = 5.0

    incs   = np.abs(cen - epis) < rad
    sings  = epis[incs]
    incp   = np.abs(cen - known_roots) < rad if len(known_roots) else np.array([], dtype=bool)
    proots = known_roots[incp] if len(known_roots) else np.array([], dtype=complex)

    raw = apm(sphrdispepinewtTM, cen, rad, 1, 0, sings, proots, crstol, sphr)
    refined = []
    for r0 in raw:
        root, _ = newton(sphrdispepinewtTM, r0, trustr, sphr)
        if root != 0 and np.isfinite(root):
            refined.append(root)
    return np.array(refined, dtype=complex)


def disprootsTM(sphr, nroots):
    """
    Find nroots TM eigenvalues (Xnl) for the sphere described by sphr.

    Parameters
    ----------
    sphr   : SphereGeometry instance (sphr.orders must be set to angular order l)
    nroots : number of radial roots to find

    Returns
    -------
    roots : 1-D numpy array of length nroots
    """
    nroots = int(nroots)
    ncntrs = nroots + 5
    jzero  = besselzero(sphr.orders + 0.5, max(4, ncntrs + 1))
    epis   = jzero.copy()

    # Evaluate TM dispersion on a coarse grid to get hfunc (constant w.r.t. xnl)
    _, hfunc = sphrdispTM(sphr, epis[0])  # hrat is constant

    level0  = 1.6
    x0      = np.concatenate([[-1.6j * level0], jzero - 1j * level0])
    f0_epis = _f0roots(x0, hfunc, N=6)

    # Retry with lower level if roots have too-negative imaginary part
    for _ in range(4):
        too_low = np.imag(f0_epis) < -3
        too_low[0] = False
        if not np.any(too_low) or level0 <= 0:
            break
        level0 -= 0.4
        x0      = np.concatenate([[-1.6j * level0], jzero - 1j * level0])
        f0_epis = _f0roots(x0, hfunc, N=6)

    cen, rad = _contours_new(f0_epis)
    kperp    = sphr.a * sphr.k * np.sqrt(sphr.ep)
    ak       = kperp

    droots = np.zeros(ncntrs, dtype=complex)
    # Keep every contour root we actually refined.  The MATLAB droots-slot
    # bookkeeping can overwrite/skip the smaller member of a two-root contour
    # depending on exact APM contour grouping; retaining all unique refined roots
    # and applying MATLAB's final sort/trim order below reproduces the saved
    # MATLAB arrays for the complex-index example.
    found_roots = []
    lowest_zero_idx = 0
    prev_zero_idx   = 0

    def remember(values):
        for value in np.ravel(values):
            if value != 0 and np.isfinite(value):
                if all(abs(value - old) > 1e-6 for old in found_roots):
                    found_roots.append(value)

    for k in range(1, ncntrs):
        if k - 1 >= len(cen):
            break
        known = droots[1:k]
        res   = _search(sphr, epis, known, cen[k - 1], rad[k - 1])
        if len(res) == 0:
            continue
        remember(res)
        if np.all(droots == 0) and len(res) > 2:
            droots[:len(res)] = res
        else:
            mx = np.max(res)
            if np.all(np.abs(mx - droots[:k]) > 1e-6):
                droots[k] = mx
            mn = np.min(res)
            if droots[lowest_zero_idx] == 0 and len(res) > 1:
                if (abs(droots[prev_zero_idx] - mn) > 1e-6 and
                        np.all(np.abs(mn - droots[:k]) > 1e-6)):
                    droots[lowest_zero_idx] = mn
                    prev_zero_idx = lowest_zero_idx
                    lowest_zero_idx = k + 1

    # Match the MATLAB TM ordering exactly: perform the optional broad contour
    # search using the full droots array (including zeros), then sort/trim first
    # and only then move the most-negative-imaginary retained root to the front.
    # Moving before trimming incorrectly selected high-order roots such as the
    # 20th root for l=1,n=15 instead of MATLAB's 15th retained root.
    if ak > 0.5:
        plasm_cen = (ak - 1j*ak) * 1.01
        plasm_rad = ak * np.sqrt(2)
    else:
        plasm_cen = -1j*ak * 1.01
        plasm_rad = ak

    res_p = _search_plasmonic(sphr, epis, droots, plasm_cen, plasm_rad)
    if len(res_p) == 0:
        if ak > 0.5:
            res_p = _search_plasmonic(sphr, epis, droots,
                                      (ak - 2j*ak) * 1.01, ak*np.sqrt(2))
        else:
            res_p = _search_plasmonic(sphr, epis, droots, -2j*ak * 1.01, ak)

    # MATLAB repeats the first broad search if droots(1) is duplicated or zero.
    if np.sum(np.abs(droots - droots[0]) < 1e-8) > 1 or droots[0] == 0:
        res_p = _search_plasmonic(sphr, epis, droots, plasm_cen, plasm_rad)

    inserted = False
    if len(res_p):
        best = res_p[np.argmin(np.imag(res_p))]
        if np.all(np.abs(best - droots) > 1e-6):
            if abs(droots[0]) > 0:
                if len(droots) > 1 and abs(droots[1]) > 0:
                    droots[1:] = droots[:-1]
                elif len(droots) > 1:
                    droots[1] = droots[0]
            droots[0] = best
            inserted = True

    if inserted:
        roots = droots.copy()
        if len(roots) > 1:
            rest = roots[1:]
            roots[1:] = rest[np.argsort(np.real(rest))]
        roots = roots[np.abs(roots) > 1e-10]
        roots = roots[:nroots]
    else:
        if found_roots:
            roots = np.array(found_roots, dtype=complex)
        else:
            roots = droots.copy()
        roots = roots[np.argsort(np.real(roots))]
        roots = roots[np.abs(roots) > 1e-10]
        roots = roots[:nroots]

    if len(roots):
        idx_p = np.argmin(np.imag(roots))
        if idx_p > 0:
            plasm = roots[idx_p]
            rest = np.delete(roots, idx_p)
            rest = rest[np.argsort(np.real(rest))]
            roots = np.concatenate([[plasm], rest])

    if len(roots) >= nroots:
        return roots[:nroots]
    return np.pad(roots, (0, nroots - len(roots)), constant_values=0.0)
