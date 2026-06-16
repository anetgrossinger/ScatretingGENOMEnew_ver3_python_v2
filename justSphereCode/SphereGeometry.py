import copy as _copy

class SphereGeometry:
    """Sphere data structure for GENOME and Mie calculations."""

    def __init__(self):
        self.k       = None   # wave number
        self.a       = None   # sphere radius
        self.ep      = None   # background permittivity (Nindx_bg^2)
        self.epi     = None   # sphere permittivity (Nindx^2)
        self.mu      = 1.0    # background permeability
        self.mui     = 1.0    # sphere permeability
        self.orders  = None   # max angular order l
        self.ordersN = None   # max radial order n
        self.len     = 50     # grid resolution
        self.Xnl_TE  = None
        self.Xnl_TM  = None
        self.AmE     = None
        self.BmE     = None
        self.AmH     = None
        self.BmH     = None

    def __copy__(self):
        new = SphereGeometry()
        new.__dict__.update(self.__dict__)
        return new

    def __deepcopy__(self, memo):
        new = SphereGeometry()
        for k, v in self.__dict__.items():
            setattr(new, k, _copy.deepcopy(v, memo))
        return new
