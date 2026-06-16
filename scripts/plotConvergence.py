"""Convergence plots for MIE vs GENOME plane-wave fields."""
from pathlib import Path
import sys
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fields.displayFieldData import displayFieldData


def _cart2sph(x, y, z):
    hxy = np.hypot(x, y)
    return np.arctan2(y, x), np.arctan2(z, hxy), np.hypot(hxy, z)


def _rel_l2(mie, gen, mask):
    finite = np.isfinite(mie) & np.isfinite(gen) & mask
    if not np.any(finite):
        return np.nan
    denom = np.sum(np.abs(mie[finite]) ** 2)
    if denom == 0:
        return np.nan
    return float(np.sqrt(np.sum(np.abs(mie[finite] - gen[finite]) ** 2) / denom))


def _load_complex(name, serial, maxL, maxN):
    ex_re, ey_re, ez_re, sphr, range_ = displayFieldData(name, serial, 'Re', maxL, maxN, False, False)
    ex_im, ey_im, ez_im, _, _ = displayFieldData(name, serial, 'Im', maxL, maxN, False, False)
    return ex_re + 1j * ex_im, ey_re + 1j * ey_im, ez_re + 1j * ez_im, sphr, range_


def plotConvergence(maxN=None, accN=None, maxL=None, accL=None, a=None, k=None,
                    bg_Nindx=None, sphr_Nindx=None, range_=None, mode='PW',
                    toPlot=False, len_=None, serials=None, toSave=True):
    """Plot how MIE-vs-GENOME error behaves as saved L/N cutoffs increase.

    The field generators save one serial per requested cutoff.  This function
    assumes serial 1 corresponds to the first cutoff, serial 2 to the second,
    etc., loads MIEPW and GENPW, computes relative L2 error outside the sphere,
    and saves a PNG plus a CSV-like text table.
    """
    if accL is None:
        accL_values = np.array([int(maxL)], dtype=int)
    else:
        accL_values = np.asarray(accL, dtype=int).reshape(-1)
    if accN is None:
        accN_values = np.array([int(maxN)] * len(accL_values), dtype=int)
    else:
        accN_values = np.asarray(accN, dtype=int).reshape(-1)
        if accN_values.size == 1 and accL_values.size > 1:
            accN_values = np.repeat(accN_values, accL_values.size)
    if serials is None:
        serials = np.arange(1, len(accL_values) + 1, dtype=int)
    else:
        serials = np.asarray(serials, dtype=int).reshape(-1)

    rows = []
    for i, serial in enumerate(serials):
        l_val = int(accL_values[min(i, len(accL_values) - 1)])
        n_val = int(accN_values[min(i, len(accN_values) - 1)])
        mie_x, mie_y, mie_z, sphr, loaded_range = _load_complex('MIEPW', int(serial), maxL, maxN)
        gen_x, gen_y, gen_z, _, _ = _load_complex('GENPW', int(serial), maxL, maxN)
        x = np.linspace(loaded_range[0], loaded_range[1], int(sphr.len))
        X, Y, Z = np.meshgrid(x, x, x, indexing='xy')
        _, _, r = _cart2sph(X, Y, Z)
        ext = r > sphr.a
        row = {
            'serial': int(serial),
            'L': l_val,
            'N': n_val,
            'modes': int(l_val * n_val),
            'Ex': _rel_l2(mie_x, gen_x, ext),
            'Ey': _rel_l2(mie_y, gen_y, ext),
            'Ez': _rel_l2(mie_z, gen_z, ext),
        }
        rows.append(row)
        print(f"convergence serial={row['serial']} L={row['L']} N={row['N']} modes={row['modes']} "
              f"Ex={row['Ex']:.6g} Ey={row['Ey']:.6g} Ez={row['Ez']:.6g}")

    out_dir = PROJECT_ROOT / 'scripts' / 'data' / 'figures'
    out_dir.mkdir(parents=True, exist_ok=True)
    table_path = out_dir / 'mie_vs_genome_convergence.csv'
    with open(table_path, 'w', encoding='utf-8') as f:
        f.write('serial,L,N,modes,Ex,Ey,Ez\n')
        for row in rows:
            f.write(f"{row['serial']},{row['L']},{row['N']},{row['modes']},{row['Ex']},{row['Ey']},{row['Ez']}\n")
    print(f"convergence table: {table_path}")

    plot_path = None
    if toSave or toPlot:
        import matplotlib.pyplot as plt
        modes = np.array([r['modes'] for r in rows], dtype=float)
        fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
        for comp in ('Ex', 'Ey', 'Ez'):
            ax.plot(modes, [r[comp] for r in rows], marker='o', label=comp)
        ax.set_xlabel('total modes (N * L)')
        ax.set_ylabel('relative L2 error outside sphere')
        ax.set_title('MIE vs GENOME plane-wave convergence')
        ax.grid(True, alpha=0.3)
        ax.legend()
        plot_path = out_dir / 'mie_vs_genome_convergence.png'
        fig.savefig(plot_path, dpi=150)
        if toPlot:
            print('toPlot requested; saved convergence PNG instead of opening an interactive window')
        plt.close(fig)
        print(f"convergence plot: {plot_path}")

    return rows, str(plot_path) if plot_path else None, str(table_path)


if __name__ == '__main__':
    plotConvergence()
