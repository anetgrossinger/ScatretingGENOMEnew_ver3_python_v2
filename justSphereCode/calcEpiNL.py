import numpy as np
from .disprootsTE import disprootsTE
from .disprootsTM import disprootsTM


def calcEpiNL(sphr):
    """
    Compute TE and TM eigenvalues for all angular orders l = 1 .. sphr.orders.

    Returns
    -------
    Xnl_TE : (orders, ordersN) array
    Xnl_TM : (orders, ordersN) array
    """
    maxL    = int(sphr.orders)
    ordersN = int(sphr.ordersN)

    Xnl_TE = np.ones((maxL, ordersN), dtype=complex)
    Xnl_TM = np.ones((maxL, ordersN), dtype=complex)

    import copy
    for l in range(1, maxL + 1):
        sphr_l         = copy.copy(sphr)
        sphr_l.orders  = l
        Xnl_TE[l - 1, :] = disprootsTE(sphr_l, ordersN)
        Xnl_TM[l - 1, :] = disprootsTM(sphr_l, ordersN)

    return Xnl_TE, Xnl_TM
