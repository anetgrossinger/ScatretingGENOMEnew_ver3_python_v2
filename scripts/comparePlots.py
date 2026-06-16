"""Compare two saved 3-D field datasets and optionally save slice plots."""
from pathlib import Path
import sys
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fields.displayFieldData import displayFieldData, _fill_nan_for_plot


def _cart2sph(x, y, z):
    hxy = np.hypot(x, y)
    return np.arctan2(y, x), np.arctan2(z, hxy), np.hypot(hxy, z)


def _relative_l2(diff, ref, mask):
    finite = np.isfinite(diff) & np.isfinite(ref) & mask
    if not np.any(finite):
        return np.nan
    denom = np.sum(np.abs(ref[finite]) ** 2)
    if denom == 0:
        return np.nan
    return float(np.sqrt(np.sum(np.abs(diff[finite]) ** 2) / denom))


def _save_diff_plot(diff_x, diff_y, diff_z, range_, serialNum, tag, maxPlotValue=None):
    import matplotlib.pyplot as plt
    out_dir = PROJECT_ROOT / 'scripts' / 'data' / 'figures'
    out_dir.mkdir(parents=True, exist_ok=True)
    arrays = [(diff_x, 'Ex'), (diff_y, 'Ey'), (diff_z, 'Ez')]
    mid = diff_x.shape[2] // 2
    x = np.linspace(range_[0], range_[1], diff_x.shape[0])
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), constrained_layout=True)
    if maxPlotValue is None or np.isscalar(maxPlotValue):
        limits = [maxPlotValue] * 3
    else:
        limits = list(maxPlotValue)
    for ax, (arr, name), lim in zip(axes, arrays, limits):
        img = _fill_nan_for_plot(np.real(arr[:, :, mid]).T)
        im = ax.imshow(img, origin='lower', extent=[x[0], x[-1], x[0], x[-1]], cmap='seismic')
        if lim not in (None, False, 0):
            im.set_clim(-float(lim), float(lim))
        ax.set_title(f'{name} |MIE|-|GENOME|')
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        fig.colorbar(im, ax=ax, shrink=0.82)
    fig.suptitle(f'MIE vs GENOME PW difference, serial {serialNum}')
    path = out_dir / f'compare_{tag}_serial{int(serialNum)}.png'
    fig.savefig(path, dpi=140)
    plt.close(fig)
    return str(path)


def comparePlots(name1='MIEPW', name2='GENPW', serialNum=1, mode='ABS',
                 maxL=None, maxN=None, toPlot=False, toSave=True,
                 maxPlotValue=None):
    """Load two saved fields and return component differences.

    The default compares MIEPW against GENPW for the same serial number.  The
    difference follows the original MATLAB script: |field1| - |field2|.
    """
    ex1_re, ey1_re, ez1_re, sphr, range_ = displayFieldData(name1, serialNum, 'Re', maxL, maxN, False, False, maxPlotValue)
    ex1_im, ey1_im, ez1_im, _, _ = displayFieldData(name1, serialNum, 'Im', maxL, maxN, False, False, maxPlotValue)
    ex2_re, ey2_re, ez2_re, _, _ = displayFieldData(name2, serialNum, 'Re', maxL, maxN, False, False, maxPlotValue)
    ex2_im, ey2_im, ez2_im, _, _ = displayFieldData(name2, serialNum, 'Im', maxL, maxN, False, False, maxPlotValue)

    f1x = ex1_re + 1j * ex1_im; f1y = ey1_re + 1j * ey1_im; f1z = ez1_re + 1j * ez1_im
    f2x = ex2_re + 1j * ex2_im; f2y = ey2_re + 1j * ey2_im; f2z = ez2_re + 1j * ez2_im

    mode_upper = str(mode).upper()
    if mode_upper in ('COMPLEX', 'RAW'):
        diff_x, diff_y, diff_z = f1x - f2x, f1y - f2y, f1z - f2z
    else:
        diff_x, diff_y, diff_z = np.abs(f1x) - np.abs(f2x), np.abs(f1y) - np.abs(f2y), np.abs(f1z) - np.abs(f2z)

    x = np.linspace(range_[0], range_[1], int(sphr.len))
    X, Y, Z = np.meshgrid(x, x, x, indexing='xy')
    _, _, r = _cart2sph(X, Y, Z)
    ext = r > sphr.a
    rel = {
        'Ex': _relative_l2(diff_x, f1x, ext),
        'Ey': _relative_l2(diff_y, f1y, ext),
        'Ez': _relative_l2(diff_z, f1z, ext),
    }
    max_abs = {
        'Ex': float(np.nanmax(np.abs(diff_x))),
        'Ey': float(np.nanmax(np.abs(diff_y))),
        'Ez': float(np.nanmax(np.abs(diff_z))),
    }
    print(f"comparePlots {name1} vs {name2} serial {serialNum}")
    print(f"  relative L2 outside sphere: Ex={rel['Ex']:.6g}, Ey={rel['Ey']:.6g}, Ez={rel['Ez']:.6g}")
    print(f"  max |difference|: Ex={max_abs['Ex']:.6g}, Ey={max_abs['Ey']:.6g}, Ez={max_abs['Ez']:.6g}")

    plot_path = None
    if toSave or toPlot:
        plot_path = _save_diff_plot(diff_x, diff_y, diff_z, range_, serialNum, f'{name1}_vs_{name2}', maxPlotValue)
        print(f"  diff plot: {plot_path}")
        if toPlot:
            # displayFieldData handles interactive figures; for compare plots in
            # headless workflows we save the deterministic PNG instead.
            print('  toPlot requested; saved PNG instead of opening an interactive window')

    return diff_x, diff_y, diff_z, rel, max_abs, plot_path


if __name__ == '__main__':
    comparePlots()
