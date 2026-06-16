# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def sphrdispTEk(sphr=None,k=None,*args,**kwargs):
    varargin = sphrdispTEk.varargin
    nargin = sphrdispTEk.nargin

    if nargin == 1:
        xnl=sphr.epi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:5
    
    l=sphr.orders
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:8
    # interior exterior arguments
# branch cut irrelevant
    kperp=multiply(multiply(sphr.a,k),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:11
    xnl=multiply(multiply(sphr.a,k),sqrt(sphr.epi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:12
    # equation ratios
    jrat=multiply(DSphericalBesselJ(l,xnl),xnl) / SphericalBesselJ(l,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:15
    hrat=dot(DSphericalHankelH(l,kperp) / SphericalHankelH1(l,kperp),kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:16
    
    detm=jrat - hrat
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispTEk.m:21
    #newt = detm./detd;