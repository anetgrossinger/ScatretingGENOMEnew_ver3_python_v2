"""TDD tests for multi-sphere 3D GENOME hybridization.

Tests are ordered:
  1. Mode catalog (includes l, n, m for 3D)
  2. Bra-ket / overlap (must conjugate bra with np.conj)
  3. Hybridization matrix and eigenvalue solve
  4. Maxwell surface/boundary linearity check
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from two_spheres.mode_catalog import ModeEntry, build_mode_catalog
from two_spheres.hybridization import (
    braket,
    build_overlap_matrix,
    build_hybridization_matrix,
    solve_hybridization,
    reconstruct_hybrid_modes,
)
from two_spheres.maxwell_check import boundary_residuals, check_maxwell_linearity


# ─────────────────────────────── Mode catalog ───────────────────────────────

class TestModeCatalog:
    def test_entry_has_n_l_m_kind(self):
        catalog = build_mode_catalog(max_l=1, max_n=1)
        e = catalog[0]
        assert hasattr(e, "n")
        assert hasattr(e, "l")
        assert hasattr(e, "m")
        assert hasattr(e, "kind")

    def test_m_covers_full_range_for_each_l(self):
        catalog = build_mode_catalog(max_l=2, max_n=1)
        te_l2 = [e for e in catalog if e.kind == "TE" and e.l == 2 and e.n == 1]
        assert {e.m for e in te_l2} == {-2, -1, 0, 1, 2}

    def test_m_covers_full_range_l1(self):
        catalog = build_mode_catalog(max_l=1, max_n=1)
        te_l1 = [e for e in catalog if e.kind == "TE" and e.l == 1]
        assert {e.m for e in te_l1} == {-1, 0, 1}

    def test_both_te_and_tm_present(self):
        catalog = build_mode_catalog(max_l=1, max_n=1)
        assert {e.kind for e in catalog} == {"TE", "TM"}

    def test_count_is_correct(self):
        # l=1: 3 m-values, 2 kinds, 2 n-values = 12
        # l=2: 5 m-values, 2 kinds, 2 n-values = 20
        # total = 32
        catalog = build_mode_catalog(max_l=2, max_n=2)
        assert len(catalog) == 32

    def test_m_within_l_bounds(self):
        catalog = build_mode_catalog(max_l=4, max_n=1)
        assert all(abs(e.m) <= e.l for e in catalog)

    def test_n_range(self):
        catalog = build_mode_catalog(max_l=1, max_n=3)
        assert {e.n for e in catalog} == {1, 2, 3}

    def test_max_m_cap(self):
        # max_m=1 limits all families to m in {-1, 0, 1} even for l > 1
        catalog = build_mode_catalog(max_l=3, max_n=1, max_m=1)
        te_l3 = [e for e in catalog if e.kind == "TE" and e.l == 3]
        assert {e.m for e in te_l3} == {-1, 0, 1}

    def test_entries_are_immutable(self):
        catalog = build_mode_catalog(max_l=1, max_n=1)
        with pytest.raises((AttributeError, TypeError)):
            catalog[0].n = 99


# ──────────────────────────── Bra-ket / overlap ─────────────────────────────

class TestBraket:
    def test_conjugates_bra_real_positive(self):
        # <E|E> must be real and non-negative
        E = np.array([1 + 2j, 3 + 4j, 5 + 6j])
        result = braket(E, E)
        assert np.isreal(result)
        assert result.real > 0

    def test_without_conjugation_would_be_complex(self):
        # sanity: plain dot without conj gives complex result for complex field
        E = np.array([1 + 2j, 3 + 4j])
        plain = np.dot(E, E)
        assert not np.isreal(plain)

    def test_braket_scales_with_dV(self):
        E = np.array([1.0 + 0j, 0, 0])
        assert np.isclose(braket(E, E, dV=3.0), 3.0)

    def test_braket_orthogonal_fields(self):
        E1 = np.array([1 + 0j, 0, 0])
        E2 = np.array([0 + 0j, 1, 0])
        assert np.isclose(braket(E1, E2), 0.0)

    def test_braket_linearity_in_ket(self):
        rng = np.random.default_rng(0)
        bra = rng.standard_normal(6) + 1j * rng.standard_normal(6)
        ket1 = rng.standard_normal(6) + 1j * rng.standard_normal(6)
        ket2 = rng.standard_normal(6) + 1j * rng.standard_normal(6)
        assert np.isclose(braket(bra, ket1 + ket2), braket(bra, ket1) + braket(bra, ket2))

    def test_braket_antilinearity_in_bra(self):
        # <alpha*bra|ket> = conj(alpha)*<bra|ket>
        rng = np.random.default_rng(1)
        bra = rng.standard_normal(4) + 1j * rng.standard_normal(4)
        ket = rng.standard_normal(4) + 1j * rng.standard_normal(4)
        alpha = 2 + 3j
        assert np.isclose(braket(alpha * bra, ket), np.conj(alpha) * braket(bra, ket))

    def test_braket_3d_field_array(self):
        # field shaped (3, Nx, Ny, Nz) - works via np.sum over all axes
        E = np.ones((3, 5, 5, 5), dtype=complex)
        result = braket(E, E)
        assert np.isclose(result.real, 3 * 5**3)


class TestOverlapMatrix:
    def test_shape(self):
        fields = [np.ones(3, dtype=complex) for _ in range(4)]
        S = build_overlap_matrix(fields, dV=1.0)
        assert S.shape == (4, 4)

    def test_hermitian(self):
        rng = np.random.default_rng(42)
        fields = [rng.standard_normal(6) + 1j * rng.standard_normal(6) for _ in range(5)]
        S = build_overlap_matrix(fields, dV=1.0)
        assert np.allclose(S, S.conj().T, atol=1e-12)

    def test_diagonal_is_real_positive(self):
        rng = np.random.default_rng(7)
        fields = [rng.standard_normal(3) + 1j * rng.standard_normal(3) for _ in range(3)]
        S = build_overlap_matrix(fields, dV=1.0)
        assert np.all(np.isreal(S.diagonal()))
        assert np.all(S.diagonal().real > 0)

    def test_single_field_is_scalar(self):
        E = np.array([1 + 1j, 0, 0])
        S = build_overlap_matrix([E])
        assert S.shape == (1, 1)
        assert np.isclose(S[0, 0], 2.0)  # |1+1j|^2 = 2


# ──────────────────────────── Hybridization matrix ──────────────────────────

class TestHybridizationMatrix:
    def _rng_fields(self, n, rng, size=4):
        return [rng.standard_normal(size) + 1j * rng.standard_normal(size) for _ in range(n)]

    def test_output_shape_two_particles(self):
        rng = np.random.default_rng(0)
        f1, f2 = self._rng_fields(3, rng), self._rng_fields(3, rng)
        V, sam = build_hybridization_matrix([f1, f2], [np.ones(3), np.ones(3)])
        assert V.shape == (6, 6)
        assert sam.shape == (6,)

    def test_sam_preserves_concatenation_order(self):
        rng = np.random.default_rng(1)
        f1, f2 = self._rng_fields(2, rng), self._rng_fields(2, rng)
        sm1 = np.array([1.0 + 0j, 2.0])
        sm2 = np.array([3.0 + 0j, 4.0])
        _, sam = build_hybridization_matrix([f1, f2], [sm1, sm2])
        assert np.allclose(sam[:2], sm1)
        assert np.allclose(sam[2:], sm2)

    def test_single_particle_V_hermitian(self):
        rng = np.random.default_rng(2)
        fields = self._rng_fields(4, rng)
        sm = np.ones(4, dtype=complex)
        V, _ = build_hybridization_matrix([fields], [sm])
        assert np.allclose(V, V.conj().T, atol=1e-12)

    def test_sm_scales_V(self):
        # With sm = [alpha]*N, V should scale as alpha^2 * S
        rng = np.random.default_rng(3)
        fields = self._rng_fields(3, rng)
        sm1 = np.ones(3, dtype=complex)
        sm2 = 2.0 * np.ones(3, dtype=complex)
        V1, _ = build_hybridization_matrix([fields], [sm1])
        V2, _ = build_hybridization_matrix([fields], [sm2])
        assert np.allclose(4 * V1, V2, atol=1e-12)


class TestSolveHybridization:
    def test_eigenvalue_count(self):
        rng = np.random.default_rng(5)
        fields = [rng.standard_normal(4) + 1j * rng.standard_normal(4) for _ in range(4)]
        sm = np.ones(4, dtype=complex)
        V, _ = build_hybridization_matrix([fields], [sm])
        cvec, smu = solve_hybridization(V)
        assert cvec.shape == (4, 4)
        assert smu.shape == (4,)

    def test_eigenvectors_are_columns(self):
        rng = np.random.default_rng(6)
        fields = [rng.standard_normal(3) + 1j * rng.standard_normal(3) for _ in range(3)]
        sm = np.ones(3, dtype=complex)
        V, _ = build_hybridization_matrix([fields], [sm])
        cvec, smu = solve_hybridization(V)
        for i in range(3):
            assert np.isclose(np.dot(V @ cvec[:, i], cvec[:, i]) / np.dot(cvec[:, i], cvec[:, i]),
                               smu[i], rtol=1e-6)


class TestReconstructHybridModes:
    def test_output_count_matches_modes(self):
        rng = np.random.default_rng(10)
        fields = [rng.standard_normal(3) + 1j * rng.standard_normal(3) for _ in range(3)]
        sm = np.ones(3, dtype=complex)
        V, sam = build_hybridization_matrix([fields], [sm])
        cvec, smu = solve_hybridization(V)
        modes = reconstruct_hybrid_modes(cvec, smu, [fields], [sm])
        assert len(modes) == 3

    def test_output_field_shape_preserved(self):
        rng = np.random.default_rng(11)
        fields = [rng.standard_normal(6) + 1j * rng.standard_normal(6) for _ in range(2)]
        sm = np.ones(2, dtype=complex)
        V, _ = build_hybridization_matrix([fields], [sm])
        cvec, smu = solve_hybridization(V)
        modes = reconstruct_hybrid_modes(cvec, smu, [fields], [sm])
        assert all(m.shape == (6,) for m in modes)


# ─────────────────────────── Maxwell boundary check ─────────────────────────

class TestBoundaryResiduals:
    def test_perfect_tangential_continuity(self):
        E = np.array([1.0 + 1j, 2.0, 0.5j])
        n_hat = np.array([1.0, 0.0, 0.0])
        tang, _ = boundary_residuals(E, E, eps_in=2.0, eps_out=1.0, normal=n_hat)
        assert tang < 1e-12

    def test_nonzero_tangential_residual(self):
        E_in = np.array([0.0, 1.0, 0.0])
        E_out = np.zeros(3)
        n_hat = np.array([1.0, 0.0, 0.0])
        tang, _ = boundary_residuals(E_in, E_out, eps_in=2.0, eps_out=1.0, normal=n_hat)
        assert tang > 0.5

    def test_normal_only_mismatch_has_zero_tangential(self):
        # Only the normal (x) component differs — tangential residual should be 0
        E_in = np.array([2.0, 1.0, 1.0])
        E_out = np.array([5.0, 1.0, 1.0])
        n_hat = np.array([1.0, 0.0, 0.0])
        tang, _ = boundary_residuals(E_in, E_out, eps_in=1.0, eps_out=1.0, normal=n_hat)
        assert tang < 1e-12

    def test_perfect_normal_D_continuity(self):
        eps_in, eps_out = 3.0, 1.0
        n_hat = np.array([1.0, 0.0, 0.0])
        # eps_in * E_in_n = eps_out * E_out_n  →  3*(1/3) = 1*1
        E_in = np.array([1.0 / 3.0, 0.0, 0.0])
        E_out = np.array([1.0, 0.0, 0.0])
        _, d = boundary_residuals(E_in, E_out, eps_in, eps_out, normal=n_hat)
        assert d < 1e-12

    def test_normal_vector_is_normalized_internally(self):
        E = np.array([1.0, 0.0, 0.0])
        n1 = np.array([2.0, 0.0, 0.0])
        n2 = np.array([1.0, 0.0, 0.0])
        tang1, d1 = boundary_residuals(E, E, 1.0, 1.0, normal=n1)
        tang2, d2 = boundary_residuals(E, E, 1.0, 1.0, normal=n2)
        assert np.isclose(tang1, tang2)
        assert np.isclose(d1, d2)

    def test_complex_field_tangential(self):
        # Tangential mismatch in imaginary part counts
        E_in = np.array([0.0, 0.0 + 1j, 0.0])
        E_out = np.zeros(3, dtype=complex)
        n_hat = np.array([1.0, 0.0, 0.0])
        tang, _ = boundary_residuals(E_in, E_out, 1.0, 1.0, normal=n_hat)
        assert np.isclose(tang, 1.0)


class TestMaxwellLinearity:
    def test_zero_residuals_when_fields_match(self):
        n_hat = np.array([0.0, 0.0, 1.0])
        E = np.array([1.0 + 1j, 2.0, 0.5])
        result = check_maxwell_linearity([(E, E), (E, E)], eps_in=1.0, eps_out=1.0, normal=n_hat)
        assert result["total_tangential"] < 1e-10
        assert all(r < 1e-10 for r in result["per_mode_tangential"])

    def test_linearity_total_equals_vector_sum(self):
        # Mode 1: y-tangential mismatch 0.5; Mode 2: z-tangential mismatch 1.0
        # Total tang vector = [0, 0.5, 1.0], norm = sqrt(1.25)
        n_hat = np.array([1.0, 0.0, 0.0])
        E_in1 = np.array([0.0, 1.0, 0.0])
        E_out1 = np.array([0.0, 0.5, 0.0])
        E_in2 = np.array([0.0, 0.0, 2.0])
        E_out2 = np.array([0.0, 0.0, 1.0])
        result = check_maxwell_linearity(
            [(E_in1, E_out1), (E_in2, E_out2)],
            eps_in=2.0, eps_out=1.0, normal=n_hat,
        )
        assert result["total_tangential"] == pytest.approx(np.sqrt(1.25), rel=1e-6)
        # vector-sum norm must match total (exact linearity)
        assert result["sum_residual_tangential_norm"] == pytest.approx(np.sqrt(1.25), rel=1e-6)

    def test_per_mode_residuals_listed(self):
        n_hat = np.array([1.0, 0.0, 0.0])
        E_in = np.array([0.0, 1.0, 0.0])
        E_out = np.zeros(3)
        result = check_maxwell_linearity(
            [(E_in, E_out), (E_in, E_out)],
            eps_in=1.0, eps_out=1.0, normal=n_hat,
        )
        assert len(result["per_mode_tangential"]) == 2
        assert len(result["per_mode_normal_D"]) == 2
        # Each mode contributes 1.0 tangential mismatch
        assert all(np.isclose(r, 1.0) for r in result["per_mode_tangential"])

    def test_normal_D_linearity(self):
        # Two modes both with normal-D mismatch; total should equal sum of residual vectors
        n_hat = np.array([1.0, 0.0, 0.0])
        # Mode 1: eps_in*E_in_n = 2*1=2, eps_out*E_out_n = 1*0=0 → residual 2
        E_in1 = np.array([1.0, 0.0, 0.0])
        E_out1 = np.zeros(3)
        # Mode 2: eps_in*E_in_n = 2*2=4, eps_out*E_out_n = 1*0=0 → residual 4
        E_in2 = np.array([2.0, 0.0, 0.0])
        E_out2 = np.zeros(3)
        result = check_maxwell_linearity(
            [(E_in1, E_out1), (E_in2, E_out2)],
            eps_in=2.0, eps_out=1.0, normal=n_hat,
        )
        # Total: eps_in*(1+2) = 6, eps_out*0 = 0 → residual 6
        assert result["total_normal_D"] == pytest.approx(6.0)
        assert result["per_mode_normal_D"][0] == pytest.approx(2.0)
        assert result["per_mode_normal_D"][1] == pytest.approx(4.0)
        # Linearity: total = sum of individual (scalar, same sign)
        assert result["sum_residual_normal_D"] == pytest.approx(6.0)

    def test_returns_required_keys(self):
        n_hat = np.array([1.0, 0.0, 0.0])
        E = np.array([1.0, 0.0, 0.0])
        result = check_maxwell_linearity([(E, E)], eps_in=1.0, eps_out=1.0, normal=n_hat)
        for key in ("per_mode_tangential", "per_mode_normal_D",
                    "total_tangential", "total_normal_D",
                    "sum_residual_tangential_norm", "sum_residual_normal_D"):
            assert key in result, f"missing key: {key}"
