# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def crossOfElectrical(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,mode=None,*args,**kwargs):
    varargin = crossOfElectrical.varargin
    nargin = crossOfElectrical.nargin

    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:2
    if (mode == 'E'):
        ## Init
        ext=(r > sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:5
        xnl=sphr.Xnl_TE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:7
        rho=multiply(multiply(xnl / sphr.a,r),(logical_not(ext))) + multiply(dot(dot(sqrt(sphr.ep),r),sphr.k),ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:9
        xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:11
        ylm=Ylm(l,m,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:12
        #*xnl^2/(a*k)^2/sphr.ep
        coeff=(dot(- (xnl / sphr.a / sphr.k ** 2 / sqrt(sphr.ep)),(logical_not(ext))) - ext / sphr.k) / sphr.mu / c
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:15
        fnlDivR=Fnl(r,sphr,n,l,mode,ext) / rho
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:18
        dfnl=dFnl(r,sphr,n,l,mode,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:19
        R=multiply(multiply(dot(- coeff,sqrt(dot(l,(l + 1)))),fnlDivR),ylm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:20
        Th=multiply(multiply(multiply(- coeff,1j),xlmPhi),(fnlDivR + dfnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:21
        Phi=multiply(multiply(multiply(coeff,1j),xlmTh),(fnlDivR + dfnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:22
    else:
        ## Init
        R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:25
        ext=(r >= sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:26
        epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:27
        xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:29
        fnl=dot(dot(Fnl(r,sphr,n,l,mode,ext) / c,sphr.ep),epsi0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:31
        Th=multiply(xlmTh,fnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:32
        Phi=multiply(xlmPhi,fnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/crossOfElectrical.m:33
    
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    