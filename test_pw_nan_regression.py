"""Regression tests for GENOME plane-wave all-NaN output."""

from pathlib import Path
import shutil
import sys

import numpy as np
from scipy.io import loadmat

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from justSphereCode.saveSphr import saveSphr
from scripts.saveData import saveData

SPHERE_FILE = PROJECT_ROOT / "scripts" / "data" / "sphrs" / "sphr_GENOME_n=20_l=25_m=1_r2e-06_k9.92604e+06_eps2.25_bgEps1_grid50.mat"
REAL_FIELD_FILE = PROJECT_ROOT / "scripts" / "data" / "mat" / "scattering_field_PW_GENOME_1sphrs_Real1.mat"
IMAG_FIELD_FILE = PROJECT_ROOT / "scripts" / "data" / "mat" / "scattering_field_PW_GENOME_1sphrs_Imag1.mat"


def test_save_sphr_genome_has_no_zero_or_nan_tm_roots_for_pw_example(tmp_path):
    backup = tmp_path / SPHERE_FILE.name
    if SPHERE_FILE.exists():
        shutil.copy2(SPHERE_FILE, backup)
    try:
        saveSphr(25, 20, 2e-6, 2 * np.pi / 633e-9, 1.5, 1.0, 50, "GEN")
        mat = loadmat(SPHERE_FILE, squeeze_me=True, struct_as_record=False)
        sphr = mat["sphr"]
        for field_name in ("Xnl_TM", "AmH", "BmH"):
            values = np.asarray(getattr(sphr, field_name))
            assert np.isfinite(values).all(), field_name
        assert not np.any(np.asarray(sphr.Xnl_TM) == 0)
    finally:
        if backup.exists():
            shutil.copy2(backup, SPHERE_FILE)


def test_pw_example_saved_fields_are_not_all_nan():
    saveData(
        len_=50,
        flag="PW",
        toCreateSphr=True,
        accL=12,
        accN=20,
        maxL=25,
        maxN=20,
        lambda_=633e-9,
        permittivity=2.25,
        radius=2e-6,
        range_=[-4e-6, 4e-6],
        bg_Nindx=1.0,
    )

    for path, names in (
        (REAL_FIELD_FILE, ("ExRe", "EyRe", "EzRe")),
        (IMAG_FIELD_FILE, ("ExIm", "EyIm", "EzIm")),
    ):
        mat = loadmat(path)
        for name in names:
            values = np.asarray(mat[name])
            assert np.isfinite(values).any(), f"{name} in {path.name} is all NaN"
