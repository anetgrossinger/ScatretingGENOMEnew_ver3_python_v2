# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def dFnl(r=None,sphr=None,n=None,l=None,mode=None,ext=None,*args,**kwargs):
    varargin = dFnl.varargin
    nargin = dFnl.nargin

    if (mode == 'E'):
        normce=sphr.AmE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:3
        xnl=sphr.Xnl_TE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:4
    else:
        normce=sphr.AmH(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:6
        xnl=sphr.Xnl_TM(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:7
    
    flatR,ra,rc=unique(r,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:10
    #flatR = r;
    coeffJH=multiply(SphericalBesselJ(l,xnl) / SphericalHankelH1(l,dot(dot(sphr.k,sphr.a),sqrt(sphr.ep))),DSphericalHankelH(l,dot(multiply(sphr.k,flatR),sqrt(sphr.ep))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:12
    rho=multiply(xnl,flatR) / sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:14
    # rho = xnl.* r./sphr.a;
# coeffJH = SphericalBesselJ(l,xnl)/SphericalHankelH1(l,sphr.k*sphr.a*sqrt(sphr.ep)).*DSphericalHankelH(l,sphr.k.*r*sqrt(sphr.ep));
    
    spbj=DSphericalBesselJ(l,rho)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:18
    spbj=spbj(rc)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:20
    spbj=reshape(spbj,size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:21
    coeffJH=coeffJH(rc)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:22
    coeffJH=reshape(coeffJH,size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:23
    # rho = xnl.* r./sphr.a;
# coeffJH = SphericalBesselJ(l,xnl)/SphericalHankelH1(l,sphr.k*sphr.a*sqrt(sphr.ep)).*DSphericalHankelH(l,sphr.k.*r*sqrt(sphr.ep));
# 
# spbj = DSphericalBesselJ(l,rho);#*xnl./sphr.a;
    
    ## Result
    value=multiply((multiply((logical_not(ext)),spbj) + multiply(coeffJH,ext)),normce)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dFnl.m:32
    return value
    
if __name__ == '__main__':
    pass
    