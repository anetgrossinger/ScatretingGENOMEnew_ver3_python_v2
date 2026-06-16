"""End-to-end MIE-vs-GENOME plane-wave comparison.

Workflow implemented here:
1. Create the MIE sphere with saveSphr.py (and the matching GENOME sphere).
2. Save MIE field data with MiePlanewaveSolution.py and GENOME field data with
   savePlaneWaveData.py.
3. Compare the saved fields with comparePlots.py.
4. Plot convergence as L and N increase with plotConvergence.py.

Run from the project root, for example:
    MPLBACKEND=Agg python scripts/comparePW.py --len 9 --maxL 6 --maxN 6 --cutoffs 2,4,6
"""
from pathlib import Path
import argparse
import sys
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.saveSphr import saveSphr
from fields.savePlaneWaveData import savePlaneWaveData
from fields.MiePlanewaveSolution import MiePlanewaveSolution
from scripts.comparePlots import comparePlots
from scripts.plotConvergence import plotConvergence


def _parse_cutoffs(text, max_l, max_n):
    if text is None or str(text).strip() == '':
        candidates = [2, 4, 6, 8, 10]
        vals = [v for v in candidates if v <= max_l and v <= max_n]
        if not vals:
            vals = [min(max_l, max_n)]
        return vals
    vals = [int(part.strip()) for part in str(text).split(',') if part.strip()]
    vals = [v for v in vals if v > 0]
    if not vals:
        raise ValueError('No positive cutoffs were provided')
    if max(vals) > max_l or max(vals) > max_n:
        raise ValueError(f'cutoffs must be <= maxL and <= maxN; got {vals}, maxL={max_l}, maxN={max_n}')
    return vals


def run_compare_pw(maxL=8, maxN=8, len_=11, radius=2e-6, wavelength=633e-9,
                   permittivity=2.25 + 0j, bg_Nindx=1.0, range_factor=2.0,
                   cutoffs=None, to_plot=False, to_save=True):
    k = 2 * np.pi / wavelength
    sphr_Nindx = np.sqrt(complex(permittivity))
    a = float(radius)
    range_ = np.array([-range_factor * a, range_factor * a], dtype=float)
    cutoffs = _parse_cutoffs(cutoffs, maxL, maxN)

    print('comparePW parameters')
    print(f'  maxL={maxL}, maxN={maxN}, len={len_}')
    print(f'  radius={a:g}, wavelength={wavelength:g}, k={k:g}')
    print(f'  sphere refractive index={sphr_Nindx}, bg_Nindx={bg_Nindx}')
    print(f'  range={range_[0]:g},{range_[1]:g}')
    print(f'  cutoffs={cutoffs}')

    print('\n[1/4] Creating sphere databases')
    mie_sphr = saveSphr(maxL, maxN, a, k, sphr_Nindx, bg_Nindx, len_, 'MIEPW')
    gen_sphr = saveSphr(maxL, maxN, a, k, sphr_Nindx, bg_Nindx, len_, 'GEN')
    print(f'  MIE sphere: {mie_sphr.fileName}')
    print(f'  GEN sphere: {gen_sphr.fileName}')

    print('\n[2/4] Saving field data for each cutoff')
    compare_rows = []
    for serial, cutoff in enumerate(cutoffs, start=1):
        print(f'\n  cutoff L=N={cutoff}, serial={serial}')
        MiePlanewaveSolution(maxN=maxN, accN=cutoff, maxL=maxL, accL=cutoff,
                             a=a, k=k, bg_Nindx=bg_Nindx, sphr_Nindx=sphr_Nindx,
                             len_=len_, range_=range_, saveMode=2,
                             jones=np.array([0, 0, 0], dtype=complex),
                             dD=np.array([0, 0, 1], dtype=complex),
                             serialNum=serial, noAdditions=False)
        savePlaneWaveData(maxN=maxN, accN=cutoff, maxL=maxL, accL=cutoff,
                          a=a, k=k, bg_Nindx=bg_Nindx, sphr_Nindx=sphr_Nindx,
                          len_=len_, range_=range_, saveMode=2,
                          rD=0, dD=np.array([1, 0, 0], dtype=complex),
                          firstIndx=serial, noAdditions=False)

        print('\n[3/4] Comparing saved fields')
        _, _, _, rel, max_abs, plot_path = comparePlots('MIEPW', 'GENPW', serial,
                                                        mode='ABS', maxL=maxL,
                                                        maxN=maxN, toPlot=to_plot,
                                                        toSave=to_save,
                                                        maxPlotValue=None)
        compare_rows.append({'serial': serial, 'L': cutoff, 'N': cutoff,
                             'rel': rel, 'max_abs': max_abs,
                             'plot': plot_path})

    print('\n[4/4] Plotting convergence')
    conv_rows, conv_plot, conv_table = plotConvergence(maxN=maxN, accN=np.array(cutoffs),
                                                       maxL=maxL, accL=np.array(cutoffs),
                                                       a=a, k=k, bg_Nindx=bg_Nindx,
                                                       sphr_Nindx=sphr_Nindx,
                                                       range_=range_, mode='PW',
                                                       toPlot=to_plot, len_=len_,
                                                       serials=np.arange(1, len(cutoffs) + 1),
                                                       toSave=to_save)
    print('\nSummary')
    for row in compare_rows:
        rel = row['rel']
        print(f"  serial {row['serial']} L=N={row['L']}: relL2 Ex={rel['Ex']:.6g}, Ey={rel['Ey']:.6g}, Ez={rel['Ez']:.6g}")
    print(f'  convergence table: {conv_table}')
    if conv_plot:
        print(f'  convergence plot: {conv_plot}')
    return compare_rows, conv_rows, conv_plot, conv_table


def main(argv=None):
    parser = argparse.ArgumentParser(description='Compare MIE and GENOME plane-wave field computations.')
    parser.add_argument('--maxL', type=int, default=8)
    parser.add_argument('--maxN', type=int, default=8)
    parser.add_argument('--len', dest='len_', type=int, default=11)
    parser.add_argument('--radius', type=float, default=2e-6)
    parser.add_argument('--wavelength', type=float, default=633e-9)
    parser.add_argument('--permittivity', type=complex, default=2.25 + 0j)
    parser.add_argument('--bg', dest='bg_Nindx', type=float, default=1.0)
    parser.add_argument('--range-factor', type=float, default=2.0)
    parser.add_argument('--cutoffs', default=None, help='comma-separated L=N cutoffs, e.g. 2,4,6')
    parser.add_argument('--plot', action='store_true', help='request interactive display; PNGs are still saved')
    parser.add_argument('--no-save-plots', action='store_true')
    args = parser.parse_args(argv)
    return run_compare_pw(maxL=args.maxL, maxN=args.maxN, len_=args.len_,
                          radius=args.radius, wavelength=args.wavelength,
                          permittivity=args.permittivity, bg_Nindx=args.bg_Nindx,
                          range_factor=args.range_factor, cutoffs=args.cutoffs,
                          to_plot=args.plot, to_save=not args.no_save_plots)


if __name__ == '__main__':
    main()
