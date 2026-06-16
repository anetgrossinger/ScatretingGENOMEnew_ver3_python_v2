"""Load and optionally display saved two-sphere field data.

Analogue of fields/displayFieldData.py for the two-sphere GENOME geometry.
Reads/writes {file_stem}_2sphrs_Real{N}.mat / _2sphrs_Imag{N}.mat files
using the same details-string format as saveFieldData.py so that
_parse_details() can reconstruct sphere metadata for loadSphr().
"""
import numpy as np
from scipy.io import loadmat, savemat

from justSphereCode.loadSphr import loadSphr
from fields.displayFieldData import (
    _NAME_MAP,
    _mat_dir,
    _mat_string,
    _parse_details,
    _slice_plot,
)


def save_field_data_2sphrs(sphr, Ex, Ey, Ez, name, acN, acL, range_, serialNum):
    """Save complex 3-D field arrays for the two-sphere geometry.

    Writes *_2sphrs_Real{serialNum}.mat and *_2sphrs_Imag{serialNum}.mat
    into scripts/data/mat/.  The details string follows the same convention
    as saveFieldData.py so displayFieldData_2sphrs() can reload them.

    Parameters
    ----------
    sphr : SphereGeometry
        Sphere object (a, k, ep, epi, len, orders, ordersN attributes).
    Ex, Ey, Ez : ndarray
        Complex 3-D field component arrays of shape (len_, len_, len_).
    name : str
        Short field-type key, e.g. 'GENPW'.
    acN, acL : int
        Convergence truncation orders used in the computation.
    range_ : array-like, shape (2,)
        [r_min, r_max] spatial extent of the grid (metres).
    serialNum : int
        File serial number (appended to filename).
    """
    original_name = str(name)
    file_stem, _ = _NAME_MAP.get(original_name, (original_name, 2))
    data_dir = _mat_dir()
    data_dir.mkdir(parents=True, exist_ok=True)

    range_ = np.asarray(range_, dtype=float).ravel()
    details_base = (
        f"{original_name}_n={int(acN):g}_l={int(acL):g}"
        f"_maxN={int(sphr.ordersN):g}_maxL={int(sphr.orders):g}"
        f"_r={sphr.a:g}_k={sphr.k:g}"
        f"_bgEps={sphr.ep:g}"
        f"_sphrEps={np.real(sphr.epi):g}+i{np.imag(sphr.epi):g}"
        f"_grid={sphr.len:d}"
        f"_range={range_[0]:g},{range_[1]:g}"
        f"_d=0"
        f"_direction=(0,0,1)"
        f"_position=(0,0,0)"
    )

    serialNum = int(serialNum)
    real_path = data_dir / f"{file_stem}_2sphrs_Real{serialNum}.mat"
    imag_path = data_dir / f"{file_stem}_2sphrs_Imag{serialNum}.mat"
    savemat(
        real_path,
        {"details": details_base + "_Real",
         "ExRe": np.real(Ex), "EyRe": np.real(Ey), "EzRe": np.real(Ez)},
    )
    savemat(
        imag_path,
        {"details": details_base + "_Imag",
         "ExIm": np.imag(Ex), "EyIm": np.imag(Ey), "EzIm": np.imag(Ez)},
    )
    print(f"save_field_data_2sphrs wrote: {real_path}")
    return str(real_path)


def displayFieldData_2sphrs(name, serialNum=1, mode="Re", maxL=None, maxN=None,
                             toPlot=True, toSave=False, maxPlotValue=None,
                             drawSphereCircle=False, sphereCenters=None,
                             circleProjection=True):
    """Load and optionally display saved two-sphere field data.

    Analogue of displayFieldData() but reads *_2sphrs_Real{N}.mat /
    *_2sphrs_Imag{N}.mat files written by save_field_data_2sphrs().

    Parameters and return values match displayFieldData() exactly so callers
    can switch between the one- and two-sphere variants transparently.

    Parameters
    ----------
    name : str
        Short field-type key (e.g. 'GENPW').  Mapped to a file-stem via
        _NAME_MAP, same as in displayFieldData().
    serialNum : int
        File serial number suffix.
    mode : {'Re', 'Im', 'both'}
        Which part to load.  'both' loads both and returns complex arrays;
        when toPlot/toSave is True it also shows/saves two slice plots.
    maxL, maxN : int or None
        Override the l/n orders stored in the details string when calling
        loadSphr().  None means use the stored values.
    toPlot : bool
        Show slice plots with matplotlib.
    toSave : bool
        Save slice plots to scripts/data/figures/.
    maxPlotValue : float or array-like or None
        Colour-axis limit passed to _slice_plot().
    drawSphereCircle : bool
        If True, draw black outline circles for the sphere projections.
    sphereCenters : array-like or None
        Optional sphere centers.  Defaults to the two-sphere example centers.
    circleProjection : bool
        True draws full-radius projected circles; False draws only the XY slice
        cross-section at the plotted z value.

    Returns
    -------
    Ex, Ey, Ez : ndarray
        Field component arrays (real for mode='Re'/'Im', complex for 'both').
    sphr : SphereGeometry
        Loaded sphere object.
    range_ : ndarray, shape (2,)
        Spatial extent [r_min, r_max].
    """
    original_name = str(name)
    file_stem, dim = _NAME_MAP.get(original_name, (original_name, 2))
    serialNum = int(serialNum)
    mode = str(mode)

    mat_dir = _mat_dir()
    if mode == "Re":
        path = mat_dir / f"{file_stem}_2sphrs_Real{serialNum}.mat"
        mat = loadmat(path)
        details = mat["details"]
        Ex = np.asarray(mat.get("ExRe", mat.get("HxRe")), dtype=float)
        Ey = np.asarray(mat.get("EyRe", mat.get("HyRe", 0)), dtype=float)
        Ez = np.asarray(mat.get("EzRe", mat.get("HzRe", 0)), dtype=float)
    elif mode == "Im":
        path = mat_dir / f"{file_stem}_2sphrs_Imag{serialNum}.mat"
        mat = loadmat(path)
        details = mat["details"]
        Ex = np.asarray(mat.get("ExIm", mat.get("HxIm")), dtype=float)
        Ey = np.asarray(mat.get("EyIm", mat.get("HyIm", 0)), dtype=float)
        Ez = np.asarray(mat.get("EzIm", mat.get("HzIm", 0)), dtype=float)
    else:
        real = displayFieldData_2sphrs(name, serialNum, "Re", maxL, maxN, False, False, maxPlotValue,
                                       drawSphereCircle, sphereCenters, circleProjection)
        imag = displayFieldData_2sphrs(name, serialNum, "Im", maxL, maxN, False, False, maxPlotValue,
                                       drawSphereCircle, sphereCenters, circleProjection)
        Ex = real[0] + 1j * imag[0]
        Ey = real[1] + 1j * imag[1]
        Ez = real[2] + 1j * imag[2]
        sphr = real[3]
        range_ = real[4]
        if toPlot or toSave:
            x = np.linspace(range_[0], range_[1], int(sphr.len))
            title_prefix = f"{file_stem}_2sphrs"
            centers = sphereCenters
            if centers is None and drawSphereCircle:
                centers = [(1.0e-6, 1.0e-6, 1.0e-6), (-1.0e-6, -1.0e-6, -1.0e-6)]
            _slice_plot(np.real(Ex), np.real(Ey), np.real(Ez), x,
                        sphr.ordersN, sphr.orders, 1, maxPlotValue,
                        title_prefix, "Re", save=bool(toSave), show=False,
                        sphere_centers=centers if drawSphereCircle else None,
                        sphere_radius=sphr.a if drawSphereCircle else None,
                        circle_projection=circleProjection, close=not bool(toPlot))
            _slice_plot(np.imag(Ex), np.imag(Ey), np.imag(Ez), x,
                        sphr.ordersN, sphr.orders, 1, maxPlotValue,
                        title_prefix, "Im", save=bool(toSave), show=False,
                        sphere_centers=centers if drawSphereCircle else None,
                        sphere_radius=sphr.a if drawSphereCircle else None,
                        circle_projection=circleProjection, close=not bool(toPlot))
            if toPlot:
                from plotter import show_all, close_all
                show_all()
                close_all()
        return Ex, Ey, Ez, sphr, range_

    info = _parse_details(details, original_name)
    load_name = original_name if original_name in ("MIEPW", "MIEPS") else "GEN"
    maxL = info["maxL"] if maxL is None else int(maxL)
    maxN = info["maxN"] if maxN is None else int(maxN)
    sphr = loadSphr(maxL, maxN, info["a"], info["k"], info["sphr_Nindx"],
                    info["bg_Nindx"], info["len"], load_name)
    range_ = info["range"]

    plot_path = None
    if toPlot or toSave:
        x = np.linspace(range_[0], range_[1], int(sphr.len))
        title_prefix = f"{file_stem}_2sphrs"
        centers = sphereCenters
        if centers is None and drawSphereCircle:
            centers = [(1.0e-6, 1.0e-6, 1.0e-6), (-1.0e-6, -1.0e-6, -1.0e-6)]
        plot_path = _slice_plot(Ex, Ey, Ez, x, info["n"], info["l"], 1,
                                maxPlotValue, title_prefix, mode,
                                save=bool(toSave), show=bool(toPlot),
                                sphere_centers=centers if drawSphereCircle else None,
                                sphere_radius=sphr.a if drawSphereCircle else None,
                                circle_projection=circleProjection)
        if plot_path:
            print(f"displayFieldData_2sphrs saved {mode} slice plot: {plot_path}")
        elif toPlot:
            print(f"displayFieldData_2sphrs displayed {mode} slice plot")

    print(f"displayFieldData_2sphrs loaded {mode}: {path}")
    print(f"  Ex/Ey/Ez shape: {Ex.shape}, "
          f"finite: {np.isfinite(Ex).sum()}/{Ex.size}, "
          f"{np.isfinite(Ey).sum()}/{Ey.size}, "
          f"{np.isfinite(Ez).sum()}/{Ez.size}")
    if plot_path:
        print(f"  plot: {plot_path}")
    return Ex, Ey, Ez, sphr, range_
