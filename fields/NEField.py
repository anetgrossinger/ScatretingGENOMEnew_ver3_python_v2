# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def NEField(r=None,th=None,phi=None,sphr=None,l=None,m=None,epi=None,*args,**kwargs):
    varargin = NEField.varargin
    nargin = NEField.nargin

    #rho = sphr.k * sqrt(epiNL(l+1,n)/sphr.ep) .* r;
#if(ext ==1)
    rho=dot(dot(sphr.k,r),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:4
    #else
#    rho = k *sqrt(epi) *r;
#end
    if (length(r) > 1):
        ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:9
    else:
        ext=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:11
    
    normalizationcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:13
    
    coeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:14
    
    plmcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:15
    
    # plmcoeff1 = sqrt(4*pi/(2*l+1)*factorial(l+m+1)/factorial(l-m-1)); # normalization coefficient for associated legendre ploynomial
# if(ext ==1)
    if (length(r) > 1):
        rho=multiply(dot(dot(sphr.k,sqrt(epi)),r),(logical_not(ext))) + dot(dot(multiply(ext,r),sphr.k),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:19
    
    resRH=multiply(ext,(multiply(multiply(multiply(multiply(dot(dot(l,(l + 1)),cos(dot(m,phi))),plmcoeff),legendrePlm(l,m,cos(th))),SphericalHankelH1(l,rho)) / rho,normalizationcoeff)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:21
    resPhiH=multiply(ext,(multiply(multiply(multiply(multiply(multiply(dot(- m,sin(dot(m,phi))),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),(SphericalHankelH1(l,rho) / rho + DSphericalHankelH(l,rho))),normalizationcoeff)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:23
    resThH=multiply(multiply(multiply(multiply(multiply(multiply(cos(dot(m,phi)),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),(SphericalHankelH1(l,rho) / rho + DSphericalHankelH(l,rho))),ext),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:25
    # else
    if (length(r) > 1):
        rho=multiply(dot(dot(sphr.k,sqrt(epi)),r),(logical_not(ext))) + dot(dot(multiply(ext,r),sphr.k),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:31
    
    resRJ=multiply(multiply(multiply(multiply(dot(dot(l,(l + 1)),cos(dot(m,phi))),plmcoeff),legendrePlm(l,m,cos(th))),SphericalBesselJ(l,rho)) / rho,normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:33
    resPhiJ=multiply(multiply(multiply(multiply(multiply(dot(- m,sin(dot(m,phi))),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),(SphericalBesselJ(l,rho) / rho + DSphericalBesselJ(l,rho))),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:35
    resThJ=multiply(multiply(multiply(multiply(multiply(cos(dot(m,phi)),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),(SphericalBesselJ(l,rho) / rho + DSphericalBesselJ(l,rho))),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NEField.m:37
    #end