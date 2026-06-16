# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def NOField(r=None,th=None,phi=None,sphr=None,l=None,m=None,epi=None,*args,**kwargs):
    varargin = NOField.varargin
    nargin = NOField.nargin

    rho=dot(dot(sphr.k,r),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:2
    normalizationcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:4
    coeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:5
    
    plmcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:6
    
    # plmcoeff1 = sqrt(4*pi/(2*l+1)*factorial(l+m+1)/factorial(l-m-1)); # normalization coefficient for associated legendre ploynomial
    if (length(r) > 1):
        ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:9
        rho=multiply(dot(dot(sphr.k,sqrt(epi)),r),(logical_not(ext))) + dot(dot(multiply(ext,r),sphr.k),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:10
    else:
        ext=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:12
    
    resRJ=multiply(multiply(multiply(multiply(dot(dot(l,(l + 1)),sin(dot(m,phi))),plmcoeff),legendrePlm(l,m,cos(th))),SphericalBesselJ(l,rho)) / rho,normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:14
    resPhiJ=multiply(multiply(multiply(multiply(multiply(dot(cos(dot(m,phi)),m),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),(SphericalBesselJ(l,rho) / rho + DSphericalBesselJ(l,rho))),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:16
    resThJ=multiply(multiply(multiply(multiply(dot(sin(dot(m,phi)),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),(SphericalBesselJ(l,rho) / rho + DSphericalBesselJ(l,rho))),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:18
    #rho = sphr.k * r* sqrt(sphr.ep);
    
    resRH=multiply(multiply(multiply(multiply(multiply(dot(multiply(ext,l),(l + 1)),sin(dot(m,phi))),plmcoeff),legendrePlm(l,m,cos(th))),SphericalHankelH1(l,rho)) / rho,normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:25
    resPhiH=multiply(multiply(multiply(multiply(multiply(multiply(multiply(ext,cos(dot(m,phi))),m),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),(SphericalHankelH1(l,rho) / rho + DSphericalHankelH(l,rho))),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:27
    resThH=multiply(multiply(multiply(multiply(dot(multiply(ext,sin(dot(m,phi))),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),(SphericalHankelH1(l,rho) / rho + DSphericalHankelH(l,rho))),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/NOField.m:29
    return resRJ,resThJ,resPhiJ,resRH,resThH,resPhiH
    
if __name__ == '__main__':
    pass
    