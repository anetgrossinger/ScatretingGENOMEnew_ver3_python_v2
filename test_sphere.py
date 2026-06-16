#!/usr/bin/env python3
"""
Test script: load a saved sphere .mat file and print its contents.

Usage:
    python test_sphere.py
    python test_sphere.py scripts/data/sphrs/<sphere-file>.mat

If no file is provided, the newest .mat file in scripts/data/sphrs is loaded.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from load_sphere_from_file import load_sphere_from_file


SPHERE_FIELDS = (
    "fileName",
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


def format_array(values) -> str:
    """Format arrays so every complex number appears as <a>+i<b>."""
    arr = np.asarray(values)
    if arr.shape == ():
        if np.iscomplexobj(arr):
            return format_complex(arr.item())
        return f"{arr.item():g}"

    if np.iscomplexobj(arr):
        return np.array2string(arr, formatter={"all": lambda value: format_complex(value)})
    return np.array2string(arr)


def print_sphere(sphr) -> None:
    """Print all known fields of a SphereGeometry object."""
    print("SphereGeometry")
    print("==============")

    for field in SPHERE_FIELDS:
        if hasattr(sphr, field):
            value = getattr(sphr, field)
            print(f"{field}:")
            print(format_array(value) if field != "fileName" else value)
            print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Load a sphere .mat file and print it.")
    parser.add_argument(
        "file",
        nargs="?",
        help="Sphere .mat file to load. If omitted, loads newest file in scripts/data/sphrs.",
    )
    args = parser.parse_args()

    sphr = load_sphere_from_file(Path(args.file) if args.file else None)
    print_sphere(sphr)


if __name__ == "__main__":
    main()
