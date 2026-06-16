"""Multi-sphere GENOME hybridization helpers.

The production goal is the paper's cluster-mode equation

    s c = V diag(s_tilde) c

where V[b,nu; a,mu] = ∫_sphere_b conj(E_b,nu) · E_a,mu dV.

Important conventions implemented here:
- 3-D sphere modes are indexed by family, l, n, and m.  If a single m sector is
  requested, each family has max_l * max_n modes; with all m sectors it has
  sum_l (2*l+1) * max_n modes.
- GENOME/hybridization overlaps use the paper/MATLAB adjoint-field product.
- Field evaluators are reusable and shifted by the owning sphere center.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterable, Literal, Sequence

import numpy as np

from fields.savePlaneWaveData import (
    _cart2sph,
    _dfnl,
    _fnl,
    _my_sph2cart,
    _te_field,
    _tm_field,
    _xlm,
    _ylm,
)

ModeFamily = Literal["TE", "TM"]


@dataclass(frozen=True)
class SphereParticle:
    """One spherical constituent in a multi-sphere cluster."""

    center: np.ndarray
    sphr: object
    name: str = "sphere"

    def __post_init__(self):
        center = np.asarray(self.center, dtype=float).reshape(3)
        object.__setattr__(self, "center", center)

    @property
    def radius(self) -> float:
        return float(self.sphr.a)

    @property
    def eps_background(self) -> complex:
        return complex(self.sphr.ep)


@dataclass(frozen=True)
class ModeIndex:
    """Flat basis-mode entry used as the coefficient-vector index."""

    particle: int
    family: ModeFamily
    l: int
    m: int
    n: int
    spectral_value: complex


@dataclass(frozen=True)
class HybridizationResult:
    """Result of solving s c = V diag(s_tilde) c."""

    spectral_values: np.ndarray
    coefficients: np.ndarray
    operator: np.ndarray

    @property
    def eigenpermittivities(self) -> np.ndarray:
        """Cluster eigenpermittivities for eps_b=1 convention.

        For non-unit background, use spectral_to_eigenpermittivity(..., eps_b).
        """
        return spectral_to_eigenpermittivity(self.spectral_values, 1.0)


def eigenpermittivity_for_mode(sphr: object, family: ModeFamily, l: int, n: int) -> complex:
    """Return isolated-sphere eigenpermittivity for a 1-based mode index."""
    roots = sphr.Xnl_TE if family == "TE" else sphr.Xnl_TM
    return complex((roots[l - 1, n - 1] / (sphr.a * sphr.k)) ** 2)


def eigenpermittivity_to_spectral(eps_m: complex | np.ndarray, eps_b: complex) -> complex | np.ndarray:
    """Paper convention: s = eps_b / (eps_b - eps_m)."""
    return np.asarray(eps_b) / (np.asarray(eps_b) - np.asarray(eps_m))


def spectral_to_eigenpermittivity(s: complex | np.ndarray, eps_b: complex) -> complex | np.ndarray:
    """Inverse of eigenpermittivity_to_spectral: eps_m = eps_b * (1 - 1/s)."""
    return np.asarray(eps_b) * (1 - 1 / np.asarray(s))


def _m_values_for_l(l: int, m_values: Iterable[int] | str) -> list[int]:
    if m_values == "all":
        return list(range(-l, l + 1))
    vals = [int(m) for m in m_values]
    bad = [m for m in vals if abs(m) > l]
    if bad:
        raise ValueError(f"m values {bad} are invalid for l={l}")
    return vals


def build_mode_catalog(
    particles: Sequence[SphereParticle],
    max_l: int,
    max_n: int,
    families: Sequence[ModeFamily] = ("TE", "TM"),
    m_values: Iterable[int] | str = (0,),
) -> list[ModeIndex]:
    """Build a flat list of all requested basis modes.

    With one family and one m value, each particle contributes max_l * max_n
    entries, matching the l*n coefficient length expected for a single m sector.
    Use m_values="all" to include the full 3-D degeneracy explicitly.
    """
    catalog: list[ModeIndex] = []
    for pidx, particle in enumerate(particles):
        for l in range(1, int(max_l) + 1):
            for n in range(1, int(max_n) + 1):
                for m in _m_values_for_l(l, m_values):
                    for family in families:
                        eps_m = eigenpermittivity_for_mode(particle.sphr, family, l, n)
                        s_tilde = eigenpermittivity_to_spectral(eps_m, particle.sphr.ep)
                        catalog.append(ModeIndex(pidx, family, l, m, n, complex(s_tilde)))
    return catalog


def local_spherical_grid(points: np.ndarray, center: np.ndarray):
    """Return r, theta, phi for global Cartesian points relative to center."""
    pts = np.asarray(points, dtype=float)
    rel = pts - np.asarray(center, dtype=float).reshape(3)
    phi, elev, r = _cart2sph(rel[..., 0], rel[..., 1], rel[..., 2])
    theta = np.pi / 2 - elev
    return r, theta, phi


def evaluate_mode_cartesian(points: np.ndarray, particle: SphereParticle, mode: ModeIndex) -> np.ndarray:
    """Evaluate one isolated-sphere mode at global Cartesian points.

    Returns an array with shape points.shape[:-1] + (3,), containing Ex,Ey,Ez.
    """
    r, theta, phi = local_spherical_grid(points, particle.center)
    ext = r >= particle.radius
    with np.errstate(divide="ignore", invalid="ignore"):
        if mode.family == "TE":
            Er, Eth, Ephi = _te_field(r, theta, phi, particle.sphr, mode.n, mode.l, mode.m, ext)
        else:
            Er, Eth, Ephi = _tm_field(r, theta, phi, particle.sphr, mode.n, mode.l, mode.m, ext)
        Ex, Ey, Ez = _my_sph2cart(Er, Eth, Ephi, theta, phi)
    field = np.stack([Ex, Ey, Ez], axis=-1)
    return np.nan_to_num(field, nan=0.0, posinf=0.0, neginf=0.0)


def _te_field_adjoint(r, theta, phi, sphr, n, l, m, ext):
    """Adjoint TE field: conjugate angular functions, keep radial part unchanged."""
    R = np.zeros_like(r, dtype=complex)
    if l < abs(m):
        return R, R.copy(), R.copy()
    xlm_th, xlm_phi = _xlm(theta, phi, l, m)
    fnl = _fnl(r, sphr, n, l, "E", ext)
    return R, np.conj(xlm_th) * fnl, np.conj(xlm_phi) * fnl


def _tm_field_adjoint(r, theta, phi, sphr, n, l, m, ext):
    """Adjoint TM field matching the MATLAB TMFieldNewAdj angular convention."""
    if l < abs(m):
        z = np.zeros_like(r, dtype=complex)
        return z, z.copy(), z.copy()
    xnl = sphr.Xnl_TM[l - 1, n - 1]
    rho = xnl / sphr.a * r * (~ext) + np.sqrt(sphr.ep) * r * sphr.k * ext
    xlm_th, xlm_phi = _xlm(theta, phi, l, m)
    ylm = _ylm(l, m, theta, phi)
    coeff = (sphr.k * sphr.a / xnl) * (~ext) + (1 / np.sqrt(sphr.ep)) * ext
    with np.errstate(divide="ignore", invalid="ignore"):
        fnl_div_r = _fnl(r, sphr, n, l, "M", ext) / rho
    fnl_div_r = np.nan_to_num(fnl_div_r, nan=0.0, posinf=0.0, neginf=0.0)
    dfnl = _dfnl(r, sphr, n, l, "M", ext)
    R = -coeff * np.sqrt(l * (l + 1)) * fnl_div_r * np.conj(ylm)
    Th = coeff * 1j * np.conj(xlm_phi) * (fnl_div_r + dfnl)
    Phi = -coeff * 1j * np.conj(xlm_th) * (fnl_div_r + dfnl)
    return R, Th, Phi


def evaluate_mode_cartesian_adjoint(points: np.ndarray, particle: SphereParticle, mode: ModeIndex) -> np.ndarray:
    """Evaluate the adjoint of one isolated-sphere mode.

    The radial/eigenpermittivity-dependent part is not complex-conjugated.  For
    the spherical-harmonic basis, the adjoint field conjugates the angular
    functions, matching the original MATLAB TEFieldNewAdj/TMFieldNewAdj helpers.
    This is different from both a full complex conjugate and a plain copy of the
    field.
    """
    r, theta, phi = local_spherical_grid(points, particle.center)
    ext = r >= particle.radius
    with np.errstate(divide="ignore", invalid="ignore"):
        if mode.family == "TE":
            Er, Eth, Ephi = _te_field_adjoint(r, theta, phi, particle.sphr, mode.n, mode.l, mode.m, ext)
        else:
            Er, Eth, Ephi = _tm_field_adjoint(r, theta, phi, particle.sphr, mode.n, mode.l, mode.m, ext)
        Ex, Ey, Ez = _my_sph2cart(Er, Eth, Ephi, theta, phi)
    field = np.stack([Ex, Ey, Ez], axis=-1)
    return np.nan_to_num(field, nan=0.0, posinf=0.0, neginf=0.0)


def integration_grid_for_sphere(
    particle: SphereParticle,
    samples_per_axis: int = 7,
    shrink: float = 0.98,
) -> tuple[np.ndarray, np.ndarray]:
    """Simple Cartesian quadrature points inside one sphere.

    Returns (points, weights). This is intentionally simple and deterministic;
    higher-quality quadrature can replace it later without changing callers.
    """
    a = particle.radius * float(shrink)
    grid = np.linspace(-a, a, int(samples_per_axis))
    dx = grid[1] - grid[0] if len(grid) > 1 else 2 * a
    X, Y, Z = np.meshgrid(grid, grid, grid, indexing="ij")
    rel = np.stack([X, Y, Z], axis=-1).reshape(-1, 3)
    mask = np.linalg.norm(rel, axis=1) <= a
    points = rel[mask] + particle.center
    weights = np.full(points.shape[0], dx**3, dtype=float)
    return points, weights


def bra_ket_overlap(bra_field: np.ndarray, ket_field: np.ndarray, weights: np.ndarray | float = 1.0) -> complex:
    """Compute ∫ bra_adjoint · ket dV for arrays ending in component axis 3.

    The caller must pass the appropriate adjoint field as ``bra_field``.  For
    GENOME spherical modes this is the TEFieldNewAdj/TMFieldNewAdj field: the
    angular functions are conjugated while the radial part is left unchanged.
    This helper intentionally does not call np.conj() again.
    """
    bra = np.asarray(bra_field, dtype=complex)
    ket = np.asarray(ket_field, dtype=complex)
    if bra.shape != ket.shape:
        raise ValueError(f"bra and ket shapes differ: {bra.shape} vs {ket.shape}")
    if bra.shape[-1] != 3:
        raise ValueError("field arrays must have final Cartesian component axis of length 3")
    density = np.sum(bra * ket, axis=-1)
    weighted = density * weights
    # Spherical-coordinate mode evaluation can produce NaN/inf at coordinate
    # singularities (center/axes).  These points are not physical quadrature
    # contributions, so ignore them in numerical overlaps rather than letting a
    # single singular sample contaminate the matrix.
    finite = np.isfinite(weighted)
    if not np.any(finite):
        return 0.0 + 0.0j
    return complex(np.sum(weighted[finite]))


def build_overlap_matrix(
    particles: Sequence[SphereParticle],
    catalog: Sequence[ModeIndex],
    samples_per_axis: int = 7,
    evaluator: Callable[[np.ndarray, SphereParticle, ModeIndex], np.ndarray] = evaluate_mode_cartesian,
    adjoint_evaluator: Callable[[np.ndarray, SphereParticle, ModeIndex], np.ndarray] = evaluate_mode_cartesian_adjoint,
) -> np.ndarray:
    """Build V[b,nu; a,mu] = ∫_sphere_b E_adj_b,nu·E_a,mu dV."""
    size = len(catalog)
    V = np.zeros((size, size), dtype=complex)
    # Rows choose the bra/target sphere b and mode nu, so integrate over sphere b.
    grids: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    for row, bra_mode in enumerate(catalog):
        b = bra_mode.particle
        if b not in grids:
            grids[b] = integration_grid_for_sphere(particles[b], samples_per_axis=samples_per_axis)
        points, weights = grids[b]
        bra_field = adjoint_evaluator(points, particles[b], bra_mode)
        for col, ket_mode in enumerate(catalog):
            ket_field = evaluator(points, particles[ket_mode.particle], ket_mode)
            V[row, col] = bra_ket_overlap(bra_field, ket_field, weights)
    return V


def solve_hybridization(overlap: np.ndarray, modes: Sequence[ModeIndex]) -> HybridizationResult:
    """Solve the paper eigenproblem s c = V diag(s_tilde) c."""
    V = np.asarray(overlap, dtype=complex)
    s_tilde = np.array([m.spectral_value for m in modes], dtype=complex)
    operator = V @ np.diag(s_tilde)
    spectral_values, coefficients = np.linalg.eig(operator)
    order = np.lexsort((np.imag(spectral_values), np.real(spectral_values)))
    spectral_values = spectral_values[order]
    coefficients = coefficients[:, order]
    # Normalize each coefficient column so the reconstructed hybrid mode obeys
    # the paper's Eq. 8 normalization, ∫ E_mu^† Θ E_mu dV = 1.
    #
    # With E_mu = sum_i c_i (s_i/s_mu) E_i and
    # V_ij = ∫_{particle i} E_i^† E_j dV, the eigenproblem
    #     s_mu c = V diag(s_i) c
    # gives the hybrid-mode norm
    #     <E_mu^†|E_mu> = (c^T diag(s_i) c) / s_mu.
    # A simple Euclidean norm or c^T c normalization leaves near-zero-s_mu
    # numerical modes enormously mis-scaled; those modes were the source of the
    # 1e8+ scattered fields when increasing l/n.
    hybrid_norms = np.sum(coefficients * (s_tilde[:, np.newaxis] * coefficients), axis=0) / spectral_values
    safe = np.isfinite(hybrid_norms) & (np.abs(hybrid_norms) >= 1e-30)
    euclidean_norms = np.linalg.norm(coefficients, axis=0)
    euclidean_norms = np.where(euclidean_norms < 1e-15, 1.0, euclidean_norms)
    scale = np.where(safe, np.sqrt(hybrid_norms), euclidean_norms)
    coefficients = coefficients / scale
    return HybridizationResult(spectral_values=spectral_values, coefficients=coefficients, operator=operator)


def reconstruct_hybrid_mode(
    points: np.ndarray,
    particles: Sequence[SphereParticle],
    catalog: Sequence[ModeIndex],
    result: HybridizationResult,
    hybrid_index: int,
    evaluator: Callable[[np.ndarray, SphereParticle, ModeIndex], np.ndarray] = evaluate_mode_cartesian,
) -> np.ndarray:
    """Reconstruct one hybrid field using Eq. 11: sum c*s_tilde*E_tilde/s."""
    s_m = result.spectral_values[hybrid_index]
    field = np.zeros(np.asarray(points).shape[:-1] + (3,), dtype=complex)
    if abs(s_m) < 1e-15:
        return field
    for basis_index, mode in enumerate(catalog):
        coeff = result.coefficients[basis_index, hybrid_index] * mode.spectral_value / s_m
        field += coeff * evaluator(points, particles[mode.particle], mode)
    return field


def reconstruct_hybrid_modes(
    points: np.ndarray,
    particles: Sequence[SphereParticle],
    catalog: Sequence[ModeIndex],
    result: HybridizationResult,
    evaluator: Callable[[np.ndarray, SphereParticle, ModeIndex], np.ndarray] = evaluate_mode_cartesian,
) -> list[np.ndarray]:
    """Reconstruct all hybrid fields on the requested points/grid.

    This vectorized path evaluates each isolated basis mode only once on the
    requested points, then forms all hybrid-mode linear combinations with one
    dense matrix multiply.  It is equivalent to calling reconstruct_hybrid_mode()
    for every hybrid index, but avoids re-evaluating every basis mode once per
    hybrid mode.
    """
    pts = np.asarray(points, dtype=float)
    out_shape = pts.shape[:-1] + (3,)
    n_hybrid = len(result.spectral_values)
    if n_hybrid == 0:
        return []

    basis_fields = np.empty((len(catalog),) + out_shape, dtype=complex)
    for basis_index, mode in enumerate(catalog):
        basis_fields[basis_index] = evaluator(pts, particles[mode.particle], mode)

    s_tilde = np.array([mode.spectral_value for mode in catalog], dtype=complex)
    s_hybrid = np.asarray(result.spectral_values, dtype=complex)
    coeffs = np.zeros((n_hybrid, len(catalog)), dtype=complex)
    nonzero = np.abs(s_hybrid) >= 1e-15
    coeffs[nonzero, :] = (
        result.coefficients[:, nonzero].T
        * s_tilde[np.newaxis, :]
        / s_hybrid[nonzero, np.newaxis]
    )

    flat_basis = basis_fields.reshape(len(catalog), -1)
    flat_hybrid = coeffs @ flat_basis
    hybrid_fields = flat_hybrid.reshape((n_hybrid,) + out_shape)
    return [hybrid_fields[i] for i in range(n_hybrid)]


def driven_field_from_hybrid_modes(
    incident_field: np.ndarray,
    hybrid_fields: Sequence[np.ndarray],
    spectral_values: Sequence[complex],
    material_spectral_value: complex,
    excitation: Sequence[complex] | None = None,
) -> np.ndarray:
    """Assemble a driven field from precomputed hybrid fields.

    This follows the MATLAB prototype's modal factor smu/(s-smu), with an
    optional excitation/projection coefficient per hybrid mode.  The exact
    source projection should be refined against the one-sphere plane-wave code
    for high-accuracy production runs.
    """
    total = np.array(incident_field, dtype=complex, copy=True)
    if excitation is None:
        excitation = np.ones(len(hybrid_fields), dtype=complex)
    for E_m, s_m, q_m in zip(hybrid_fields, spectral_values, excitation):
        denom = material_spectral_value - s_m
        if abs(denom) < 1e-15:
            continue
        total += q_m * s_m / denom * E_m
    return total
