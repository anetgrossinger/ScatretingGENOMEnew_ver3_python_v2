"""Backward-compatible wrapper for Maxwell surface checks."""

from .maxwell_surface_check import (
    boundary_residual_vectors,
    check_mode_surface_residual,
    linearity_residual,
    residual_norms,
    surface_points,
)

__all__ = [
    "boundary_residual_vectors",
    "check_mode_surface_residual",
    "linearity_residual",
    "residual_norms",
    "surface_points",
]
