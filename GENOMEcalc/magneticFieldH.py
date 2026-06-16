# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def magneticFieldH(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,mode=None,rD=None,dD=None,*args,**kwargs):
    varargin = magneticFieldH.varargin
    nargin = magneticFieldH.nargin

    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:2
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:3
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:4
    if (mode == 'E'):
        ## Init
        ext=(r > sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:7
        xnl=sphr.Xnl_TE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:9
        rho=multiply(multiply(xnl / sphr.a,r),(logical_not(ext))) + multiply(dot(dot(sqrt(sphr.ep),r),sphr.k),ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:11
        xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:13
        ylm=Ylm(l,m,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:14
        #*xnl^2/(a*k)^2/sphr.ep
        coeff=(dot(- (xnl / sphr.a / sphr.k) / sqrt(sphr.ep),(logical_not(ext))) - ext) / sphr.mu / c / mu0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:17
        ## Result
        fnlDivR=Fnl(r,sphr,n,l,mode,ext) / rho
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:20
        dfnl=dFnl(r,sphr,n,l,mode,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:21
        Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:22
        intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:23
        R=(multiply(multiply(multiply(dot(- coeff,intRes),sqrt(dot(l,(l + 1)))),fnlDivR),ylm))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:24
        Th=(multiply(multiply(multiply(dot(- coeff,intRes),1j),xlmPhi),(fnlDivR + dfnl)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:25
        Phi=(multiply(multiply(multiply(dot(coeff,intRes),1j),xlmTh),(fnlDivR + dfnl)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:26
    else:
        ## Init
        R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:30
        ext=(r >= sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:31
        coeff=dot(dot(c,sphr.ep),epsi0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:33
        xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:34
        Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:36
        intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:37
        fnl=dot(Fnl(r,sphr,n,l,mode,ext),coeff)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:38
        Th=dot((multiply(xlmTh,fnl)),intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:39
        Phi=dot((multiply(xlmPhi,fnl)),intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/magneticFieldH.m:40
    
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    