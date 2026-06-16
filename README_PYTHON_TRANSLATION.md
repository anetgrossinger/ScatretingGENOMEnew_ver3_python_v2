# ScatteringGENOME Python Translation

This folder preserves the original ScatteringGENOME project directory structure, with MATLAB `.m` files translated to Python `.py` files. Non-code assets and data files were copied unchanged.

The first pass was generated with SMOP and then adjusted so the whole tree compiles under Python. Files that SMOP could not translate into syntactically valid Python were replaced with importable placeholders containing the original MATLAB source in `ORIGINAL_MATLAB_SOURCE`; those files raise `NotImplementedError` if executed.

Use the provided virtual environment for smoke checks:

```bash
/home/elio/dev/scattering_py_venv/bin/python -m compileall -q /home/elio/dev/ScatretingGENOMEnew_ver3_python_v2
PYTHONPATH=/home/elio/dev/ScatretingGENOMEnew_ver3_python_v2 /home/elio/dev/scattering_py_venv/bin/python smoke_test.py
```
