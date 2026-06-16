# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def DSphericalHankelH(l=None,r=None,*args,**kwargs):
    varargin = DSphericalHankelH.varargin
    nargin = DSphericalHankelH.nargin

    #DSphericalBesselJ calculate the first derivative of a spherical bessel
#function of the third kind at point r of order l.
#res = -1./(2.*r).*SphericalHankelH1(l,r) + 0.5*(SphericalHankelH1(l-1,r) - SphericalHankelH1(l+1,r) );
    res=SphericalHankelH1(l - 1,r) - multiply((l + 1) / r,SphericalHankelH1(l,r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/DSphericalHankelH.m:5
    return res
    
if __name__ == '__main__':
    pass
    