# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def MEField(r=None,th=None,phi=None,sphr=None,l=None,m=None,epi=None,*args,**kwargs):
    varargin = MEField.varargin
    nargin = MEField.nargin

    rho=multiply(dot(sphr.k,sqrt(sphr.ep)),r)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:3
    normalizationcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:4
    coeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:5
    
    plmcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:6
    
    # plmcoeff1 = sqrt(4*pi/(2*l+1)*factorial(l+m+1)/factorial(l-m-1)); # normalization coefficient for associated legendre ploynomial
    if (length(r) > 1):
        ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:9
        rho=(multiply(dot(dot(sphr.k,sqrt(epi)),r),(logical_not(ext))) + dot(dot(multiply(ext,r),sphr.k),sqrt(sphr.ep)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:10
    else:
        ext=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:12
    
    resRJ=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:14
    resThJ=multiply(multiply(multiply(multiply(multiply(dot(- m,sin(multiply(m,phi))),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),SphericalBesselJ(l,rho)),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:16
    resPhiJ=multiply(multiply(multiply(multiply(multiply(- cos(multiply(m,phi)),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),SphericalBesselJ(l,rho)),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:18
    #rho = sphr.k * r *sqrt(sphr.ep);
    
    resRH=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:25
    resThH=multiply(multiply(multiply(multiply(multiply(multiply(multiply(- m,ext),sin(multiply(m,phi))),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),SphericalHankelH1(l,rho)),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:27
    resPhiH=multiply(multiply(multiply(multiply(multiply(multiply(- ext,cos(multiply(m,phi))),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),SphericalHankelH1(l,rho)),normalizationcoeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MEField.m:29
    return resRJ,resThJ,resPhiJ,resRH,resThH,resPhiH
    
if __name__ == '__main__':
    pass
    