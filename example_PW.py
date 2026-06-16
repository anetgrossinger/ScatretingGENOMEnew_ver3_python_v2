"""Example: save GENOME plane-wave scattering data for a complex-index sphere."""
from scripts.saveData import saveData
from fields.displayFieldData import displayFieldData


if __name__ == '__main__':
    # Same physical data family used in example_sphere.py, but with a small
    # grid/order count so the Python and MATLAB PW save paths can be compared
    # quickly and exactly.
    accL = 12
    accN = 20
    maxL = 25
    maxN = 20

    saveData(
        len_=50,
        flag='PW',
        toCreateSphr=True,
        accL=accL,
        accN=accN,
        maxL=maxL,
        maxN=maxN,
        lambda_=633e-9,
        # permittivity=0.18 + 3.43j,
        permittivity=2.25,
        radius=2e-6,
        range_=[-4e-6, 4e-6],
        bg_Nindx=1.0,
    )

    # Display/load the saved result using the sphere database order
    # (maxL/maxN), not the convergence/truncation order (accL/accN).
    displayFieldData('GENPW', 1, 'Re', maxL, maxN, True, True, [1e-1, 3e-1, 5e-1])
    displayFieldData('GENPW', 1, 'Im', maxL, maxN, True, True, [4e-1, 5e-1, 5e-1])
