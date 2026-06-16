#!/usr/bin/env python3
"""
Compare Xnl_TE and Xnl_TM values in two saved sphere .mat files.

For each matrix, this script prints every value that appears in one file but not
in the other file. A value is considered equal when BOTH conditions hold:

    abs(real(value1) - real(value2)) < tol
    abs(imag(value1) - imag(value2)) < tol

Rows and columns are printed as 1-based indexes, matching MATLAB indexing.

Usage:
    python compare_sphrs.py
    python compare_sphrs.py file1.mat file2.mat
    python compare_sphrs.py file1.mat file2.mat --tol 1e-5

Default files are the grid50 and grid100 sphere files in scripts/data/sphrs.

Important: scipy can read MATLAB structs, but not MATLAB MCOS class objects. If a
file was saved from MATLAB as a SphereGeometry class object, convert it once in
MATLAB first:

    load('old_file.mat');
    sphr = struct(sphr);
    save('new_file_as_struct.mat', 'sphr', '-v7');
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.io.matlab import MatlabOpaque

PROJECT_ROOT = Path(__file__).resolve().parent
SPHRS_DIR = PROJECT_ROOT / "scripts" / "data" / "sphrs"

DEFAULT_FILE1 = SPHRS_DIR / "sphr_GENOME_n=20_l=25_m=1_r2e-06_k9.92604e+06_eps2.25_bgEps1_grid50.mat"
DEFAULT_FILE2 = SPHRS_DIR / "sphr_GENOME_n=20_l=25_m=1_r2e-06_k9.92604e+06_eps2.25_bgEps1_grid100.mat"
FIELDS_TO_COMPARE = ("Xnl_TE", "Xnl_TM")


def format_complex(value: complex) -> str:
    """Format a complex scalar as <a>+i<b>."""
    z = complex(value)
    return f"{z.real:.12g}+i{z.imag:.12g}"


def resolve_path(path: str | Path) -> Path:
    """Resolve relative paths from the project root."""
    path = Path(path).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def is_mcos_file(mat: dict) -> bool:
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


def load_sphere_struct(path: str | Path):
    """Load the MATLAB variable `sphr` from a .mat file."""
    path = resolve_path(path)
    mat = loadmat(path, squeeze_me=True, struct_as_record=False, verify_compressed_data_integrity=False)

    if "sphr" in mat:
        return mat["sphr"], path

    if is_mcos_file(mat):
        raise RuntimeError(
            f"{path}\n"
            "This file contains a MATLAB class object (MCOS) instead of a plain struct.\n"
            "scipy.io.loadmat cannot decode the SphereGeometry object fields directly.\n"
            "Convert it once in MATLAB, then compare the converted file:\n\n"
            f"    load('{path}');\n"
            "    sphr = struct(sphr);\n"
            "    save('sphere_as_struct.mat', 'sphr', '-v7');\n"
        )

    variables = [key for key in mat if not key.startswith("__")]
    raise KeyError(f"No variable named 'sphr' found in {path}. Variables: {variables}")


def get_matrix(sphr, field: str, path: Path) -> np.ndarray:
    """Return one complex-valued matrix from the sphere struct."""
    if not hasattr(sphr, field):
        raise AttributeError(f"{path} does not contain sphr.{field}")
    arr = np.asarray(getattr(sphr, field), dtype=complex)
    if arr.ndim == 0:
        arr = arr.reshape(1, 1)
    elif arr.ndim == 1:
        arr = arr.reshape(1, -1)
    return arr


def equal_complex(a: complex, b: complex, tol: float) -> bool:
    """True when real and imaginary parts are independently within tolerance."""
    return abs(a.real - b.real) < tol and abs(a.imag - b.imag) < tol


def value_exists(value: complex, candidates: np.ndarray, tol: float) -> bool:
    """Return True if value appears anywhere in candidates within tolerance."""
    flat = candidates.ravel()
    return bool(np.any((np.abs(flat.real - value.real) < tol) & (np.abs(flat.imag - value.imag) < tol)))


def values_only_in(source: np.ndarray, other: np.ndarray, tol: float):
    """Yield 1-based row/col/value entries from source that do not appear in other."""
    for row in range(source.shape[0]):
        for col in range(source.shape[1]):
            value = complex(source[row, col])
            if not value_exists(value, other, tol):
                yield row + 1, col + 1, value


def print_only_values(label: str, entries: list[tuple[int, int, complex]]) -> None:
    """Print missing/extra values for one side of the comparison."""
    print(label)
    print("-" * len(label))
    if not entries:
        print("none")
        return
    for row, col, value in entries:
        print(f"row={row}, col={col}, value={format_complex(value)}")


def compare_field(field: str, arr1: np.ndarray, arr2: np.ndarray, file1: Path, file2: Path, tol: float) -> None:
    """Compare one matrix field and print values unique to each file."""
    only1 = list(values_only_in(arr1, arr2, tol))
    only2 = list(values_only_in(arr2, arr1, tol))

    print()
    print(f"=== {field} ===")
    print(f"{file1.name}: shape={arr1.shape}")
    print(f"{file2.name}: shape={arr2.shape}")
    print(f"tolerance: real diff < {tol:g} and imag diff < {tol:g}")
    print(f"count only in file 1: {len(only1)}")
    print(f"count only in file 2: {len(only2)}")
    print()
    print_only_values(f"Only in file 1 ({file1.name})", only1)
    print()
    print_only_values(f"Only in file 2 ({file2.name})", only2)


def compare_spheres(file1: str | Path, file2: str | Path, tol: float) -> None:
    """Load two sphere files and compare Xnl_TE/Xnl_TM."""
    sphr1, path1 = load_sphere_struct(file1)
    sphr2, path2 = load_sphere_struct(file2)

    print(f"File 1: {path1}")
    print(f"File 2: {path2}")

    for field in FIELDS_TO_COMPARE:
        arr1 = get_matrix(sphr1, field, path1)
        arr2 = get_matrix(sphr2, field, path2)
        compare_field(field, arr1, arr2, path1, path2, tol)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare Xnl_TE and Xnl_TM in two sphere .mat files.")
    parser.add_argument("file1", nargs="?", default=str(DEFAULT_FILE1), help="First sphere .mat file")
    parser.add_argument("file2", nargs="?", default=str(DEFAULT_FILE2), help="Second sphere .mat file")
    parser.add_argument("--tol", type=float, default=1e-5, help="Real/imag equality tolerance")
    args = parser.parse_args()

    try:
        compare_spheres(args.file1, args.file2, args.tol)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
