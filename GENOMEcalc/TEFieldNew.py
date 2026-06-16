# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def TEFieldNew(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,ext=None,*args,**kwargs):
    varargin = TEFieldNew.varargin
    nargin = TEFieldNew.nargin

    R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:2
    ## Input Check
    if l < m:
        Th=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:5
        Phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:6
        return R,Th,Phi
    
    ## Init
#if size(epiNL)>1
#    xnl = sphr.Xnl_TE(l,n);
# else
#     xnl = Xnl;
# end
#ext = (r>=sphr.a);
    
    #resR = zeros(size(r));
    xlmTh,xlmPhi=Xlm(th,phi,l,m,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:18
    ## Result
    fnl=Fnl(r,sphr,n,l,'E',ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:22
    Th=multiply(xlmTh,fnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:23
    Phi=multiply(xlmPhi,fnl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/TEFieldNew.m:24
    #Th  = xlmTh.*ext  + xlmTh.*(~ext);
#Phi = xlmPhi.*ext + xlmPhi.*(~ext);
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    