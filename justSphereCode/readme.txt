====================================================
 justSphereCode - Python Version
====================================================

SETUP
-----
- Requires the 'libsmop' package (MATLAB-to-Python compatibility layer).
- Before running, create the data output folder if it does not exist:
    mkdir -p data/sphrs
- The example script is rootsPrint.py, which saves a sphere data structure,
  loads it back, and prints all roots (TE and TM eigenvalues) it finds.


DATA STRUCTURE
--------------
SphereGeometry (SphereGeometry.py)
  Defines the sphere data structure used by all functions.
  Key fields:
    sphr.k        - wave number
    sphr.a        - sphere radius
    sphr.ep       - background permittivity (ep = Nindx_bg^2)
    sphr.epi      - sphere permittivity (epi = Nindx^2)
    sphr.mu       - background permeability (usually 1.0)
    sphr.mui      - sphere permeability (usually 1)
    sphr.orders   - maximum angular order (l)
    sphr.ordersN  - maximum radial order (n)
    sphr.len      - grid resolution for integration and display
    sphr.Xnl_TE   - TE eigenvalues matrix (orders x ordersN)
    sphr.Xnl_TM   - TM eigenvalues matrix (orders x ordersN)
    sphr.AmE, sphr.BmE - TE normalization coefficients
    sphr.AmH, sphr.BmH - TM normalization coefficients


FUNCTIONS
---------

rootsPrint(a, k, epsi)
  Example function. Saves a sphere data structure and prints all TE and TM
  roots (Xnl_TE, Xnl_TM) for the given parameters.
  Parameters:
    a    - sphere radius (default: 6/k at lambda=600nm)
    k    - wave number (default: 2*pi/600e-9)
    epsi - sphere permittivity (default: 2.25)
  Example:
    import numpy as np
    lambda_ = 633e-9          # 633 nm wavelength
    k = 2 * np.pi / lambda_
    a = 5e-7                  # 500 nm radius
    epsi = 2.25               # permittivity (refractive index 1.5)
    rootsPrint(a, k, epsi)


saveSphr(l, n, a, k, Nindx, Nindx_bg, len_, type_)
  Creates and saves a sphere database file containing eigenvalues and
  normalization coefficients. Returns the sphere data structure.
  Parameters:
    l        - maximum angular order
    n        - maximum radial order
    a        - sphere radius
    k        - wave number in background medium
    Nindx    - refractive index of sphere interior
    Nindx_bg - refractive index of background medium
    len_     - grid resolution for numerical integration and display
    type_    - solver type string:
                 'GEN'      -> GENOME mode (saves as sphr_GENOME_*.mat)
                 'MIEPW'    -> Mie plane wave solution
                 'MIEPSIn'  -> Mie point source (inside)
                 'MIEPSOut' -> Mie point source (outside)
  Example:
    import numpy as np
    lambda_ = 0.633           # wavelength in micrometers
    k = 2 * np.pi / lambda_
    a = 0.5                   # 500 nm radius in micrometers
    l = 15                    # up to angular order 15
    n = 30                    # up to radial order 30
    Nindx = np.sqrt(2.25)     # sphere refractive index (n=1.5)
    Nindx_bg = 1.0            # background refractive index (air)
    len_ = 100                # grid resolution
    sphr = saveSphr(l, n, a, k, Nindx, Nindx_bg, len_, 'GEN')


loadSphr(l, n, a, k, Nindx, Nindx_bg, len_, name)
  Loads a saved sphere data structure from disk. Parameters must match
  exactly the values used when saveSphr was called.
  Parameters:
    l        - maximum angular order
    n        - maximum radial order
    a        - sphere radius
    k        - wave number
    Nindx    - refractive index of sphere interior
    Nindx_bg - refractive index of background medium
    len_     - grid resolution
    name     - file type: 'GEN', 'MIEPW', or 'MIEPS'
  Example:
    import numpy as np
    lambda_ = 0.633
    k = 2 * np.pi / lambda_
    a = 0.5
    Nindx = np.sqrt(2.25)
    Nindx_bg = 1.0
    sphr = loadSphr(15, 30, a, k, Nindx, Nindx_bg, 100, 'GEN')
    print(sphr.Xnl_TE)   # TE eigenvalues
    print(sphr.Xnl_TM)   # TM eigenvalues


saveManySphrsNew(Nindx_bg, radius)
  Saves sphere databases for an array of background refractive indices
  and sphere radii. Uses wavelength 633 nm and sphere permittivity 2.25.
  Internally calls saveSphr with l=15, n=30, len=100 for each combination.
  Parameters:
    Nindx_bg - array of background refractive indices
    radius   - array of sphere radii (in micrometers)
  Example:
    import numpy as np
    Nindx_bg = np.array([1.0, 1.33, 1.5])   # air, water, glass
    radius = np.array([0.3, 0.5, 0.7, 1.0]) # radii in micrometers
    saveManySphrsNew(Nindx_bg, radius)


calcEpiNL(sphr)
  Computes the TE and TM eigenvalues (Xnl_TE, Xnl_TM) for all angular
  orders l from 1 to sphr.orders. Calls disprootsTE and disprootsTM
  internally for each order.
  Parameters:
    sphr - sphere data structure (SphereGeometry with fields set)
  Returns:
    Xnl_TE - matrix of TE eigenvalues (orders x ordersN)
    Xnl_TM - matrix of TM eigenvalues (orders x ordersN)
  Example:
    sphr = SphereGeometry()
    sphr.k = 2 * np.pi / 0.633
    sphr.a = 0.5
    sphr.ep = 1.0
    sphr.epi = 2.25
    sphr.orders = 10
    sphr.ordersN = 20
    Xnl_TE, Xnl_TM = calcEpiNL(sphr)


disprootsepi2  (disprootsTE.py) - TE polarization root search
  Finds roots of the TE dispersion relation using the argument principle
  method. Used internally by calcEpiNL for each angular order l.
  The function is accessed via the disprootsTE module.
  Parameters:
    sphr   - sphere data structure; sphr.orders sets the angular order l
    nroots - number of radial roots to find
  Example:
    sphr = SphereGeometry()
    sphr.orders = 3    # angular order l=3
    sphr.ordersN = 10
    sphr.k = 2 * np.pi / 0.633
    sphr.a = 0.5
    sphr.ep = 1.0
    sphr.epi = 2.25
    roots_TE = disprootsTE.disprootsepi2(sphr, 10)


disprootsepi3  (disprootsTM.py) - TM polarization root search
  Finds roots of the TM dispersion relation using the argument principle
  method combined with a plasmonic root search. Used internally by
  calcEpiNL for each angular order l.
  Note: disprootsTM.py currently contains the original MATLAB source as a
  reference; manual Python translation is required before use.
  Parameters:
    sphr   - sphere data structure; sphr.orders sets the angular order l
    nroots - number of radial roots to find
  Example (once translated):
    sphr = SphereGeometry()
    sphr.orders = 3
    sphr.ordersN = 10
    sphr.k = 2 * np.pi / 0.633
    sphr.a = 0.5
    sphr.ep = 1.0
    sphr.epi = 2.25
    roots_TM = disprootsTM.disprootsepi3(sphr, 10)


normalizationCoeffCalc(sphr, mode)
  Computes the normalization coefficients (Anl for TE or TM modes).
  The 'mode' field selects polarization.
  Parameters:
    sphr - sphere data structure with Xnl_TE and Xnl_TM already populated
    mode - polarization: 'E' for TE, 'M' for TM
  Returns:
    norm - matrix of normalization coefficients (orders x ordersN)
  Example:
    # After calcEpiNL has been called to populate sphr.Xnl_TE and Xnl_TM:
    sphr.Xnl_TE, sphr.Xnl_TM = calcEpiNL(sphr)
    AmE = normalizationCoeffCalc(sphr, 'E')   # TE normalization
    AmH = normalizationCoeffCalc(sphr, 'M')   # TM normalization


PlotModesNew(Nindx_bg, radius)
  Plots the TE and TM eigenvalues as a function of ka (wave number times
  radius) for given background refractive indices and radii. Sphere data
  must be saved first using saveSphr or saveManySphrsNew.
  Parameters:
    Nindx_bg - array of background refractive indices
    radius   - array of sphere radii (in micrometers)
  Example:
    import numpy as np
    Nindx_bg = np.array([1.0])
    radius = np.linspace(0.1, 2.0, 50)   # 50 radii from 0.1 to 2.0 um
    # Save the spheres first:
    saveManySphrsNew(Nindx_bg, radius)
    # Then plot:
    PlotModesNew(Nindx_bg, radius)


plotbasinsphr(order, r, k, polarization, bg_Nindx, saveFig)
  Plots the dispersion relation in the complex epsilon plane for a given
  angular order l ('order'). Useful for visualizing attraction basins and
  root locations of the TE or TM dispersion function.
  Parameters:
    order      - angular order l (integer)
    r          - sphere radius
    k          - wave number
    polarization - 'E' for TE, 'M' for TM
    bg_Nindx   - background refractive index (optional, default 1.0)
    saveFig    - True/False, whether to save the figure to ../figures/
  Example:
    import numpy as np
    lambda_ = 0.633
    k = 2 * np.pi / lambda_
    r = 0.5                    # sphere radius in micrometers
    order = 3                  # angular order l=3
    plotbasinsphr(order, r, k, 'M', 1.0, False)   # TM polarization
    plotbasinsphr(order, r, k, 'E', 1.0, False)   # TE polarization
