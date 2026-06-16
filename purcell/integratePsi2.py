# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integratePsi2(maxL=None,a=None,coeff1=None,coeff2=None,h=None,*args,**kwargs):
    varargin = integratePsi2.varargin
    nargin = integratePsi2.nargin

    x=linspace(a / h,a,h)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsi2.m:2
    res=zeros(maxL,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsi2.m:3
    for l in arange(1,maxL).reshape(-1):
        res[l]=trapz(x,(multiply(dot(coeff1(l),x),DSphericalBesselJ(l,dot(x,coeff1(l)))) + SphericalBesselJ(l,dot(x,coeff1(l)))) ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsi2.m:5
    
    
    return res
    
if __name__ == '__main__':
    pass
    