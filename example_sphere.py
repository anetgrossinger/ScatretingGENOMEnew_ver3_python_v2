#!/usr/bin/env python3
"""
Example: create a GENOME sphere and inspect its eigenvalues.

Run from the project root:
    python example_sphere.py
"""

import sys
import os
from pathlib import Path
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

# saveSphr writes to ../scripts/data/sphrs/ relative to justSphereCode/
os.chdir(PROJECT_ROOT / "justSphereCode")

from justSphereCode import saveSphr


def format_complex(value):
    """Format a scalar exactly as <real>+<imag>i."""
    z = complex(np.asarray(value).item())
    if z.imag < 0:
        return f"{z.real:g}-{abs(z.imag):g}i"
    return f"{z.real:g}+{z.imag:g}i"


def format_complex_array(values):
    """Format every number in a NumPy array as <real>+i<imag>."""
    values = np.asarray(values)
    return np.array2string(
        values,
        formatter={"all": lambda value: format_complex(value)},
    )

# --- sphere parameters ---
l        = 10   # max angular order
n        = 15      # max radial order
a        = 12e-6    # sphere radius (m)
k        = np.pi*2/633*1e9     # wave number (m^-1),  ka = 10
Nindx    = np.sqrt(0.18 + 3.43j)     # refractive index of sphere  (epi = 2.25)
Nindx_bg = 1.33    # refractive index of background (air)
len_     = 50     # grid resolution

print(
    "Creating sphere: "
    f"l={format_complex(l)}, n={format_complex(n)}, "
    f"a={format_complex(a)} m, "
    f"k={format_complex(k)} m⁻¹, "
    f"ka={format_complex(k * a)}"
)
print(
    f"  Nindx={format_complex(Nindx)}, "
    f"Nindx_bg={format_complex(Nindx_bg)}, "
    f"epi={format_complex(Nindx**2)}, "
    f"ep={format_complex(Nindx_bg**2)}"
)
print()

sphr = saveSphr(l, n, a, k, Nindx, Nindx_bg, len_, 'GEN')

print("Sphere created and saved.")
print()
print(f"TE eigenvalues  Xnl_TE[l={format_complex(1)}, :] (first angular order, all radial):")
print(format_complex_array(sphr.Xnl_TE[0, :]))
print()
print(f"TM eigenvalues  Xnl_TM[l={format_complex(1)}, :] (first angular order, all radial):")
print(format_complex_array(sphr.Xnl_TM[0, :]))
print()
print(f"TE normalisation AmE[l={format_complex(1)}, :]:")
print(format_complex_array(sphr.AmE[0, :]))
print()
print(f"TM normalisation AmH[l={format_complex(1)}, :]:")
print(format_complex_array(sphr.AmH[0, :]))
