# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integratePsi2lp(maxL=None,a=None,coeff1=None,coeff2=None,h=None,*args,**kwargs):
    varargin = integratePsi2lp.varargin
    nargin = integratePsi2lp.nargin

    x=linspace(a / h,a,h)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsi2lp.m:2
    res=zeros(maxL,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsi2lp.m:3
    for l in arange(1,maxL).reshape(-1):
        res[l]=trapz(x,multiply((multiply(dot(coeff1(l),x),DSphericalBesselJ(l - 1,dot(x,coeff1(l)))) + SphericalBesselJ(l - 1,dot(x,coeff1(l)))),(multiply(dot(coeff2(l),x),DSphericalBesselJ(l,dot(x,coeff2(l)))) + SphericalBesselJ(l,dot(x,coeff2(l))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/integratePsi2lp.m:5
    
    
    return res
    
if __name__ == '__main__':
    pass
    