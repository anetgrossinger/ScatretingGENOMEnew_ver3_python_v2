#!/usr/bin/env python3
from pathlib import Path
import py_compile

ROOT = Path(__file__).resolve().parent
count = 0
for p in ROOT.rglob('*.py'):
    if '__pycache__' in p.parts:
        continue
    py_compile.compile(str(p), doraise=True)
    count += 1
print(f'compile_ok {count} python files')

# Import a few core translated modules to verify runtime dependencies resolve.
import GENOMEcalc.SphericalBesselJ
import GENOMEcalc.SphericalHankelH1
import GENOMEcalc.Ylm
import fields.myCart2sphr
print('core_imports_ok')
