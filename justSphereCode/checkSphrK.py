# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkSphrK(l=None,n=None,a=None,k=None,Nindx=None,Nindx_bg=None,len_=None,type_=None,*args,**kwargs):
    varargin = checkSphrK.varargin
    nargin = checkSphrK.nargin

    # sphr = loadSphr(maxL,maxN,a,k,Nindx,len,type);
    o=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:3
    phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:4
    r=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:5
    c=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:6
    t=linspace(0,1,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:7
    expt=multiply(exp(dot(1j,phi)),(cos(multiply(dot(2.0,pi),t)) + multiply(multiply(1j,o),sin(multiply(dot(2.0,pi),t)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:8
    dexpt=dot(dot(multiply(exp(multiply(1j,phi)),(multiply(multiply(1j,o),cos(multiply(dot(2.0,pi),t))) + sin(multiply(dot(2.0,pi),t)))),2),pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:9
    
    z=c + multiply(r,expt)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:11
    xnl=copy(z)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:12
    epi=Nindx ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:14
    ep=Nindx_bg ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:15
    kperp=multiply(xnl / sqrt(epi),sqrt(ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:16
    
    bessj=SphericalBesselJ(l,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:19
    bessjm=SphericalBesselJ(l - 1,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:20
    bessjp=SphericalBesselJ(l + 1,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:21
    bessh=SphericalHankelH1(l,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:23
    besshm=SphericalHankelH1(l - 1,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:24
    besshp=SphericalHankelH1(l + 1,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:25
    besselDenumerator=multiply(xnl,(multiply(bessjm,bessjp) / bessj ** 2 - 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:27
    hankelDenumerator=dot(multiply(kperp,(multiply(besshm,besshp) / bessh ** 2 - 1)) / sqrt(epi),sqrt(ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:28
    besselNumerator=(l - multiply(bessjp / bessj,xnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:30
    hankelNumerator=(l - multiply(besshp / bessh,kperp))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:31
    
    # hankelDenumerator = (l./kperp.* bessh - besshp)/sqrt(epi)*sqrt(ep);
    
    # besselNumerator = bessj;
    # hankelNumerator = bessh;
    
    diff1=besselDenumerator - hankelDenumerator
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:40
    d=diff(z)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:41
    diff2=diff(besselNumerator - hankelNumerator) / d
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/checkSphrK.m:42
    return diff1,diff2
    
if __name__ == '__main__':
    pass
    