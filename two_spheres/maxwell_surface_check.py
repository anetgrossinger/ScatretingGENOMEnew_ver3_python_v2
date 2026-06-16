"""Maxwell surface/boundary checks for multi-sphere mode contributions.

The checks are intentionally linear: residual vectors for a sum of modes are the
same sum of the residual vectors from each mode.  This lets us test every added
component independently and then combine them.
"""
from __future__ import annotations

from typing import Mapping, Sequence

import numpy as np

from .hybridization import ModeIndex, SphereParticle, evaluate_mode_cartesian


def surface_points(particle: SphereParticle, n_theta: int = 9, n_phi: int = 17, radius_offset: float = 0.0):
    """Return points and outward normals on/near a sphere surface."""
    theta = np.linspace(1e-6, np.pi - 1e-6, int(n_theta))
    phi = np.linspace(0.0, 2 * np.pi, int(n_phi), endpoint=False)
    th, ph = np.meshgrid(theta, phi, indexing="ij")
    normals = np.stack([
        np.sin(th) * np.cos(ph),
        np.sin(th) * np.sin(ph),
        np.cos(th),
    ], axis=-1)
    points = particle.center + (particle.radius + radius_offset) * normals
    return points.reshape(-1, 3), normals.reshape(-1, 3)


def boundary_residual_vectors(
    E_in: np.ndarray,
    E_out: np.ndarray,
    normal: np.ndarray,
    eps_in: complex,
    eps_out: complex,
) -> dict[str, np.ndarray]:
    """Return vector/scalar residuals for tangential E and normal D continuity."""
    E_in = np.asarray(E_in, dtype=complex)
    E_out = np.asarray(E_out, dtype=complex)
    n = np.asarray(normal, dtype=float)
    n = n / np.linalg.norm(n, axis=-1, keepdims=True)
    dE = E_out - E_in
    dE_normal = np.sum(dE * n, axis=-1, keepdims=True) * n
    tangential = dE - dE_normal
    normal_D = eps_out * np.sum(E_out * n, axis=-1) - eps_in * np.sum(E_in * n, axis=-1)
    return {"E_tangential": tangential, "D_normal": normal_D}


def residual_norms(residual: Mapping[str, np.ndarray]) -> dict[str, float]:
    """Compact L2/max norms for residual dictionaries."""
    return {
        "E_tangential_l2": float(np.linalg.norm(residual["E_tangential"])),
        "E_tangential_max": float(np.max(np.abs(residual["E_tangential"]))),
        "D_normal_l2": float(np.linalg.norm(residual["D_normal"])),
        "D_normal_max": float(np.max(np.abs(residual["D_normal"]))),
    }


def linearity_residual(residuals: Sequence[Mapping[str, np.ndarray]], coefficients: Sequence[complex] | None = None):
    """Combine residual dictionaries linearly with complex coefficients."""
    if not residuals:
        raise ValueError("at least one residual is required")
    if coefficients is None:
        coefficients = np.ones(len(residuals), dtype=complex)
    coeffs = np.asarray(coefficients, dtype=complex)
    if coeffs.size != len(residuals):
        raise ValueError("number of coefficients must match number of residuals")
    keys = residuals[0].keys()
    return {key: sum(c * np.asarray(r[key], dtype=complex) for c, r in zip(coeffs, residuals)) for key in keys}


def check_mode_surface_residual(
    particle: SphereParticle,
    mode: ModeIndex,
    n_theta: int = 9,
    n_phi: int = 17,
    delta: float = 1e-6,
):
    """Evaluate one mode just inside/outside its sphere and check boundaries.

    This is designed as a smoke/diagnostic check, not a high-order convergence
    proof.  Because Maxwell boundary conditions are linear, callers can run it
    per component/mode and combine residuals with `linearity_residual`.
    """
    _, normals = surface_points(particle, n_theta=n_theta, n_phi=n_phi, radius_offset=0.0)
    pts_in = particle.center + particle.radius * (1 - delta) * normals
    pts_out = particle.center + particle.radius * (1 + delta) * normals
    E_in = evaluate_mode_cartesian(pts_in, particle, mode)
    E_out = evaluate_mode_cartesian(pts_out, particle, mode)
    residual = boundary_residual_vectors(E_in, E_out, normals, particle.sphr.epi, particle.sphr.ep)
    return {"residual": residual, "norms": residual_norms(residual), "points": pts_out, "normals": normals}
