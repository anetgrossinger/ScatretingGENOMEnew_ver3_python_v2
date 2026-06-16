# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def TMFieldNew(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,ext=None,*args,**kwargs):
    varargin = TMFieldNew.varargin
    nargin = TMFieldNew.nargin

    ## Input Check
    if l < m:
        R=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:4
        Th=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:5
        Phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:6
        return R,Th,Phi
    
    ## Init
    
    #if size(Xnl)>1
    xnl=sphr.Xnl_TM(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:12
    #else
#    xnl = Xnl;
#end
    rho=multiply(multiply(xnl / sphr.a,r),(logical_not(ext))) + multiply(dot(dot(sqrt(sphr.ep),r),sphr.k),ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:16
    xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:18
    ylm=Ylm(l,m,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:19
    coeff=dot(1 / (xnl / sphr.a / sqrt(sphr.ep)),(logical_not(ext))) + dot(1 / sphr.k,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:21
    # coeff = (sphr.k*sphr.a)/xnl*(~ext) + ext/sqrt(sphr.ep);
    
    ## Result
    fnlDivR=Fnl(r,sphr,n,l,'M',ext) / rho
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:26
    dfnl=dFnl(r,sphr,n,l,'M',ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:27
    R=multiply(multiply(dot(- coeff,sqrt(dot(l,(l + 1)))),fnlDivR),ylm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:28
    Th=multiply(multiply(multiply(- coeff,1j),xlmPhi),(fnlDivR + dfnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:29
    Phi=multiply(multiply(multiply(coeff,1j),xlmTh),(fnlDivR + dfnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNew.m:30
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    