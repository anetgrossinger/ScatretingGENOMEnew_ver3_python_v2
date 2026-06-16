# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def sphrdispTMk(sphr=None,k=None,*args,**kwargs):
    varargin = sphrdispTMk.varargin
    nargin = sphrdispTMk.nargin

    if nargin == 1:
        xnl=sphr.epi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:5
    
    l=sphr.orders
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:8
    # interior exterior arguments
# branch cut irrelevant
    kperp=dot(multiply(sphr.a,sphr.k),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:11
    xnl=dot(multiply(sphr.a,k),sqrt(sphr.epi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:12
    # equation ratios
    jrat=(1 + multiply(DSphericalBesselJ(l,xnl),xnl) / SphericalBesselJ(l,xnl)) / xnl ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:15
    hrat=(dot(kperp,DSphericalHankelH(l,kperp)) / SphericalHankelH1(l,kperp) + 1) / kperp ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:16
    
    detm=jrat - hrat
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTMk.m:20
    #newt = detm./detd;
    return detm
    
if __name__ == '__main__':
    pass
    