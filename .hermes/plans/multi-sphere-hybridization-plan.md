# Plan: two-or-more-sphere electric-field calculation with GENOME hybridization

## Scope

Plan only. Do not implement the new multi-sphere solver in this stage.

Inputs inspected:
- MATLAB folder: `/home/elio/dev/ScatretingGENOMEnew/two_spheres`
- Main MATLAB script: `Main_hybridzation_3D_updated.m`
- Paper: `Hybridization_method (1).pdf`
- Existing Python project: `/home/elio/dev/ScatretingGENOMEnew_ver3_python_v2`
- Existing Python two-spheres folder already exists: `/home/elio/dev/ScatretingGENOMEnew_ver3_python_v2/two_spheres`

## Main idea from the paper

The cluster modes are built from the modes of isolated constituents.

For a cluster of non-touching inclusions:

1. Each isolated sphere/constituent has known GENOME modes:
   - mode field: E_tilde[a, mu](r)
   - eigenvalue: s_tilde[a, mu]

2. Interior cluster field expansion:
   theta(r) E_m(r) = sum_a sum_mu c[a, mu, m] theta_a(r) E_tilde[a, mu](r)

3. Hybridization matrix:
   V[b,nu; a,mu] = integral over inclusion b of E_tilde[b,nu](r) dot E_tilde[a,mu](r) dr

4. Linear eigenproblem:
   s_m c_m = V diag(s_tilde) c_m

5. Reconstruct cluster modes everywhere using the paper's Eq. 11 form:
   E_m(r) = (1/s_m) sum_a sum_mu c[a,mu,m] s_tilde[a,mu] E_tilde[a,mu](r)

6. For driven electric field / Green tensor, use the hybridized modes in the same GENOME field expansion already used by the one-sphere code.

## What the MATLAB file contributes

`Main_hybridzation_3D_updated.m` is useful conceptually but should not be ported as authoritative production code.

Useful parts:
- It loads isolated-particle mode fields and eigenpermittivities.
- It computes an overlap matrix via `Hybridization_Mat_3D(Ep, sm, E_volume, 2, Tcenter)`.
- It solves `[cvec, smu] = eig(V)`.
- It reconstructs hybridized modes with a formula equivalent to Eq. 11:
  `Emodestot += cvec(posc,i) * sam(posc) * EConstituentMode / smu(i)`
- It uses the hybridized modes to expand a driven field:
  `E_total += smu(m)/(s - smu(m)) * E_hybrid_m`

Problems / limitations in the MATLAB file:
- It is mostly a script, not reusable functions.
- It relies on pre-saved COMSOL `.mat` arrays with hard-coded names and sizes.
- It assumes `Npart=2` and `nsol=15` in the active section.
- Some comments refer to 2D ellipse rods, but the active arrays are 3D.
- The relationship between `sam`, `sm`, `smu`, and `epsm` must be verified before copying formulas blindly.
- It does not map cleanly to the current Python sphere-mode representation.

## Proposed Python folder layout

Use the existing folder:

`/home/elio/dev/ScatretingGENOMEnew_ver3_python_v2/two_spheres/`

Add, later:

- `hybridization.py`
  - build mode catalog
  - evaluate shifted sphere modes
  - integrate overlaps
  - solve hybrid eigenproblem
  - reconstruct hybrid modes

- `multi_sphere_geometry.py`
  - particle positions, radii, refractive indices, rotations if needed later
  - validation that spheres do not overlap

- `multi_sphere_field.py`
  - driven plane-wave or dipole field expansion from hybridized modes
  - output compatible with existing field save/display tools

- `save_multi_sphere_data.py`
  - script/function analogous to `savePlaneWaveData.py`
  - creates saved data for comparison plots

- `translated_matlab/` or `references/`
  - place a readable translation/reference of `Main_hybridzation_3D_updated.m` here if we still want it for documentation
  - copy the PDF here too, e.g. `references/Hybridization_method.pdf`

Recommended copy target for the PDF:
`/home/elio/dev/ScatretingGENOMEnew_ver3_python_v2/two_spheres/references/Hybridization_method.pdf`

Recommended target for a direct translated reference of the MATLAB script:
`/home/elio/dev/ScatretingGENOMEnew_ver3_python_v2/two_spheres/references/main_hybridization_3d_updated_reference.py`

Important: the direct translation should be marked as reference-only. The production implementation should be cleaner and aligned with the current one-sphere Python code.

## Data model

Define a flat mode index for all constituent modes:

`global_mode_id = (particle_id, mode_family, l, m, n)`

Mode families should include at least:
- TE / magnetic-type modes from existing GENOME sphere data
- TM / electric-type modes from existing GENOME sphere data

For each constituent mode store:
- particle index `a`
- local mode identifiers `(family, l, m, n)`
- eigenvalue `s_tilde` or equivalent GENOME spectral parameter
- eigenpermittivity `eps_m` if needed for existing formulas
- normalization coefficient from existing `sphr` object

Use the existing `saveSphr` / `loadSphr` sphere database for isolated sphere modes.

## Coordinate strategy

For a field point `r_global` and sphere center `R_a`:

1. Convert to local coordinates:
   `r_local = r_global - R_a`

2. Convert local Cartesian coordinates to spherical coordinates.

3. Evaluate the same TE/TM mode functions used by `savePlaneWaveData.py`.

4. Use inside/outside behavior relative to the source sphere radius:
   - inside its own inclusion: Bessel form
   - outside: outgoing Hankel form

For spheres, no rotation is needed unless later we support non-spherical particles.

## Overlap matrix construction

For every target sphere `b` and every basis mode `(b, nu)`:

1. Integrate only over the volume of sphere `b`.

2. For each source sphere `a` and mode `(a, mu)`, evaluate:
   - `E_b_nu(r)` inside sphere b
   - `E_a_mu(r)` at the same global points, shifted into sphere a's coordinate system

3. Compute:
   `V[b,nu; a,mu] = integral_b E_b_nu(r) dot E_a_mu(r) dV`

4. For same sphere and same mode, expect approximately identity due to normalization:
   `V[b,nu; b,mu] ~= delta_nu_mu`

5. For non-identical modes on the same sphere, use this as a validation check.

Numerical integration options:

- Phase 1: simple 3D Cartesian quadrature inside each sphere.
  - Easy and consistent with current grid-based Python code.
  - Use masks for points inside each sphere.
  - Use finite masks to ignore singular points.

- Phase 2: improve with radial/angular quadrature or Lebedev/spherical quadrature if convergence is poor.

## Eigenproblem

Paper form:
`sc = V diag(s_tilde) c`

Implementation options:

1. Build `A = V @ diag(s_tilde)` and solve ordinary eigenproblem:
   `A c = s c`

2. Sort hybrid modes by expected physical relevance:
   - proximity of eigenpermittivity to material permittivity
   - magnitude of excitation coefficient for the chosen source/plane wave

3. Convert cluster spectral parameter back to eigenpermittivity using the same convention as the existing sphere code.

Need to verify the exact convention:
- Paper uses `s = eps_b / (eps_b - eps_m)` and `eps_m = eps_b * (1 - 1/s)`.
- The MATLAB active block used `sm = 1/(1 - epsm)` for `epsb=1` and `epsu = 1 - 1./smu`.
- Existing Python sphere code uses `sphr.ep`, `sphr.epi`, and arrays `Xnl_TE/TM`; the spectral coefficient convention must be mapped carefully.

## Hybrid-mode reconstruction

For each hybrid mode `m` and field point `r`:

`E_hybrid_m(r) = (1/s_m) sum_a sum_mu c[a,mu,m] s_tilde[a,mu] E_tilde[a,mu](r)`

This is the paper's Eq. 11 and matches the MATLAB reconstruction pattern:
`cvec * sam / smu`.

Store reconstructed fields either:
- lazily: evaluate on demand; better memory behavior
- eagerly: precompute on a grid for plotting/comparison; easier to debug

For initial implementation, use eager grid output compatible with existing plotting tools.

## Driven electric field calculation

After hybrid modes are available, calculate total electric field using GENOME expansion analogous to the one-sphere code.

For a plane wave:

1. Evaluate incident field `E_inc(r)` on the grid.
2. Project or reuse existing one-sphere expansion coefficients where possible.
3. Add modal scattering contribution:
   `E_total = E_inc + sum_m alpha_m E_hybrid_m(r)`

The MATLAB prototype used:
`E_total += smu(m)/(s - smu(m)) * E_hybrid_m`

Need to verify sign/convention against existing `savePlaneWaveData.py` before coding.

For a dipole/Green tensor later:
- use paper Eq. 12 and existing GENOME Green tensor logic.

## Generalization from two spheres to N spheres

Avoid hard-coding two spheres.

Inputs should be a list:

`particles = [Sphere(center=[x,y,z], radius=a, refractive_index=Nindx, max_l=L, max_n=N), ...]`

The matrix dimension becomes:

`total_modes = sum_a number_of_modes(a)`

Then all loops are over particles `a`, `b`; no special dimer assumptions.

For identical spheres, mode databases can be shared to avoid recomputing isolated modes.

## Validation plan

Stage 1: zero-coupling sanity
- Put two spheres very far apart.
- Hybrid eigenvalues should approach two copies of isolated sphere eigenvalues.
- Off-diagonal overlap blocks should be small.

Stage 2: self-overlap sanity
- For one sphere, V should be approximately identity.
- Solving the hybrid problem for one particle should reproduce isolated modes.

Stage 3: symmetry sanity
- Two identical spheres placed symmetrically on x-axis should produce symmetric/antisymmetric hybrid pairs.

Stage 4: compare against existing one-sphere path
- With `Npart=1`, multi-sphere field should match current `savePlaneWaveData.py` output.

Stage 5: convergence
- Increase `maxL`, `maxN`, and integration grid density.
- Track eigenvalue convergence and field relative L2 errors with finite masks.

Stage 6: physical comparison
- If MATLAB/COMSOL reference data exists, compare fields and convergence similar to current `comparePW.py` workflow.

## Risks and open questions

1. Spectral-parameter convention must be verified before writing formulas.
2. Existing one-sphere normalization may be sufficient, but the overlap identity test must confirm it.
3. Direct Cartesian volume integration may be slow for many modes and many spheres.
4. Spherical-coordinate singularities will produce NaNs at axes/center; comparison should ignore them and plotting should fill them only visually, as already done in the project.
5. Current Python `two_spheres/Wigner*.py` files are SMOP translations and probably not reliable for production use. Prefer `scipy.special` or `sympy.physics.wigner` if Wigner symbols are actually needed.
6. The paper says the method is general for arbitrary shapes and number of scatterers, but for spheres we can exploit analytic vector spherical harmonic modes and avoid COMSOL mode export.

## Suggested implementation sequence after plan approval

1. Copy reference assets:
   - MATLAB script as a reference translation under `two_spheres/references/`
   - PDF as `two_spheres/references/Hybridization_method.pdf`

2. Create a small, clean mode-catalog API for isolated sphere modes.

3. Refactor/reuse TE/TM field evaluators from `fields/savePlaneWaveData.py` so multi-sphere code does not duplicate formulas.

4. Implement overlap integration for one sphere first; validate identity matrix.

5. Implement N-sphere overlap matrix and eigenproblem.

6. Reconstruct hybrid modes on a grid.

7. Implement driven plane-wave field using hybridized modes.

8. Add CLI/script for two-sphere smoke tests.

9. Add comparison and convergence plots.

10. Only then optimize performance.
