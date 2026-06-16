import numpy as np

from two_spheres.hybridization import (
    ModeIndex,
    SphereParticle,
    build_mode_catalog,
    bra_ket_overlap,
    solve_hybridization,
)
from two_spheres.maxwell_surface_check import linearity_residual


class DummySphere:
    a = 1.0
    ep = 1.0
    epi = 4.0
    k = 1.0
    Xnl_TE = np.array([[2.0, 3.0], [4.0, 5.0]], dtype=complex)
    Xnl_TM = np.array([[2.5, 3.5], [4.5, 5.5]], dtype=complex)
    AmE = np.ones((2, 2), dtype=complex)
    AmH = np.ones((2, 2), dtype=complex)


def test_mode_catalog_one_family_one_m_has_l_times_n_modes():
    particle = SphereParticle(center=np.zeros(3), sphr=DummySphere(), name="a")

    catalog = build_mode_catalog([particle], max_l=2, max_n=2, families=("TE",), m_values=(0,))

    assert len(catalog) == 4
    assert [(m.l, m.n, m.m, m.family) for m in catalog] == [
        (1, 1, 0, "TE"),
        (1, 2, 0, "TE"),
        (2, 1, 0, "TE"),
        (2, 2, 0, "TE"),
    ]


def test_mode_catalog_all_m_expands_degeneracy_explicitly():
    particle = SphereParticle(center=np.zeros(3), sphr=DummySphere(), name="a")

    catalog = build_mode_catalog([particle], max_l=2, max_n=1, families=("TE",), m_values="all")

    assert len(catalog) == (3 + 5)  # sum_l (2*l+1) for n=1 and one family
    assert any(m.l == 2 and m.m == -2 for m in catalog)
    assert any(m.l == 2 and m.m == 2 for m in catalog)


def test_bra_ket_overlap_uses_unconjugated_adjoint_product():
    bra = np.array([[1 + 2j, 0, 0], [0, 1 - 1j, 0]], dtype=complex)
    ket = np.array([[3 - 4j, 0, 0], [0, 2 + 5j, 0]], dtype=complex)
    weights = np.array([0.25, 0.75])

    got = bra_ket_overlap(bra, ket, weights)
    expected = np.sum(np.sum(bra * ket, axis=-1) * weights)
    wrong_with_conjugate = np.sum(np.sum(np.conj(bra) * ket, axis=-1) * weights)

    assert got == expected
    assert got != wrong_with_conjugate


def test_hybridization_identity_returns_isolated_spectral_values():
    modes = [
        ModeIndex(0, "TE", 1, 0, 1, 0.2 + 0.0j),
        ModeIndex(0, "TE", 2, 0, 1, 0.4 + 0.0j),
    ]
    V = np.eye(2, dtype=complex)

    result = solve_hybridization(V, modes)

    assert np.allclose(np.sort(result.spectral_values), [0.2, 0.4])
    assert result.coefficients.shape == (2, 2)
    s_tilde = np.array([m.spectral_value for m in modes], dtype=complex)
    hybrid_norms = (
        np.sum(result.coefficients * (s_tilde[:, np.newaxis] * result.coefficients), axis=0)
        / result.spectral_values
    )
    assert np.allclose(hybrid_norms, 1.0)


def test_linearity_residual_combines_component_residuals_linearly():
    r1 = {"E_tangential": np.array([1 + 1j, 2 - 1j]), "D_normal": np.array([3 + 0j])}
    r2 = {"E_tangential": np.array([-2 + 0.5j, 4 + 0j]), "D_normal": np.array([1 - 2j])}
    coeffs = [2 - 1j, -0.5 + 0.25j]

    combined = linearity_residual([r1, r2], coeffs)

    assert np.allclose(combined["E_tangential"], coeffs[0] * r1["E_tangential"] + coeffs[1] * r2["E_tangential"])
    assert np.allclose(combined["D_normal"], coeffs[0] * r1["D_normal"] + coeffs[1] * r2["D_normal"])
