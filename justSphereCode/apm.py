"""
Argument Principle Method (APM) for contour root finding.

Reference: Delves & Lyness (1967), adapted from the MATLAB implementation.
"""
import numpy as np


def apm(fn, c, r, o, phi, zsings, zroots, tol, *args):
    """
    Locate roots of f inside an oblate elliptic contour.

    Parameters
    ----------
    fn     : callable  fn(z, *args) -> f(z)/f'(z)   (Newton ratio)
    c      : complex   contour centre
    r      : float     contour radius (semi-major axis)
    o      : float     oblateness  (1 = circle, <1 = oblate on imag axis)
    phi    : float     rotation angle (rad)
    zsings : array     singularities inside the contour (for deflation)
    zroots : array     already-known roots inside the contour (for deflation)
    tol    : float     tolerance on the integer root count
    *args  : extra arguments forwarded to fn

    Returns
    -------
    sroots : ndarray of complex roots found inside the contour
    """
    zsings = np.atleast_1d(np.asarray(zsings, dtype=complex)) if np.size(zsings) else np.array([], dtype=complex)
    zroots = np.atleast_1d(np.asarray(zroots, dtype=complex)) if np.size(zroots) else np.array([], dtype=complex)
    nsings = len(zsings)
    kroots = len(zroots)

    ipts    = 32
    maxpts  = 512

    # Contour parameterisation  z(t) = c + r * expt(t),  t in [0,1)
    t     = np.linspace(0, 1, maxpts + 1)[:-1]
    expt  = np.exp(1j * phi) * (np.cos(2*np.pi*t) + 1j*o*np.sin(2*np.pi*t))
    dexpt = np.exp(1j * phi) * (o*np.cos(2*np.pi*t) + 1j*np.sin(2*np.pi*t))
    z     = c + r * expt

    fnval = np.zeros(maxpts, dtype=complex)
    flag  = False
    tot   = np.arange(0, maxpts, maxpts // ipts)

    # Trapezoidal rule, doubling points until root count is close to an integer
    for k in range(int(np.log2(maxpts / ipts)) + 1):
        step = maxpts // ipts // (2**k)
        if k == 0:
            add = tot
        else:
            add = np.arange(step, maxpts, 2*step)
        with np.errstate(divide='ignore', invalid='ignore'):
            try:
                fnval[add] = dexpt[add] / fn(z[add], *args)
            except Exception:
                fnval[add] = np.nan
        fnval[~np.isfinite(fnval)] = 0.0

        cnt = r * np.mean(fnval[tot])
        err = abs(cnt - round(cnt.real))
        if err < tol:
            flag = True
            break
        tot = np.arange(0, maxpts, step)

    nroots_cnt = int(round(cnt.real)) + nsings - kroots
    if nroots_cnt <= 0:
        return np.array([], dtype=complex)

    # Power sums  S_s = sum_i u_i^s  where u_i = (z_i - c)/r
    s  = np.arange(1, nroots_cnt + 1)
    et = expt[tot]
    fv = fnval[tot]
    sp = r * np.array([np.mean(et**si * fv) for si in s])

    # Deflate singularities
    if nsings > 0:
        us  = (zsings - c) / r
        sp += np.array([np.sum(us**si) for si in s])

    # Deflate known roots
    if kroots > 0:
        ur  = (zroots - c) / r
        sp -= np.array([np.sum(ur**si) for si in s])

    # Newton's identities: recover elementary symmetric polynomials ep[k]
    # from power sums so that  prod(u - u_i) = sum_k (-1)^k ep[k] u^(n-k)
    ep    = np.zeros(nroots_cnt + 1, dtype=complex)
    ep[0] = 1.0
    for k in range(1, nroots_cnt + 1):
        inds  = np.arange(1, k + 1)          # 1-based
        ep[k] = (1.0 / k) * np.sum((-1)**(inds - 1) * ep[k - inds] * sp[inds - 1])

    # Polynomial whose roots are the normalised eigenvalues u_i
    poly_coeffs = np.array([(-1)**i * ep[i] for i in range(nroots_cnt + 1)])
    if np.all(poly_coeffs == 0):
        return np.array([], dtype=complex)

    uroots = np.roots(poly_coeffs)
    sroots = np.sort_complex(c + r * uroots)
    return sroots
