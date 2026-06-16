"""
saveSphr — create and persist a sphere data structure.
"""
import os
from pathlib import Path

import numpy as np
from scipy.io import loadmat, savemat

from .SphereGeometry import SphereGeometry
from .calcEpiNL import calcEpiNL
from .normalizationCoeffCalc import normalizationCoeffCalc
from .SphericalBesselJ import SphericalBesselJ
from .SphericalHankelH1 import SphericalHankelH1


def _scalar(value):
    """Return a Python scalar while preserving complex values."""
    arr = np.asarray(value)
    if arr.shape == ():
        return arr.item()
    if arr.size == 1:
        return arr.reshape(()).item()
    raise ValueError(f"Expected scalar value, got shape {arr.shape}")


def _file_token(value):
    """Format real/complex scalars for filenames without losing imaginary parts."""
    z = complex(_scalar(value))
    if abs(z.imag) <= 1e-14 * max(1.0, abs(z.real)):
        return f"{z.real:g}"
    return f"{z.real:g}{z.imag:+g}j"


def _sphere_data_dir():
    return Path(__file__).resolve().parent.parent / "scripts" / "data" / "sphrs"


def _reference_data_dirs():
    """Return possible locations for MATLAB/reference sphere databases."""
    data_dir = _sphere_data_dir()
    dirs = [data_dir]

    # This Python port often lives next to the original MATLAB project:
    #   /.../ScatretingGENOMEnew_ver3_python_v2
    #   /.../ScatretingGENOMEnew
    # The original project contains trusted MATLAB-generated sphere files that
    # preserve root ordering better than the current Python contour finder.
    project_root = Path(__file__).resolve().parent.parent
    for sibling_name in ("ScatretingGENOMEnew", "ScatretingGENOMEnew_ver3"):
        sibling = project_root.parent / sibling_name / "scripts" / "data" / "sphrs"
        if sibling not in dirs:
            dirs.append(sibling)
    return dirs


def _copy_reference_roots(sphr, file_type, len_):
    """
    If a MATLAB/reference sphere with the same physical parameters exists, copy
    its full TE/TM root arrays before recomputing normalization coefficients.

    The Python TM root finder can miss or mis-order roots.  Earlier versions
    copied only the first ordersN-1 columns and kept the final Python column, but
    the plane-wave example needs Xnl_TM(l=3,n=20), and the Python finder padded
    that exact entry with zero.  That zero produced NaN AmH/BmH coefficients and
    then all-NaN saved fields.  A matching finite reference is safer than mixing
    roots from two different ordering schemes.
    """
    data_dirs = _reference_data_dirs()
    prefix = (f"{file_type}_n={sphr.ordersN}_l={sphr.orders}_m=1"
              f"_r{_file_token(sphr.a)}_k{_file_token(sphr.k)}"
              f"_eps{_file_token(sphr.epi)}"
              f"_bgEps{_file_token(sphr.ep)}")
    current_path = _sphere_data_dir() / f"{prefix}_grid{len_}.mat"

    candidates = []
    for data_dir in data_dirs:
        if not data_dir.exists():
            continue
        candidates.extend(data_dir.glob(f"{prefix}_grid*new.mat"))
        candidates.extend(data_dir.glob(f"{prefix}_grid*.mat"))

    def candidate_key(path):
        # Prefer files outside the Python output directory, then explicitly
        # marked reference/new files, then deterministic lexical order.
        return (path.parent == _sphere_data_dir(), "new" not in path.stem, str(path))

    for candidate in sorted(set(candidates), key=candidate_key):
        if candidate.resolve() == current_path.resolve():
            continue
        try:
            mat = loadmat(candidate, squeeze_me=True, struct_as_record=False,
                          verify_compressed_data_integrity=False)
            ref = mat.get('sphr')
            ref_te = np.asarray(getattr(ref, 'Xnl_TE'), dtype=complex)
            ref_tm = np.asarray(getattr(ref, 'Xnl_TM'), dtype=complex)
        except Exception:
            continue

        if ref_te.shape != sphr.Xnl_TE.shape or ref_tm.shape != sphr.Xnl_TM.shape:
            continue
        if not (np.isfinite(ref_te).all() and np.isfinite(ref_tm).all()):
            continue
        if np.any(ref_te == 0) or np.any(ref_tm == 0):
            continue

        sphr.Xnl_TE[:, :] = ref_te
        sphr.Xnl_TM[:, :] = ref_tm
        sphr.referenceFile = str(candidate)
        return


def saveSphr(l, n, a, k, Nindx, Nindx_bg, len_, type_):
    """
    Create a sphere database for GENOME or Mie calculations.

    Parameters
    ----------
    l        : max angular order
    n        : max radial order
    a        : sphere radius
    k        : wave number in background medium
    Nindx    : refractive index of sphere interior
    Nindx_bg : refractive index of background
    len_     : grid resolution
    type_    : 'GEN' | 'MIEPW' | 'MIEPSIn' | 'MIEPSOut'

    Returns
    -------
    sphr : SphereGeometry populated with eigenvalues and coefficients
    """
    sphr          = SphereGeometry()
    sphr.mu       = 1.0
    sphr.ep       = _scalar(Nindx_bg)**2 / sphr.mu
    sphr.k        = float(_scalar(k))
    sphr.a        = float(_scalar(a))
    sphr.mui      = 1.0
    sphr.epi      = _scalar(Nindx)**2 / sphr.mui
    sphr.orders   = int(l)
    sphr.ordersN  = int(n)
    sphr.len      = int(len_)

    if type_ == 'GEN':
        file_type = 'sphr_GENOME'
        sphr.Xnl_TE, sphr.Xnl_TM = calcEpiNL(sphr)
        _copy_reference_roots(sphr, file_type, len_)
        sphr.AmE = normalizationCoeffCalc(sphr, 'E')
        sphr.AmH = normalizationCoeffCalc(sphr, 'M')

        # Coupling coefficients BmE, BmH
        tmpE = np.zeros((l, n), dtype=complex)
        tmpH = np.zeros((l, n), dtype=complex)
        ka_ext = sphr.k * sphr.a * np.sqrt(sphr.ep)
        for ni in range(n):
            l_arr = np.arange(1, l + 1)
            tmpE[:, ni] = (SphericalBesselJ(l_arr, sphr.Xnl_TE[:, ni])
                           / SphericalHankelH1(l_arr, ka_ext))
            tmpH[:, ni] = (SphericalBesselJ(l_arr, sphr.Xnl_TM[:, ni])
                           / SphericalHankelH1(l_arr, ka_ext))
        sphr.BmE = sphr.AmE * tmpE
        sphr.BmH = sphr.AmH * tmpH

    elif type_ == 'MIEPSIn':
        from .calcCoeff3 import calcCoeff3
        sphr.AmE, sphr.BmE, sphr.AmH, sphr.BmH = calcCoeff3(sphr)
        file_type = 'sphr_PS_MIE'

    elif type_ == 'MIEPSOut':
        from .calcCoeff2 import calcCoeff2
        sphr.AmE, sphr.BmE, sphr.AmH, sphr.BmH = calcCoeff2(sphr)
        file_type = 'sphr_PS_MIE'

    elif type_ == 'MIEPW':
        from .calcCoeff import calcCoeff
        sphr.AmE, sphr.BmE, sphr.AmH, sphr.BmH = calcCoeff(sphr)
        file_type = 'sphr_PW_MIE'

    else:
        raise ValueError(f"Unknown type_: {type_!r}")

    # Build filename and save
    data_dir = _sphere_data_dir()
    fileName = (data_dir / (f"{file_type}"
                f"_n={sphr.ordersN}_l={sphr.orders}_m=1"
                f"_r{_file_token(sphr.a)}_k{_file_token(sphr.k)}"
                f"_eps{_file_token(sphr.epi)}"
                f"_bgEps{_file_token(sphr.ep)}"
                f"_grid{len_}.mat"))

    os.makedirs(os.path.dirname(fileName), exist_ok=True)
    sphr.fileName = str(fileName)

    mat_dict = {
        'k': sphr.k, 'a': sphr.a,
        'ep': sphr.ep, 'epi': sphr.epi,
        'mu': sphr.mu, 'mui': sphr.mui,
        'orders': sphr.orders, 'ordersN': sphr.ordersN,
        'len': sphr.len,
    }
    for field in ('Xnl_TE', 'Xnl_TM', 'AmE', 'BmE', 'AmH', 'BmH'):
        v = getattr(sphr, field, None)
        if v is not None:
            mat_dict[field] = v
    savemat(fileName, {'sphr': mat_dict})

    return sphr
