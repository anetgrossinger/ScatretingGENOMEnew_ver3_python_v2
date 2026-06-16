# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def TEFieldNewAdj(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,*args,**kwargs):
    varargin = TEFieldNewAdj.varargin
    nargin = TEFieldNewAdj.nargin

    R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:2
    ## Input Check
    if l < m:
        Th=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:5
        Phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:6
        return R,Th,Phi
    
    ## Init
#if size(Xnl)>1
#   xnl = sphr.Xnl_TE(l,n);
# else
#     xnl = Xnl;
# end
    ext=(r >= sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:15
    
    xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:18
    ## Result
    fnl=Fnl(r,sphr,n,l,'E',ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:22
    Th=multiply(conj(xlmTh),fnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:23
    Phi=multiply(conj(xlmPhi),fnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNewAdj.m:24
    #Th  = xlmTh.*ext  + xlmTh.*(~ext);
#Phi = xlmPhi.*ext + xlmPhi.*(~ext);
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    