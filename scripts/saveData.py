"""Entry point for saving scattering data.

This replaces the broken SMOP translation for the PW path with an idiomatic
NumPy/SciPy implementation while preserving the MATLAB saveData.m flow for the
parameters used by example_PW.py.
"""
from pathlib import Path
import sys
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.saveSphr import saveSphr
from fields.savePlaneWaveData import savePlaneWaveData


def _scalar_complex(value):
    arr = np.asarray(value)
    if arr.shape == ():
        return arr.item()
    if arr.size == 1:
        return arr.reshape(()).item()
    return arr.astype(complex)


def saveData(len_, flag, toCreateSphr=False, accL=None, accN=None, lambda_=None,
             permittivity=None, radius=None, range_=None, bg_Nindx=1.0,
             maxL=None, maxN=None):
    """Save data for the requested flag.

    Supported here: flag='PW' electric-field GENOME plane-wave data.
    Parameters mirror MATLAB scripts/saveData.m.  maxL/maxN are optional Python
    extensions; when omitted, they follow accL/accN so the function can load or
    create the exact sphere file used by the example.
    """
    flag = str(flag)
    field = 'E'
    saveMode = 2
    noAdditions = False
    serialNum = 1

    if lambda_ is None or np.asarray(lambda_).size == 0:
        k = 2*np.pi/563.6/10**-9
        Nindx = 1.5
    else:
        k = 2*np.pi/_scalar_complex(lambda_)
        Nindx = np.sqrt(_scalar_complex(permittivity))

    a = 2.5e-8 if radius is None else _scalar_complex(radius)
    if accL is None:
        accL = 25
    if accN is None:
        accN = 15
    accL = int(accL)
    accN = int(accN)
    maxL = accL if maxL is None else int(maxL)
    maxN = accN if maxN is None else int(maxN)

    if range_ is None:
        range_ = np.array([-2*np.real(a), 2*np.real(a)], dtype=float)
    else:
        range_ = np.asarray(range_, dtype=float).ravel()
    BG_Nindx = _scalar_complex(bg_Nindx)
    dD = np.array([1, 0, 0], dtype=complex)
    jones = 0

    print('Parameters:')
    print(f'toCreateSphr: {bool(toCreateSphr)}')
    print(f'saveMode: {saveMode}')
    print(f'lambda: {lambda_}')
    print(f'permittivity: {permittivity}')
    print(f'k: {k}')
    print(f'Nindx: {Nindx}')
    print(f'a (radius): {a}')
    print(f'BG_Nindx: {BG_Nindx}')
    print(f'maxL: {maxL}')
    print(f'maxN: {maxN}')
    print(f'accL: {accL}')
    print(f'accN: {accN}')
    print(f'range: {range_}')
    print(f'len: {len_}')
    print(f'flag: {flag}')
    print(f'field: {field}')
    print(f'serialNum: {serialNum}')

    if toCreateSphr:
        if flag == 'MIEPW':
            saveSphr(maxL, maxN, a, k, Nindx, BG_Nindx, len_, 'MIEPW')
        elif flag == 'MIEPS':
            saveSphr(maxL, maxN, a, k, Nindx, BG_Nindx, len_, 'MIEPSIn')
        else:
            saveSphr(maxL, maxN, a, k, Nindx, BG_Nindx, len_, 'GEN')

    if flag == 'PW':
        if field == 'E':
            savePlaneWaveData(maxN, accN, maxL, accL, a, k, BG_Nindx, Nindx,
                              len_, range_, saveMode, jones, dD, serialNum,
                              noAdditions)
        else:
            raise NotImplementedError('PW magnetic-field path is not implemented in the Python port yet')
    else:
        raise NotImplementedError(f"saveData Python port currently supports flag='PW', got {flag!r}")

    return None
