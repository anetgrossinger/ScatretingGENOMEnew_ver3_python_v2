# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def sphrdispepinewtTEk(xnl=None,sphr=None,*args,**kwargs):
    varargin = sphrdispepinewtTEk.varargin
    nargin = sphrdispepinewtTEk.nargin

    # evaluates ratio of dispersion relation and its derivative 
# for sphere epsilon as variable
    
    # set epi if not provided
# if nargin == 1
#   xnl = sphr.epi;
# end
    l=sphr.orders
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:10
    # interior exterior arguments
# branch cut irrelevant
    kperp=multiply(xnl / sqrt(sphr.epi),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:13
    # scaled bessel functions
    bessj=SphericalBesselJ(l,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:16
    bessjm=SphericalBesselJ(l - 1,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:17
    bessjp=SphericalBesselJ(l + 1,xnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:18
    bessh=SphericalHankelH1(l,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:20
    besshm=SphericalHankelH1(l - 1,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:21
    besshp=SphericalHankelH1(l + 1,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:22
    besselDenumerator=multiply(xnl,(multiply(bessjm,bessjp) / bessj ** 2 - 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:24
    hankelDenumerator=dot(multiply(kperp,(multiply(besshm,besshp) / bessh ** 2 - 1)) / sqrt(sphr.epi),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:25
    besselNumerator=(l - multiply(bessjp / bessj,xnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:27
    hankelNumerator=(l - multiply(besshp / bessh,kperp))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:28
    # hankelpart = DSphericalHankelH(l,kperp)./SphericalHankelH1(l, kperp).*kperp;
    
    # newt = (bessh.*bessj.*((hankelpart-l).*bessj+xnl.*bessjp))./(xnl.*bessj.^2 - (2*l+1).*bessj.*bessjp+xnl.*bessjp.^2 + kperp.*bessh.^2 - (2*l+1).*bessh.*besshp+kperp.*besshp.^2);
    newt=(besselNumerator - hankelNumerator) / (besselDenumerator - hankelDenumerator)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/sphrdispepinewtTEk.m:33
    return newt
    
if __name__ == '__main__':
    pass
    