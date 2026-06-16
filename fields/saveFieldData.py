"""Save field arrays in the same .mat layout used by the MATLAB saveFieldData.m."""
from pathlib import Path
import numpy as np
from scipy.io import savemat


def _sph2cart(azimuth, elevation, radius):
    x = radius * np.cos(elevation) * np.cos(azimuth)
    y = radius * np.cos(elevation) * np.sin(azimuth)
    z = radius * np.sin(elevation)
    return x, y, z


def _sph2cartvec(v, azimuth_deg, elevation_deg):
    # MATLAB sph2cartvec for a vector in [azimuth; elevation; radial] components.
    # The saveData PW path uses dD=[1,0,0] and rD=[..., 1e-5, pi/2], for which
    # this standard basis transform matches MATLAB's orientation metadata.
    az = np.deg2rad(float(np.real(azimuth_deg)))
    el = np.deg2rad(float(np.real(elevation_deg)))
    v = np.asarray(v, dtype=complex).reshape(3)
    e_az = np.array([-np.sin(az), np.cos(az), 0], dtype=complex)
    e_el = np.array([-np.sin(el)*np.cos(az), -np.sin(el)*np.sin(az), np.cos(el)], dtype=complex)
    e_r = np.array([np.cos(el)*np.cos(az), np.cos(el)*np.sin(az), np.sin(el)], dtype=complex)
    return v[0] * e_az + v[1] * e_el + v[2] * e_r


def _mapped_name(name):
    mapping = {
        "GENMD": ("scattering_field_MD_GENOME", 3),
        "GENGRN": ("incident_field_GRN_GENOME", 3),
        "GRN": ("incident_field_GRN", 3),
        "PLN": ("incident_field_PW", 2),
        "GENPSH": ("scattering_magnetic_field_PS_GENOME", -3),
        "GENPWH": ("scattering_magnetic_field_PW_GENOME", -3),
        "GENPS": ("scattering_field_PS_GENOME", 3),
        "GENPW": ("scattering_field_PW_GENOME", 3),
        "MIEPS": ("scattering_field_PS_MIE", 3),
        "MIEPW": ("scattering_field_PW_MIE", 3),
        "NUMGENPS": ("numerical_field_PS_GENOME", 3),
        "NUMGENPW": ("numerical_field_PW_GENOME", 3),
        "NUMMIEPS": ("numerical_field_PS_MIE", 3),
        "NUMMIEPW": ("numerical_field_PW_MIE", 3),
    }
    return mapping.get(str(name), (str(name), 2))


def saveFieldData(sphr, Ex, Ey, Ez, name, acN, acL, range_, dValue, rD, dD, serialNum):
    original_name = str(name)
    name, dim = _mapped_name(name)
    data_dir = Path(__file__).resolve().parent.parent / "scripts" / "data" / "mat"
    data_dir.mkdir(parents=True, exist_ok=True)

    range_ = np.asarray(range_, dtype=float).ravel()
    rD = np.asarray(rD, dtype=complex).ravel()
    dD = np.asarray(dD, dtype=complex).ravel()
    xD, yD, zD = _sph2cart(np.pi / 2 - rD[1], rD[2], rD[0])
    oD = _sph2cartvec([dD[1], dD[2], dD[0]], rD[2] * 180 / np.pi, (np.pi / 2 - rD[1]) * 180 / np.pi)
    details_base = (f"{original_name}_n={acN:g}_l={acL:g}"
                    f"_maxN={int(sphr.ordersN):g}_maxL={int(sphr.orders):g}"
                    f"_r={sphr.a:g}_k={sphr.k:g}"
                    f"_bgEps={sphr.ep:g}_sphrEps={np.real(sphr.epi):g}+i{np.imag(sphr.epi):g}"
                    f"_grid={sphr.len:d}_range={range_[0]:g},{range_[1]:g}_d={dValue:g}"
                    f"_direction=({float(np.real(oD[0])):g},{float(np.real(oD[1])):g},{float(np.real(oD[2])):g})"
                    f"_position=({float(np.real(xD)):g},{float(np.real(yD)):g},{float(np.real(zD)):g})")

    serialNum = int(serialNum)
    if dim < 0:
        real_path = data_dir / f"{name}_1sphrs_RealH{serialNum}.mat"
        imag_path = data_dir / f"{name}_1sphrs_ImagH{serialNum}.mat"
        savemat(real_path, {"details": details_base + "_RealH", "HxRe": np.real(Ex), "HyRe": np.real(Ey), "HzRe": np.real(Ez)})
        savemat(imag_path, {"details": details_base + "_ImagH", "HxIm": np.imag(Ex), "HyIm": np.imag(Ey), "HzIm": np.imag(Ez)})
    elif dim > 1:
        real_path = data_dir / f"{name}_1sphrs_Real{serialNum}.mat"
        imag_path = data_dir / f"{name}_1sphrs_Imag{serialNum}.mat"
        savemat(real_path, {"details": details_base + "_Real", "ExRe": np.real(Ex), "EyRe": np.real(Ey), "EzRe": np.real(Ez)})
        savemat(imag_path, {"details": details_base + "_Imag", "ExIm": np.imag(Ex), "EyIm": np.imag(Ey), "EzIm": np.imag(Ez)})
    else:
        real_path = data_dir / f"{name}_1sphrs_Real{serialNum}.mat"
        savemat(real_path, {"details": details_base + "_Real", "ExRe": np.real(Ex)})
    return str(real_path)
