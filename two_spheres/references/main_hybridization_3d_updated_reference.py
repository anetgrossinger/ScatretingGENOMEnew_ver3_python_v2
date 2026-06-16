"""Reference translation of the active MATLAB hybridization equations.

Source MATLAB file copied beside this module:
    two_spheres/references/Main_hybridzation_3D_updated.m

This file is intentionally not the production solver.  The production code is
`two_spheres.hybridization`, which generalizes to N spheres and uses the current
Python sphere-mode evaluators.  This reference keeps the MATLAB variable names
where helpful so the paper/MATLAB formulas are easy to compare.
"""
from __future__ import annotations

import numpy as np


def matlab_style_spectral_from_eigenpermittivity(epsm, epsb=1.0):
    """MATLAB active block for epsb=1 used sm = 1/(1-epsm).

    General paper convention is s = eps_b / (eps_b - eps_m).
    """
    epsm = np.asarray(epsm, dtype=complex)
    return epsb / (epsb - epsm)


def matlab_style_eigenpermittivity_from_spectral(sm, epsb=1.0):
    """MATLAB active block used epsu = 1 - 1./smu for epsb=1."""
    sm = np.asarray(sm, dtype=complex)
    return epsb * (1 - 1 / sm)


def solve_reference_hybridization(V):
    """Reference for `[cvec, smu] = eig(V)` plus MATLAB-like normalization.

    MATLAB code:
        [cvec,smu]=eig(V)
        smu=diag(smu)
        normc = sqrt(sum(cvec.^2,1))
        cvec(i,:)=cvec(i,:)./normc
    """
    smu, cvec = np.linalg.eig(np.asarray(V, dtype=complex))
    normc = np.sqrt(np.sum(cvec**2, axis=0))
    normc = np.where(np.abs(normc) < 1e-15, 1.0, normc)
    return cvec / normc, smu


def reconstruct_modes_reference(cvec, smu, constituent_mode_fields, sam):
    """Reference translation of MATLAB lines 282-289.

    MATLAB pattern:
        for i=1:(Npart*nsol)
            for n=1:Npart
                for m=1:nsol
                    posc = (n-1)*nsol+m;
                    Emodestot(:,:,:,:,i) += cvec(posc,i) * sam(posc) *
                                             EComodesg(m,:,:,:,:,n) / smu(i)
                end
            end
        end

    Parameters here:
        cvec: shape (basis_count, hybrid_count)
        smu: shape (hybrid_count,)
        constituent_mode_fields: list of arrays, one per flattened basis mode
        sam: isolated constituent spectral values, one per basis mode
    """
    cvec = np.asarray(cvec, dtype=complex)
    smu = np.asarray(smu, dtype=complex).ravel()
    sam = np.asarray(sam, dtype=complex).ravel()
    fields = [np.asarray(f, dtype=complex) for f in constituent_mode_fields]
    out = []
    for i in range(cvec.shape[1]):
        acc = np.zeros_like(fields[0], dtype=complex)
        if abs(smu[i]) < 1e-15:
            out.append(acc)
            continue
        for pos, field in enumerate(fields):
            acc += cvec[pos, i] * sam[pos] * field / smu[i]
        out.append(acc)
    return out


def driven_field_reference(incident_field, hybrid_modes, smu, material_spectral_value):
    """Reference translation of MATLAB lines 301-309.

    MATLAB pattern:
        Emodestot2 = incident plane wave
        for m = 1:30
            Emodestot2 += smu(m)/(s-smu(m))*Emodestot(:,:,:,:,m)
        end
    """
    total = np.array(incident_field, dtype=complex, copy=True)
    for field, s_mode in zip(hybrid_modes, smu):
        denom = material_spectral_value - s_mode
        if abs(denom) >= 1e-15:
            total += s_mode / denom * field
    return total
