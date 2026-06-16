import numpy as np
from scipy.special import jv, yv


def _findzero(n, x0, kind=1):
    """Refine a Bessel zero with Halley's method."""
    ITER_MAX = 100
    TOL_REL  = 1e4
    x = float(x0)
    for _ in range(ITER_MAX):
        if kind == 1:
            a, b = jv(n, x), jv(n + 1, x)
        else:
            a, b = yv(n, x), yv(n + 1, x)
        x2 = x * x
        denom = 2*b*b*x2 - a*b*x*(4*n + 1) + (n*(n + 1) + x2)*a*a
        if denom == 0:
            break
        err = 2*a*x*(n*a - b*x) / denom
        x -= err
        if abs(err) <= np.finfo(float).eps * abs(x) * TOL_REL:
            break
    return x


def besselzero(n, k, kind=1):
    """
    Return the first k positive zeros of J_n (kind=1) or Y_n (kind=2).

    Parameters
    ----------
    n    : Bessel order (can be non-integer, e.g. l + 0.5)
    k    : number of zeros requested
    kind : 1 for J_n, 2 for Y_n (default 1)
    """
    n = abs(float(n))
    k = int(k)

    if kind == 1:
        C = [
            [0.411557013144507,  0.999986723293410,  0.698028985524484,  1.06977507291468],
            [1.93395115137444,   1.00007656297072,  -0.805720018377132,  3.38764629174694],
            [5.40770803992613,   1.00093850589418,   2.66926179799040,  -0.174925559314932],
        ]
        E = [
            [0.335300369843979, 0.339671493811664],
            [0.456215294517928, 0.388380341189200],
            [0.429702214054531, 0.633480051735955],
        ]
    else:
        C = [
            [0.0795046982450635, 0.999998378297752,  0.890380645613825,  0.0270604048106402],
            [1.04502538172394,   1.00002054874161,  -0.437921325402985,  2.70113114990400],
            [3.72777931751914,   1.00035294977757,   2.68566718444899,  -0.112980454967090],
        ]
        E = [
            [0.335377217953294, 0.308720059086699],
            [0.434823025111322, 0.366245194174671],
            [0.398247585896959, 0.604770035236606],
        ]

    zeros = np.zeros(k)
    for i in range(min(k, 3)):
        ci, ei = C[i], E[i]
        x0 = ci[0] + ci[1]*n + ci[2]*(n + 1)**ei[0] + ci[3]*(n + 1)**ei[1]
        zeros[i] = _findzero(n, x0, kind)

    for i in range(3, k):
        x0 = 2*zeros[i - 1] - zeros[i - 2]
        zeros[i] = _findzero(n, x0, kind)

    return zeros
