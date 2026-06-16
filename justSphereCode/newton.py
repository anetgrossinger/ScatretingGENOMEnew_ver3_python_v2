import numpy as np


def newton(fn, init, trustr, *args):
    """
    Newton's method for a single root starting from init.

    fn(x, *args) must return f(x)/f'(x) (the Newton ratio / step).

    Returns
    -------
    root    : refined root (complex scalar)
    iternum : number of iterations taken (40 means did not converge)
    """
    TOL_STOP = 1e-14
    TOL_WARN = 1e-10
    ITER_LIM = 40

    x = complex(init)
    diff = np.inf
    n = 0
    while True:
        step = fn(x, *args)
        root = x - step
        diff = abs(root - x) / (abs(x) + 1e-300)
        if diff < TOL_STOP:
            break
        if n >= ITER_LIM:
            break
        x = root
        n += 1

    if not np.isfinite(root):
        return 0.0 + 0j, n

    if trustr != np.inf and abs(root - init) > trustr:
        return 0.0 + 0j, 40

    if n >= ITER_LIM and diff > TOL_WARN:
        return 0.0 + 0j, n

    return root, n
