"""Load and optionally display saved field data.

Python implementation of the useful 3-D path in MATLAB fields/displayFieldData.m.
It reads the Real/Imag .mat files written by saveFieldData.py, reconstructs the
sphere metadata from the `details` string, returns Ex/Ey/Ez, and optionally saves
slice plots through matplotlib.
"""
from pathlib import Path
import re
import numpy as np
from scipy.io import loadmat

from justSphereCode.loadSphr import loadSphr


_NAME_MAP = {
    "GENMD": ("scattering_field_MD_GENOME", 3),
    "GENGRN": ("incident_field_GRN_GENOME", 3),
    "GRN": ("incident_field_GRN", 3),
    "PLN": ("incident_field_PW", 3),
    "GENPSH": ("scattering_magnetic_field_PS_GENOME", -3),
    "GENPWH": ("scattering_magnetic_field_PW_GENOME", -3),
    "GENPS": ("scattering_field_PS_GENOME", 3),
    "GENPW": ("scattering_field_PW_GENOME", 3),
    "MIEPS": ("scattering_field_PS_MIE", 3),
    "MIEPW": ("scattering_field_PW_MIE", 3),
    "NUMGENPS": ("numerical_field_PS_GENOME", 3),
    "NUMGENPW": ("numerical_field_PW_GENOME", 3),
    "NUMMIEPS": ("numerical_field_PS_MIE", 3),
    "NUMMIEPW": ("numerical_field_PW_MIE", 3),
    "GENPSX": ("scattering_field_YZ_PS_GENOME", 2),
    "GENPSY": ("scattering_field_XZ_PS_GENOME", 2),
    "GENPSZ": ("scattering_field_XY_PS_GENOME", 2),
    "GENPWX": ("scattering_field_YZ_PW_GENOME", 2),
    "GENPWY": ("scattering_field_XZ_PW_GENOME", 2),
    "GENPWZ": ("scattering_field_XY_PW_GENOME", 2),
    "FRETX": ("scattering_field_YZ_FRET", 1),
    "FRETY": ("scattering_field_XZ_FRET", 1),
    "FRETZ": ("scattering_field_XY_FRET", 1),
    "POYNT": ("poynting", 1),
}


def _mat_dir():
    return Path(__file__).resolve().parent.parent / "scripts" / "data" / "mat"


def _fig_dir():
    path = Path(__file__).resolve().parent.parent / "scripts" / "data" / "figures"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _mat_string(value):
    arr = np.asarray(value)
    if arr.dtype.kind in ("U", "S"):
        return str(arr.squeeze())
    if arr.dtype == object:
        return str(arr.squeeze().item())
    if arr.ndim == 2 and arr.dtype.kind in ("u", "i"):
        return "".join(chr(int(c)) for c in arr.ravel())
    return str(arr.squeeze())


def _parse_details(details, original_name):
    details = _mat_string(details)
    # Drop the terminal _Real/_Imag suffix before parsing.
    details = re.sub(r"_(RealH|ImagH|Real|Imag)$", "", details)
    num = r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?"
    pattern = re.compile(
        rf"^(?P<name>.+)_n=(?P<n>{num})_l=(?P<l>{num})"
        rf"(?:_maxN=(?P<maxN>{num})_maxL=(?P<maxL>{num}))?"
        rf"_r=(?P<a>{num})_k=(?P<k>{num})"
        rf"_bgEps=(?P<bg>{num})_sphrEps=(?P<sr>{num})\+i(?P<si>{num})"
        rf"_grid=(?P<len>\d+)_range=(?P<r0>{num}),(?P<r1>{num})_d=(?P<d>{num})"
        rf"_direction=\((?P<od0>{num}),(?P<od1>{num}),(?P<od2>{num})\)"
        rf"_position=\((?P<pd0>{num}),(?P<pd1>{num}),(?P<pd2>{num})\)$"
    )
    match = pattern.match(details)
    if not match:
        raise ValueError(f"Could not parse field details string: {details!r}")
    g = match.groupdict()
    sphr_eps = complex(float(g["sr"]), float(g["si"]))
    return {
        "details_name": g["name"],
        "n": int(float(g["n"])),
        "l": int(float(g["l"])),
        "maxN": int(float(g["maxN"] or g["n"])),
        "maxL": int(float(g["maxL"] or g["l"])),
        "a": float(g["a"]),
        "k": float(g["k"]),
        "bg_Nindx": np.sqrt(complex(float(g["bg"]), 0.0)),
        "sphr_Nindx": np.sqrt(sphr_eps),
        "len": int(g["len"]),
        "range": np.array([float(g["r0"]), float(g["r1"])]),
        "d": float(g["d"]),
        "oD": np.array([float(g["od0"]), float(g["od1"]), float(g["od2"])]),
        "pD": np.array([float(g["pd0"]), float(g["pd1"]), float(g["pd2"])]),
        "original_name": original_name,
    }


def _fill_nan_for_plot(image):
    """Fill plotting-only NaNs from the nearest finite neighbor.

    Field arrays intentionally keep MATLAB-style NaNs at spherical-coordinate
    singularities (typically axes/center).  This helper is used only right
    before imshow so stored data and numerical comparisons remain unchanged
    while plots do not show artificial holes.
    """
    image = np.asarray(image, dtype=float)
    bad = ~np.isfinite(image)
    if not np.any(bad):
        return image
    good = ~bad
    if not np.any(good):
        return np.zeros_like(image)
    try:
        from scipy.ndimage import distance_transform_edt
        nearest = distance_transform_edt(bad, return_distances=False, return_indices=True)
        return image[tuple(nearest)]
    except Exception:
        filled = image.copy()
        finite_mean = float(np.nanmean(filled))
        for _ in range(max(filled.shape) * 2):
            remaining = ~np.isfinite(filled)
            if not np.any(remaining):
                return filled
            updated = filled.copy()
            for i, j in zip(*np.where(remaining)):
                for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1),
                               (-1, -1), (-1, 1), (1, -1), (1, 1)):
                    ii, jj = i + di, j + dj
                    if 0 <= ii < filled.shape[0] and 0 <= jj < filled.shape[1] and np.isfinite(filled[ii, jj]):
                        updated[i, j] = filled[ii, jj]
                        break
            filled = updated
        filled[~np.isfinite(filled)] = finite_mean
        return filled


def _sphere_circle_specs(sphere_centers, sphere_radius, z_slice=0.0, projection=True):
    """Return (x, y, r) circle specs for drawing sphere outlines on an XY slice."""
    if sphere_centers is None or sphere_centers is False or sphere_radius in (None, False, 0):
        return []
    centers = np.asarray(sphere_centers, dtype=float)
    if centers.ndim == 1:
        centers = centers.reshape(1, -1)
    specs = []
    for center in centers:
        if center.size >= 3:
            cx, cy, cz = center[:3]
            if projection:
                r = float(sphere_radius)
            else:
                dz = float(z_slice) - float(cz)
                if abs(dz) > float(sphere_radius):
                    continue
                r = float(np.sqrt(float(sphere_radius) ** 2 - dz ** 2))
        elif center.size == 2:
            cx, cy = center[:2]
            r = float(sphere_radius)
        else:
            raise ValueError("sphere_centers entries must have 2 or 3 coordinates")
        specs.append((float(cx), float(cy), r))
    return specs


def _add_sphere_circles(ax, circle_specs, color="black", linewidth=1.8):
    """Draw sphere outline circles on one matplotlib axis."""
    if not circle_specs:
        return
    import matplotlib.pyplot as plt
    for cx, cy, radius in circle_specs:
        ax.add_patch(plt.Circle((cx, cy), radius, color=color, linewidth=linewidth, fill=False))


def _slice_plot(F1, F2, F3, x, n, l, m, limit, title_prefix, mode,
                save_path=None, save=False, show=True, sphere_centers=None,
                sphere_radius=None, circle_color="black", circle_projection=True,
                close=True):
    import matplotlib.pyplot as plt

    fields = [(F1, "Ex"), (F2, "Ey"), (F3, "Ez")]
    mid = len(x) // 2
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), constrained_layout=True)
    z_slice = float(x[mid])
    circle_specs = _sphere_circle_specs(sphere_centers, sphere_radius, z_slice, circle_projection)
    if np.isscalar(limit) or limit is None:
        limits = [limit, limit, limit]
    else:
        limits = list(limit)
    for ax, (arr, label), lim in zip(axes, fields, limits):
        image = _fill_nan_for_plot(np.asarray(arr)[:, :, mid])
        im = ax.imshow(image.T, origin="lower", extent=[x[0], x[-1], x[0], x[-1]], cmap="jet")
        if lim not in (None, False, 0):
            im.set_clim(-float(lim), float(lim))
        ax.set_title(f"{label} {'Real' if mode == 'Re' else 'Imag'}")
        _add_sphere_circles(ax, circle_specs, color=circle_color)
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        fig.colorbar(im, ax=ax, shrink=0.82)
    fig.suptitle(f"{title_prefix} mode={mode}, n={n}, l={l}, m={m}")
    saved_path = None
    if save:
        if save_path is None:
            save_path = _fig_dir() / f"{title_prefix}_{mode}_n{n}_l{l}_m{m}.png"
        fig.savefig(save_path, dpi=140)
        saved_path = str(save_path)
    if show:
        plt.show()
    if close:
        plt.close(fig)
    return saved_path


def displayFieldData(name, serialNum=1, mode="Re", maxL=None, maxN=None,
                     toPlot=True, toSave=False, maxPlotValue=None,
                     drawSphereCircle=False, sphereCenters=None,
                     circleProjection=True):
    original_name = str(name)
    file_stem, dim = _NAME_MAP.get(original_name, (original_name, 2))
    serialNum = int(serialNum)
    mode = str(mode)

    mat_dir = _mat_dir()
    if mode == "Re":
        path = mat_dir / f"{file_stem}_1sphrs_Real{serialNum}.mat"
        mat = loadmat(path)
        details = mat["details"]
        Ex = np.asarray(mat.get("ExRe", mat.get("HxRe")), dtype=float)
        Ey = np.asarray(mat.get("EyRe", mat.get("HyRe", 0)), dtype=float)
        Ez = np.asarray(mat.get("EzRe", mat.get("HzRe", 0)), dtype=float)
    elif mode == "Im":
        path = mat_dir / f"{file_stem}_1sphrs_Imag{serialNum}.mat"
        mat = loadmat(path)
        details = mat["details"]
        Ex = np.asarray(mat.get("ExIm", mat.get("HxIm")), dtype=float)
        Ey = np.asarray(mat.get("EyIm", mat.get("HyIm", 0)), dtype=float)
        Ez = np.asarray(mat.get("EzIm", mat.get("HzIm", 0)), dtype=float)
    else:
        real = displayFieldData(name, serialNum, "Re", maxL, maxN, False, False, maxPlotValue,
                                drawSphereCircle, sphereCenters, circleProjection)
        imag = displayFieldData(name, serialNum, "Im", maxL, maxN, False, False, maxPlotValue,
                                drawSphereCircle, sphereCenters, circleProjection)
        Ex = real[0] + 1j * imag[0]
        Ey = real[1] + 1j * imag[1]
        Ez = real[2] + 1j * imag[2]
        sphr = real[3]
        range_ = real[4]
        if toPlot or toSave:
            x = np.linspace(range_[0], range_[1], int(sphr.len))
            centers = [(0.0, 0.0, 0.0)] if sphereCenters is None and drawSphereCircle else sphereCenters
            _slice_plot(np.real(Ex), np.real(Ey), np.real(Ez), x,
                        sphr.ordersN, sphr.orders, 1, maxPlotValue,
                        file_stem, "Re", save=bool(toSave), show=False,
                        sphere_centers=centers if drawSphereCircle else None,
                        sphere_radius=sphr.a if drawSphereCircle else None,
                        circle_projection=circleProjection, close=not bool(toPlot))
            _slice_plot(np.imag(Ex), np.imag(Ey), np.imag(Ez), x,
                        sphr.ordersN, sphr.orders, 1, maxPlotValue,
                        file_stem, "Im", save=bool(toSave), show=False,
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
        centers = [(0.0, 0.0, 0.0)] if sphereCenters is None and drawSphereCircle else sphereCenters
        plot_path = _slice_plot(Ex, Ey, Ez, x, info["n"], info["l"], 1,
                                maxPlotValue, file_stem, mode,
                                save=bool(toSave), show=bool(toPlot),
                                sphere_centers=centers if drawSphereCircle else None,
                                sphere_radius=sphr.a if drawSphereCircle else None,
                                circle_projection=circleProjection)
        if plot_path:
            print(f"displayFieldData saved {mode} slice plot: {plot_path}")
        elif toPlot:
            print(f"displayFieldData displayed {mode} slice plot")

    print(f"displayFieldData loaded {mode}: {path}")
    print(f"  Ex/Ey/Ez shape: {Ex.shape}, finite: {np.isfinite(Ex).sum()}/{Ex.size}, {np.isfinite(Ey).sum()}/{Ey.size}, {np.isfinite(Ez).sum()}/{Ez.size}")
    if plot_path:
        print(f"  plot: {plot_path}")
    return Ex, Ey, Ez, sphr, range_
