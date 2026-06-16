# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def sphrdispTM2(sphr=None,eps_nl=None,*args,**kwargs):
    varargin = sphrdispTM2.varargin
    nargin = sphrdispTM2.nargin

    if nargin == 1:
        eps_nl=sqrt(sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:4
    
    l=sphr.orders
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:7
    # interior exterior arguments
# branch cut irrelevant
    ak=multiply(sphr.a,sphr.k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:10
    kperp=dot(sqrt(sphr.ep),ak)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:11
    # equation ratios
    jrat=(1 + dot(multiply(DSphericalBesselJ(l,dot(sqrt(eps_nl),ak)),sqrt(eps_nl)),ak) / SphericalBesselJ(l,dot(sqrt(eps_nl),ak))) / eps_nl / ak ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:15
    hrat=(dot(kperp,DSphericalHankelH(l,kperp)) / SphericalHankelH1(l,kperp) + 1) / kperp ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:16
    
    detm=jrat - hrat
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/sphrdispTM2.m:20
    #newt = detm./detd;
    return detm,hrat
    
if __name__ == '__main__':
    pass
    