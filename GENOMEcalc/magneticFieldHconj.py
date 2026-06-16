# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def magneticFieldHconj(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,mode=None,*args,**kwargs):
    varargin = magneticFieldHconj.varargin
    nargin = magneticFieldHconj.nargin

    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:2
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:3
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:4
    if (mode == 'E'):
        ## Init
        ext=(r > sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:7
        xnl=sphr.Xnl_TE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:9
        rho=multiply(multiply(xnl / sphr.a,r),(logical_not(ext))) + multiply(dot(dot(sqrt(sphr.ep),r),sphr.k),ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:11
        xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:13
        ylm=Ylm(l,m,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:14
        #*xnl^2/(a*k)^2/sphr.ep
        coeff=(dot(- (xnl / sphr.a / sphr.k / sqrt(sphr.ep)),(logical_not(ext))) - ext) / sphr.mu / c / mu0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:17
        fnlDivR=Fnl(r,sphr,n,l,mode,ext) / rho
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:20
        dfnl=dFnl(r,sphr,n,l,mode,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:21
        R=conj(multiply(multiply(multiply(- coeff,sqrt(dot(l,(l + 1)))),fnlDivR),ylm))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:22
        Th=conj(multiply(multiply(multiply(- coeff,1j),xlmPhi),(fnlDivR + dfnl)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:23
        Phi=conj(multiply(multiply(multiply(coeff,1j),xlmTh),(fnlDivR + dfnl)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:24
    else:
        ## Init
        R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:27
        ext=(r >= sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:28
        coeff=dot(dot(c,sphr.ep),epsi0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:30
        xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:31
        fnl=dot(Fnl(r,sphr,n,l,mode,ext),coeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:33
        Th=conj(multiply(xlmTh,fnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:34
        Phi=conj(multiply(xlmPhi,fnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldHconj.m:35
    
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    