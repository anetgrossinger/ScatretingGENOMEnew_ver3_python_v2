"""Example: two-sphere GENOME hybridization for plane-wave-like excitation.

This is an early, lightweight workflow for the hybridization method:

1. Build the isolated sphere eigenpermittivities from
       X_nl = a*k*sqrt(epsilon_nl)
   i.e.
       epsilon_nl = (X_nl/(a*k))**2
       s_nl = eps_b/(eps_b - epsilon_nl)

2. Build the two-sphere overlap matrix using bra/ket products with conjugation.

3. Solve
       smu c = V diag(s_nl) c

4. Reconstruct hybrid fields and project a simple incident plane wave onto them.

5. Run sanity checks, including Maxwell surface residual checks per mode.

The two sphere centers requested by the user are:
    ( 1,  1,  1) * 1e-6
    (-1, -1, -1) * 1e-6
"""
from __future__ import annotations

from pathlib import Path
import sys

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.saveSphr import saveSphr
from two_spheres.hybridization import (
    SphereParticle,
    bra_ket_overlap,
    build_mode_catalog,
    build_overlap_matrix,
    driven_field_from_hybrid_modes,
    eigenpermittivity_to_spectral,
    integration_grid_for_sphere,
    reconstruct_hybrid_modes,
    evaluate_mode_cartesian_adjoint,
    solve_hybridization,
    spectral_to_eigenpermittivity,
)
from two_spheres.maxwell_surface_check import check_mode_surface_residual
from fields.displayFieldData_2sphrs import displayFieldData_2sphrs, save_field_data_2sphrs


def incident_plane_wave(points: np.ndarray, k: float, amplitude=(0.0, 0.0, 1.0)) -> np.ndarray:
    """Plane wave propagating in +y with user-friendly z-polarization default."""
    points = np.asarray(points, dtype=float)
    amp = np.asarray(amplitude, dtype=complex).reshape(3)
    phase = np.exp(1j * k * points[..., 1])
    return phase[..., None] * amp


def project_incident_on_hybrid_modes(
    particles: list[SphereParticle],
    hybrid_fields_on_particle_grids: list[list[np.ndarray]],
    k: float,
    samples_per_axis: int,
) -> np.ndarray:
    """Project incident field onto adjoint hybrid modes over sphere interiors.

    Pass adjoint hybrid fields here.  For spherical modes this is not a full
    complex conjugate: the angular functions are conjugated while the radial
    eigenpermittivity-dependent part is kept unchanged, matching the MATLAB
    TEFieldNewAdj/TMFieldNewAdj convention.
    """
    excitations = []
    for mode_fields_by_particle in hybrid_fields_on_particle_grids:
        q = 0.0 + 0.0j
        for particle, E_hybrid in zip(particles, mode_fields_by_particle):
            points, weights = integration_grid_for_sphere(particle, samples_per_axis=samples_per_axis)
            E_inc = incident_plane_wave(points, k)
            q += bra_ket_overlap(E_hybrid, E_inc, weights)
        excitations.append(q)
    return np.asarray(excitations, dtype=complex)


def main():
    # Keep defaults small so this example can be run often while debugging.
    generate_new_data = False
    lambda0 = 633e-9
    k = 2 * np.pi / lambda0
    eps_b = 1.0
    bg_n = np.sqrt(eps_b)

    # Use a radius that is safely below half the distance between centers.
    radius = 1.25e-6
    eps_i = 2.25
    sphere_n = np.sqrt(eps_i)

    max_l = 8
    max_n = 6
    len_ = 51
    samples_per_axis = 11

    centers = [
        np.array([1.0, 1.0, 1.0]) * 1e-6,
        np.array([-1.0, -1.0, -1.0]) * 1e-6,
    ]

    distance = np.linalg.norm(centers[0] - centers[1])
    if distance <= 2 * radius:
        raise ValueError("The requested sphere radius makes the two spheres overlap")

    print("Creating/loading isolated GENOME sphere data")
    sphr = saveSphr(max_l, max_n, radius, k, sphere_n, bg_n, len_, "GEN")
    particles = [SphereParticle(center=c, sphr=sphr, name=f"sphere_{i+1}") for i, c in enumerate(centers)]

    # For a z-polarized plane wave in the existing one-sphere code, m=±1 are the
    # active sectors.  If you want one fixed m sector and coefficient length L*N,
    # set m_values=(0,) or m_values=(1,) instead.
    catalog = build_mode_catalog(
        particles,
        max_l=max_l,
        max_n=max_n,
        families=("TE", "TM"),
        m_values=(-1, 1),
    )

    print(f"Particles: {len(particles)}")
    print(f"Catalog modes: {len(catalog)}")
    print("First isolated-mode spectral values built from X_nl = a*k*sqrt(eps_nl):")
    for mode in catalog[: min(6, len(catalog))]:
        eps_nl = spectral_to_eigenpermittivity(mode.spectral_value, sphr.ep)
        print(
            f"  p={mode.particle} {mode.family} l={mode.l} m={mode.m} n={mode.n}: "
            f"eps_nl={eps_nl:.6g}, s_nl={mode.spectral_value:.6g}"
        )
    if generate_new_data:
        print("Building overlap matrix V[b,nu; a,mu] = integral_b E_adj_b,nu.E_a,mu dV")
        overlap = build_overlap_matrix(particles, catalog, samples_per_axis=samples_per_axis)
        if not np.isfinite(overlap).all():
            raise RuntimeError("Overlap matrix contains non-finite values")
        print(f"Overlap matrix shape: {overlap.shape}")
        print(f"Overlap abs range: min={np.min(np.abs(overlap)):.3e}, max={np.max(np.abs(overlap)):.3e}")

        print("Solving hybridization eigenproblem smu*c = V*diag(s_nl)*c")
        result = solve_hybridization(overlap, catalog)
        smu = result.spectral_values
        eps_hybrid = spectral_to_eigenpermittivity(smu, sphr.ep)
        if not np.isfinite(smu).all():
            raise RuntimeError("Hybrid spectral values smu contain non-finite values")
        print("Hybrid smu and eigenpermittivities:")
        for i, (s_val, eps_val) in enumerate(zip(smu, eps_hybrid), start=1):
            print(f"  mode {i:02d}: smu={s_val:.6g}, eps_hybrid={eps_val:.6g}")

        # Material spectral parameter for the actual driven problem.  This is the
        # same s convention as the isolated and hybrid eigenvalues.
        s_material = eigenpermittivity_to_spectral(sphr.epi, sphr.ep)
        print(f"Material spectral parameter s = eps_b/(eps_b-eps_i): {s_material:.6g}")

        # Reconstruct hybrid modes on a compact observation line and on the internal
        # quadrature grids used for projection.
        obs_axis = np.linspace(-1.5e-6, 1.5e-6, 7)
        obs_points = np.stack([obs_axis, np.zeros_like(obs_axis), np.zeros_like(obs_axis)], axis=-1)
        hybrid_fields_obs = reconstruct_hybrid_modes(obs_points, particles, catalog, result)
        print(f"Reconstructed {len(hybrid_fields_obs)} hybrid fields on {len(obs_points)} observation points")

        particle_grids = [
            integration_grid_for_sphere(particle, samples_per_axis=samples_per_axis)
            for particle in particles
        ]
        hybrid_adjoint_fields_by_particle = [
            reconstruct_hybrid_modes(points, particles, catalog, result, evaluator=evaluate_mode_cartesian_adjoint)
            for points, _ in particle_grids
        ]
        hybrid_adjoint_fields_on_particle_grids = [
            [fields_for_particle[mode_index] for fields_for_particle in hybrid_adjoint_fields_by_particle]
            for mode_index in range(len(smu))
        ]

        excitation = project_incident_on_hybrid_modes(
            particles,
            hybrid_adjoint_fields_on_particle_grids,
            k=k,
            samples_per_axis=samples_per_axis,
        )
        print("Incident-field projection coefficients <E_hybrid|E_inc>:")
        for i, q in enumerate(excitation, start=1):
            print(f"  q[{i:02d}]={q:.6g}")

        E_inc_obs = incident_plane_wave(obs_points, k)
        E_total_obs = driven_field_from_hybrid_modes(
            incident_field=E_inc_obs,
            hybrid_fields=hybrid_fields_obs,
            spectral_values=smu,
            material_spectral_value=s_material,
            excitation=excitation,
        )
        E_scat_obs = E_total_obs - E_inc_obs
        if not np.isfinite(E_total_obs).all():
            raise RuntimeError("Driven field contains non-finite values")
        print("Driven field smoke check passed: finite E_total on observation line")
        print(f"  max |E_inc| = {np.max(np.linalg.norm(E_inc_obs, axis=-1)):.6e}")
        print(f"  max |E_scat| = {np.max(np.linalg.norm(E_scat_obs, axis=-1)):.6e}")
        print(f"  max |E_total| = {np.max(np.linalg.norm(E_total_obs, axis=-1)):.6e}")

        # Compute driven field on a 3-D grid and display real/imaginary slice plots.
        grid_range = np.array([-3e-6, 3e-6])
        x_grid = np.linspace(grid_range[0], grid_range[1], len_)
        Xg, Yg, Zg = np.meshgrid(x_grid, x_grid, x_grid, indexing="ij")
        grid_points = np.stack([Xg.ravel(), Yg.ravel(), Zg.ravel()], axis=-1)

        print("Computing driven field on 3-D visualization grid")
        hybrid_fields_grid = reconstruct_hybrid_modes(grid_points, particles, catalog, result)
        E_inc_grid = incident_plane_wave(grid_points, k)
        E_total_grid = driven_field_from_hybrid_modes(
            incident_field=E_inc_grid,
            hybrid_fields=hybrid_fields_grid,
            spectral_values=smu,
            material_spectral_value=s_material,
            excitation=excitation,
        )

        E_scat_grid = E_total_grid - E_inc_grid

        Ex3D = E_scat_grid[:, 0].reshape(len_, len_, len_)
        Ey3D = E_scat_grid[:, 1].reshape(len_, len_, len_)
        Ez3D = E_scat_grid[:, 2].reshape(len_, len_, len_)

        save_field_data_2sphrs(sphr, Ex3D, Ey3D, Ez3D, "GENPW", max_n, max_l,
                            grid_range, serialNum=1)
    # Show real and imaginary parts together, and draw the actual XY-plane
    # cross-section of each sphere.  The spheres are centered at z=+/-1e-6,
    # while the displayed slice is z=0, so the visible outline radius is
    # sqrt(a^2 - z_center^2), not the full projected radius a.
    displayFieldData_2sphrs(
        "GENPW",
        serialNum=1,
        mode="both",
        maxL=max_l,
        maxN=max_n,
        toPlot=True,
        toSave=False,
        drawSphereCircle=True,
        sphereCenters=centers,
        circleProjection=False,
    )

    print("Running Maxwell surface residual smoke checks on each basis mode")
    for mode in catalog:
        particle = particles[mode.particle]
        check = check_mode_surface_residual(particle, mode, n_theta=5, n_phi=9, delta=1e-5)
        norms = check["norms"]
        if not all(np.isfinite(v) for v in norms.values()):
            raise RuntimeError(f"Non-finite Maxwell residual for {mode}")
        print(
            f"  p={mode.particle} {mode.family} l={mode.l} m={mode.m} n={mode.n}: "
            f"Etan_l2={norms['E_tangential_l2']:.3e}, Dn_l2={norms['D_normal_l2']:.3e}"
        )

    print("All two-sphere checks completed")


if __name__ == "__main__":
    main()
