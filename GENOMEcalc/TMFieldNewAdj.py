# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def TMFieldNewAdj(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,*args,**kwargs):
    varargin = TMFieldNewAdj.varargin
    nargin = TMFieldNewAdj.nargin

    ## Input Check
    if l < m:
        R=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:4
        Th=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:5
        Phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:6
        return R,Th,Phi
    
    ## Init
    ext=(r > sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:10
    #if size(Xnl)>1
    xnl=sphr.Xnl_TM(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:12
    #else
#    xnl = Xnl;
#end
    rho=multiply(multiply(xnl / sphr.a,r),(logical_not(ext))) + multiply(dot(dot(sqrt(sphr.ep),r),sphr.k),ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:16
    xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:18
    ylm=Ylm(l,m,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:19
    #coeff = 1/(xnl/sphr.a/sqrt(sphr.ep))*(~ext) + 1/sphr.k*ext;
    coeff=dot(dot(sphr.k,sphr.a) / xnl,(logical_not(ext))) + ext / sqrt(sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:22
    ## Result
    fnlDivR=Fnl(r,sphr,n,l,'M',ext) / rho
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:26
    dfnl=dFnl(r,sphr,n,l,'M',ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:27
    R=multiply(multiply(dot(- coeff,sqrt(dot(l,(l + 1)))),fnlDivR),conj(ylm))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:28
    Th=multiply(multiply(multiply(coeff,1j),conj(xlmPhi)),(fnlDivR + dfnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:29
    Phi=multiply(multiply(multiply(- coeff,1j),conj(xlmTh)),(fnlDivR + dfnl))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TMFieldNewAdj.m:30
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    