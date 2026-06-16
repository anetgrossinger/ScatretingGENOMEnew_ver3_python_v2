# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def MOField(r=None,th=None,phi=None,sphr=None,l=None,m=None,epi=None,*args,**kwargs):
    varargin = MOField.varargin
    nargin = MOField.nargin

    #rho = sphr.k * sqrt(epiNL(l+1,n)/sphr.ep) .* r;
#if(ext ==1)
#    rho = k *r;
#else
#    rho = k *sqrt(epi) *r;
#end
    if (length(r) > 1):
        ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:9
    else:
        ext=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:11
    
    normalizationcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:13
    
    coeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:14
    
    plmcoeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:15
    
    # plmcoeff1 = sqrt(4*pi/(2*l+1)*factorial(l+m+1)/factorial(l-m-1)); # normalization coefficient for associated legendre ploynomial
#hankel
 #if(length(r)>1)
    rho=multiply(dot(dot(sphr.k,sqrt(epi)),r),(logical_not(ext))) + dot(dot(multiply(ext,r),sphr.k),sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:19
    
    resRH=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:21
    resThH=multiply(ext,(multiply(multiply(multiply(multiply(multiply(multiply(cos(dot(m,phi)),m),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),SphericalHankelH1(l,rho)),normalizationcoeff)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:23
    resPhiH=multiply(ext,(multiply(multiply(multiply(multiply(multiply(- sin(dot(m,phi)),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),SphericalHankelH1(l,rho)),normalizationcoeff)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:25
    #bessel
    
    resRJ=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:31
    resThJ=(multiply(multiply(multiply(multiply(multiply(multiply(cos(dot(m,phi)),m),coeff),plmcoeff) / sin(th),legendrePlm(l,m,cos(th))),SphericalBesselJ(l,rho)),normalizationcoeff))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:33
    resPhiJ=(multiply(multiply(multiply(multiply(multiply(- sin(dot(m,phi)),coeff),plmcoeff),(multiply(multiply(m,cot(th)),legendrePlm(l,m,cos(th))) + legendrePlm(l,m + 1,cos(th)))),SphericalBesselJ(l,rho)),normalizationcoeff))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MOField.m:35
    return resRJ,resThJ,resPhiJ,resRH,resThH,resPhiH
    
if __name__ == '__main__':
    pass
    