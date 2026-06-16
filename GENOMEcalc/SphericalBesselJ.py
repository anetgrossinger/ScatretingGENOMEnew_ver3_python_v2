# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def SphericalBesselJ(nu=None,z=None,*args,**kwargs):
    varargin = SphericalBesselJ.varargin
    nargin = SphericalBesselJ.nargin

    #SphericalBesselJ is the spherical bessl function of the first kind
# nu - order of bessel function. nu must be a positive integer.
# z - value at which to evaluate.
    
    res=multiply(sqrt(pi / 2.0 / z),besselj(nu + 0.5,z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/SphericalBesselJ.m:6
    return res
    
if __name__ == '__main__':
    pass
    