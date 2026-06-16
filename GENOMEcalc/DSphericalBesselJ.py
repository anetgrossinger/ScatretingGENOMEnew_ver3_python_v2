# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def DSphericalBesselJ(l=None,r=None,*args,**kwargs):
    varargin = DSphericalBesselJ.varargin
    nargin = DSphericalBesselJ.nargin

    #DSphericalBesselJ calculate the first derivative of a spherical bessel
#function of the first kind at point r of order l.
#res = -SphericalBesselJ(l,r)./(2.*r) + 0.5*(SphericalBesselJ(l-1,r) - SphericalBesselJ(l+1,r) );
    res=(SphericalBesselJ(l - 1,r) - multiply((l + 1) / r,SphericalBesselJ(l,r)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/DSphericalBesselJ.m:5
    return res
    
if __name__ == '__main__':
    pass
    