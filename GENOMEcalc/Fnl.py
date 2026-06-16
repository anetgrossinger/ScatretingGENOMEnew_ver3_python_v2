# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Fnl(r=None,sphr=None,n=None,l=None,mode=None,ext=None,*args,**kwargs):
    varargin = Fnl.varargin
    nargin = Fnl.nargin

    if (mode == 'E'):
        normce=sphr.AmE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:3
        xnl=sphr.Xnl_TE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:4
    else:
        normce=sphr.AmH(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:6
        xnl=sphr.Xnl_TM(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:7
    
    flatR,ra,rc=unique(r,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:10
    #flatR = r;
    coeffJH=multiply(SphericalBesselJ(l,xnl) / SphericalHankelH1(l,dot(dot(sphr.k,sphr.a),sqrt(sphr.ep))),SphericalHankelH1(l,dot(multiply(sphr.k,flatR),sqrt(sphr.ep))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:12
    rho=multiply(xnl,flatR) / sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:14
    # rho = xnl.* r./sphr.a;
# coeffJH = SphericalBesselJ(l,xnl)/SphericalHankelH1(l,sphr.k*sphr.a*sqrt(sphr.ep)).*DSphericalHankelH(l,sphr.k.*r*sqrt(sphr.ep));
    
    spbj=SphericalBesselJ(l,rho)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:18
    spbj=spbj(rc)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:20
    spbj=reshape(spbj,size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:21
    coeffJH=coeffJH(rc)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:22
    coeffJH=reshape(coeffJH,size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:23
    ## Result
    value=multiply((multiply((logical_not(ext)),spbj) + multiply(coeffJH,ext)),normce)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Fnl.m:25
    return value
    
if __name__ == '__main__':
    pass
    