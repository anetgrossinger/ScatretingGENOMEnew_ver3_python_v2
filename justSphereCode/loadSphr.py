"""Load saved sphere data, preserving complex-valued parameters."""
from pathlib import Path
import numpy as np
from scipy.io import loadmat

from .SphereGeometry import SphereGeometry
from .saveSphr import _file_token, _scalar


def _data_dir():
    return Path(__file__).resolve().parent.parent / "scripts" / "data" / "sphrs"


def _as_sphere(obj):
    s = SphereGeometry()
    if isinstance(obj, np.ndarray) and obj.shape == ():
        obj = obj.item()
    fields = [
        "k", "a", "ep", "epi", "mu", "mui", "orders", "ordersN", "len",
        "Xnl_TE", "Xnl_TM", "AmE", "BmE", "AmH", "BmH",
    ]
    for field in fields:
        if hasattr(obj, field):
            value = getattr(obj, field)
        elif isinstance(obj, np.void) and field in obj.dtype.names:
            value = obj[field]
        else:
            continue
        arr = np.asarray(value)
        if arr.shape == () or arr.size == 1 and field not in ("Xnl_TE", "Xnl_TM", "AmE", "BmE", "AmH", "BmH"):
            value = arr.reshape(()).item()
        setattr(s, field, value)
    s.orders = int(np.asarray(s.orders).item())
    s.ordersN = int(np.asarray(s.ordersN).item())
    s.len = int(np.asarray(s.len).item())
    for field in ("Xnl_TE", "Xnl_TM", "AmE", "BmE", "AmH", "BmH"):
        if hasattr(s, field):
            setattr(s, field, np.asarray(getattr(s, field), dtype=complex))
    return s


def loadSphr(l=None, n=None, a=None, k=None, Nindx=None, Nindx_bg=None, len_=None, name=None, mode=None):
    if l is None or n is None or a is None or k is None or Nindx is None or Nindx_bg is None or len_ is None:
        s = SphereGeometry()
        s.ep = 1
        s.mu = 1.0
        s.k = 1
        s.mui = 1
        s.a = 1
        s.epi = 2.25
        s.orders = 5
        s.ordersN = 10
        s.AmE = 1
        s.BmE = 0
        s.AmH = 1
        s.BmH = 0
        s.len = 50
        return s

    file_type = {
        "GEN": "sphr_GENOME",
        "MIEPS": "sphr_PS_MIE",
        "MIEPW": "sphr_PW_MIE",
    }.get(str(name), str(name))

    epi = _scalar(Nindx) ** 2
    ep = _scalar(Nindx_bg) ** 2
    data_dir = _data_dir()
    candidates = [
        data_dir / (f"{file_type}_n={int(n)}_l={int(l)}_m=1"
                    f"_r{_file_token(a)}_k{_file_token(k)}"
                    f"_eps{_file_token(epi)}_bgEps{_file_token(ep)}_grid{int(len_)}.mat"),
        # MATLAB's historical filename drops imag(eps) even when sphr.epi is complex.
        data_dir / (f"{file_type}_n={int(n)}_l={int(l)}_m=1"
                    f"_r{_file_token(a)}_k{_file_token(k)}"
                    f"_eps{float(np.real(epi)):g}_bgEps{float(np.real(ep)):g}_grid{int(len_)}.mat"),
    ]
    for path in candidates:
        if path.exists():
            mat = loadmat(path, squeeze_me=True, struct_as_record=False,
                          verify_compressed_data_integrity=False)
            s = _as_sphere(mat["sphr"])
            s.fileName = str(path)
            return s
    raise FileNotFoundError("Could not find sphere file. Tried:\n" + "\n".join(str(p) for p in candidates))
