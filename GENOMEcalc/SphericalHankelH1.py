# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def SphericalHankelH1(nu=None,z=None,*args,**kwargs):
    varargin = SphericalHankelH1.varargin
    nargin = SphericalHankelH1.nargin

    #SphericalHankelH1 is the spherical bessl function of the third kind
# nu - order of bessel function. nu must be a positive integer.
# z - value at which to evaluate.
    
    res=multiply(sqrt(pi / 2.0 / z),besselh(nu + 0.5,z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/SphericalHankelH1.m:6
    return res
    
if __name__ == '__main__':
    pass
    