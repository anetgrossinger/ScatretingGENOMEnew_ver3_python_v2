# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def sphrdispepinewtTMk(xnl=None,sphr=None,*args,**kwargs):
    varargin = sphrdispepinewtTMk.varargin
    nargin = sphrdispepinewtTMk.nargin

    # evaluates ratio of dispersion relation and its derivative 
# for sphere epsilon as variable
    
    # set epi if not provided
# if nargin == 1
#   xnl = sphr.epi;
# end
    l=sphr.orders
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:10
    # interior exterior arguments
# branch cut irrelevant
    kperp=multiply(xnl / sphr.epi,sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:13
    # scaled bessel functions
    bessj=SphericalBesselJ(l,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:17
    #bessjm = SphericalBesselJ(l-1, xnl);
    bessjp=SphericalBesselJ(l + 1,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:19
    bessh=SphericalHankelH1(l,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:21
    # besshm = SphericalHenkelH(l-1, kperp);
    besshp=SphericalHankelH1(l + 1,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:23
    hankelpart=(multiply(kperp,DSphericalHankelH(l,kperp)) / SphericalHankelH1(l,kperp) + 1) / kperp ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:25
    newt=(multiply(multiply(xnl,bessj),(multiply(- (1 + l - multiply(hankelpart,xnl ** 2)),bessj) + multiply(xnl,bessjp)))) / (multiply((2 + dot(2,l) + xnl ** 2),bessj ** 2) - multiply(multiply(multiply((dot(2,l) + 3),xnl),bessj),bessjp) + dot(xnl ** 2.0,bessjp ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTMk.m:28
    return newt
    
if __name__ == '__main__':
    pass
    