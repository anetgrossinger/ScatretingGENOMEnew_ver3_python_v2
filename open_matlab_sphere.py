#!/usr/bin/env python3
"""
Open a sphere saved in a MATLAB .mat file.

This works directly when the .mat file contains a MATLAB struct named `sphr`.
If the file contains a MATLAB class object (MCOS) named `sphr`, scipy cannot decode
its properties directly. In that case, convert it once in MATLAB with:

    load('old_file.mat');
    sphr = struct(sphr);
    save('new_file_as_struct.mat', 'sphr', '-v7');

Then run this script on new_file_as_struct.mat.

Usage:
    python open_matlab_sphere.py /path/to/sphere.mat
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.io import loadmat
from scipy.io.matlab import MatlabOpaque

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

try:
    from justSphereCode.SphereGeometry import SphereGeometry
except Exception:  # keep this script usable even outside the project
    SphereGeometry = SimpleNamespace


DEFAULT_FILE = (
    PROJECT_ROOT
    / "scripts/data/sphrs"
    / "sphr_GENOME_n=20_l=25_m=1_r2e-06_k9.92604e+06_eps2.25_bgEps1_grid100.mat"
)


def format_complex(value) -> str:
    """Format a scalar as <a>+i<b>."""
    z = complex(np.asarray(value).item())
    return f"{z.real:g}+i{z.imag:g}"


def format_value(value) -> str:
    """Human-readable scalar/array summary that preserves complex scalars."""
    arr = np.asarray(value)
    if arr.shape == ():
        return format_complex(arr.item()) if np.iscomplexobj(arr) else f"{arr.item():g}"
    if arr.size <= 20:
        if np.iscomplexobj(arr):
            return np.array2string(arr, formatter={"all": lambda x: format_complex(x)})
        return np.array2string(arr)
    return f"shape={arr.shape}, dtype={arr.dtype}"


def _is_mcos_object(mat: dict) -> bool:
    """Detect MATLAB class objects saved as MCOS/MatlabOpaque."""
    for value in mat.values():
        if isinstance(value, MatlabOpaque):
            return True
        arr = np.asarray(value)
        if arr.dtype.names and {"s0", "s1", "s2", "arr"}.issubset(arr.dtype.names):
            text = repr(value)
            if "MCOS" in text or "SphereGeometry" in text:
                return True
    return False


def _mat_struct_to_python(mat_struct, source_file: Path):
    """Convert scipy's MATLAB struct object to the project SphereGeometry class."""
    sphr = SphereGeometry()
    fields = getattr(mat_struct, "_fieldnames", None)
    if not fields:
        raise TypeError("The variable 'sphr' exists, but it is not a MATLAB struct.")

    for field in fields:
        setattr(sphr, field, getattr(mat_struct, field))

    for field in ("orders", "ordersN", "len"):
        if hasattr(sphr, field):
            setattr(sphr, field, int(np.asarray(getattr(sphr, field)).item()))

    sphr.fileName = str(source_file)
    return sphr


def open_sphere_mat(file_path: str | Path = DEFAULT_FILE):
    """Load sphere data from a MATLAB .mat file and return a Python object."""
    path = Path(file_path).expanduser().resolve()
    mat = loadmat(path, squeeze_me=True, struct_as_record=False)

    if "sphr" in mat:
        return _mat_struct_to_python(mat["sphr"], path)

    if _is_mcos_object(mat):
        raise RuntimeError(
            "This .mat file contains a MATLAB class object (MCOS) named 'sphr', "
            "not a plain MATLAB struct. scipy.io.loadmat can see the object header "
            "but cannot decode the SphereGeometry object properties.\n\n"
            "Convert it once in MATLAB, then open the converted file with this script:\n"
            f"    load('{path}');\n"
            "    sphr = struct(sphr);\n"
            "    save('sphere_as_struct.mat', 'sphr', '-v7');\n"
        )

    variables = [key for key in mat.keys() if not key.startswith("__")]
    raise KeyError(f"No variable named 'sphr' found in {path}. Variables: {variables}")


def print_sphere(sphr) -> None:
    """Print all fields found on the loaded sphere."""
    print("Loaded sphere")
    print("=============")
    print(f"fileName: {getattr(sphr, 'fileName', '(unknown)')}")

    fields = [key for key in vars(sphr).keys() if key != "fileName"]
    for field in fields:
        print(f"{field}: {format_value(getattr(sphr, field))}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Open a MATLAB-saved sphere .mat file.")
    parser.add_argument("file", nargs="?", default=str(DEFAULT_FILE), help="Path to the sphere .mat file")
    args = parser.parse_args()

    try:
        sphr = open_sphere_mat(args.file)
    except Exception as exc:
        print(f"Could not open sphere file:\n{exc}", file=sys.stderr)
        raise SystemExit(1)

    print_sphere(sphr)


if __name__ == "__main__":
    main()
