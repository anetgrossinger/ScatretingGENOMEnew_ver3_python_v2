# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integratePsiJ(maxL=None,a=None,coeff1=None,coeff2=None,h=None,*args,**kwargs):
    varargin = integratePsiJ.varargin
    nargin = integratePsiJ.nargin

    x=linspace(a / h,a,h)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsiJ.m:2
    res=zeros(maxL,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsiJ.m:3
    for l in arange(1,maxL).reshape(-1):
        res[l]=trapz(x,multiply((multiply(dot(coeff1(l),x),DSphericalBesselJ(l,dot(x,coeff1(l)))) + SphericalBesselJ(l,dot(x,coeff1(l)))),SphericalBesselJ(l,dot(x,coeff1(l)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsiJ.m:5
    
    return res
    
if __name__ == '__main__':
    pass
    