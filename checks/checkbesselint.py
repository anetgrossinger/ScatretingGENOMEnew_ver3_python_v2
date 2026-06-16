# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkbesselint(*args,**kwargs):
    varargin = checkbesselint.varargin
    nargin = checkbesselint.nargin

    a=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:2
    maxL=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:3
    l=transpose(arange(1,maxL))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:4
    coeff=dot((arange(1,maxL)).T,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:5
    res1=integratePsi2(maxL,a,coeff,coeff,1000) + multiply(multiply(l,(l + 1)),integrateJ2(maxL,a,coeff,coeff,1000))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:6
    #normA = sphr.a.^3./xnl.^2;
    res2=dot(a / 2,(psitag(l,dot(coeff,a)) ** 2 + psi(l,dot(coeff,a)) ** 2 - multiply(multiply(l,(l + 1)),SphericalBesselJ(l,dot(coeff,a)) ** 2) + multiply(psitag(l,dot(coeff,a)),SphericalBesselJ(l,dot(coeff,a)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:8
    diff=res1 / res2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:10
    return diff
    
if __name__ == '__main__':
    pass
    
    
@function
def psi(n=None,p=None,*args,**kwargs):
    varargin = psi.varargin
    nargin = psi.nargin

    res=multiply(p,SphericalBesselJ(n,p))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:14
    return res
    
if __name__ == '__main__':
    pass
    
    
@function
def psitag(n=None,p=None,*args,**kwargs):
    varargin = psitag.varargin
    nargin = psitag.nargin

    res=SphericalBesselJ(n,p) + multiply(dot(0.5,p),(- (SphericalBesselJ(n,p) / p) + SphericalBesselJ(- 1 + n,p) - SphericalBesselJ(1 + n,p)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkbesselint.m:18
    return res
    
if __name__ == '__main__':
    pass
    