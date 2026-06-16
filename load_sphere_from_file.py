#!/usr/bin/env python3
"""
Load a saved sphere (.mat) file into the Python SphereGeometry class.

Usage:
    python load_sphere_from_file.py
    python load_sphere_from_file.py scripts/data/sphrs/<file>.mat

If no file is given, the newest .mat file in scripts/data/sphrs is loaded.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from scipy.io import loadmat

PROJECT_ROOT = Path(__file__).resolve().parent
SPHRS_DIR = PROJECT_ROOT / "scripts" / "data" / "sphrs"
sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.SphereGeometry import SphereGeometry  # noqa: E402


SPHERE_FIELDS = (
    "k",
    "a",
    "ep",
    "epi",
    "mu",
    "mui",
    "orders",
    "ordersN",
    "len",
    "Xnl_TE",
    "Xnl_TM",
    "AmE",
    "BmE",
    "AmH",
    "BmH",
)


def format_complex(value) -> str:
    """Format a scalar as <a>+i<b>."""
    z = complex(np.asarray(value).item())
    return f"{z.real:g}+i{z.imag:g}"


def format_value(value) -> str:
    """Compact display for scalars/arrays, preserving complex values."""
    arr = np.asarray(value)
    if arr.shape == ():
        return format_complex(arr.item()) if np.iscomplexobj(arr) else f"{arr.item():g}"
    return f"shape={arr.shape}, dtype={arr.dtype}"


def newest_mat_file(directory: Path = SPHRS_DIR) -> Path:
    """Return the newest .mat file from the sphere data directory."""
    files = sorted(directory.glob("*.mat"), key=lambda path: path.stat().st_mtime, reverse=True)
    if not files:
        raise FileNotFoundError(f"No .mat files found in {directory}")
    return files[0]


def mat_struct_to_sphere(mat_struct, source_file: Path | None = None) -> SphereGeometry:
    """Convert scipy.io.loadmat's sphr MATLAB struct into SphereGeometry."""
    sphr = SphereGeometry()
    field_names = getattr(mat_struct, "_fieldnames", SPHERE_FIELDS)

    for field in field_names:
        if hasattr(mat_struct, field):
            setattr(sphr, field, getattr(mat_struct, field))

    # Normalize integer metadata that scipy may load as NumPy scalars.
    for field in ("orders", "ordersN", "len"):
        if getattr(sphr, field, None) is not None:
            setattr(sphr, field, int(np.asarray(getattr(sphr, field)).item()))

    if source_file is not None:
        sphr.fileName = str(source_file)

    return sphr


def load_sphere_from_file(file_path: str | Path | None = None) -> SphereGeometry:
    """Open a .mat file and return a populated SphereGeometry object."""
    path = Path(file_path) if file_path is not None else newest_mat_file()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    path = path.resolve()

    mat = loadmat(path, squeeze_me=True, struct_as_record=False)
    if "sphr" not in mat:
        raise KeyError(f"{path} does not contain a variable named 'sphr'")

    return mat_struct_to_sphere(mat["sphr"], path)


def print_summary(sphr: SphereGeometry) -> None:
    """Print a short summary of the loaded sphere."""
    print(f"Loaded sphere from: {getattr(sphr, 'fileName', '(unknown)')}")
    for field in SPHERE_FIELDS:
        value = getattr(sphr, field, None)
        if value is not None:
            print(f"{field}: {format_value(value)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Load a saved sphere .mat file into SphereGeometry.")
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a .mat file. If omitted, loads newest file in scripts/data/sphrs.",
    )
    args = parser.parse_args()

    sphr = load_sphere_from_file(args.file)
    print_summary(sphr)


if __name__ == "__main__":
    main()
