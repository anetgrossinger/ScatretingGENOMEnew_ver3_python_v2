# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def purcellIntegration(sphr=None,maxN=None,maxL=None,dOrien=None,h=None,*args,**kwargs):
    varargin = purcellIntegration.varargin
    nargin = purcellIntegration.nargin

    res=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:2
    
    ylmYlmSin=triu(ones(maxL + 1,maxL),- 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:5
    ylmYlm=ylmYlmIntegration(maxL,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:6
    
    ylm2DivSin=ylm2DivSinIntegration(maxL,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:8
    dylmDylmSin=dylmDylmSinIntegration(maxL,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:9
    
    # ylmDylmSinD =  ylmDylmSinIntegrationD(maxL,maxL);  # l and l+1
    coeffTE=(sphr.epi - sphr.ep) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:12
    coeffTM=(sphr.epi - sphr.ep) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:13
    
    # xnlTM =  sphr.Xnl_TM(2:(maxL+1),:);
    
    l=(arange(1,maxL)).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:18
    normA=dot(sphr.a ** 2.0 / sphr.Xnl_TM ** 2.0,(sphr.a ** 2.0 / sphr.Xnl_TM ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:19
    
    for n in arange(1,maxN).reshape(-1):
        #radial vector 1xl
        j2r2TE=coeffTE(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:24
        # j2r2TM = integrateJ2R2(maxL,sphr.a,sphr.k,sphr.k*sphr.Xnl_TM).*sphr.AmH(:,n).*coeffTM(:,n);
        j2=multiply(dot(multiply(multiply((multiply(l,(l + 1))),integrateJ2(maxL,sphr.a,sphr.Xnl_TM(l,n) / sphr.a,sphr.Xnl_TM(l,n) / sphr.a,h)),sphr.AmH(l,n) ** 2.0),normA(l,n)),coeffTM(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:28
        psi2=multiply(dot(multiply(integratePsi2(maxL,sphr.a,sphr.Xnl_TM(l,n) / sphr.a,sphr.Xnl_TM(l,n) / sphr.a,h),sphr.AmH(l,n) ** 2.0),normA(l,n)),coeffTM(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:29
        psiJ=multiply(dot(multiply(integratePsiJ(maxL,sphr.a,sphr.Xnl_TM(l,n) / sphr.a,sphr.Xnl_TM(l,n) / sphr.a,h),sphr.AmH(l,n) ** 2.0),normA(l,n)),coeffTM(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:30
        #psilpJ = sqrt(l.*(l-1)).*integratePsilpJ(maxL,sphr.a,xnlTM(l,n)/sphr.a,sphr.Xnl_TM(l,n)/sphr.a,h).*sphr.AmH(l,n).*sphr.AmH(2:maxL+1,n).*normAlp(l,n).*coeffTM(l,n);
        #psi2lp = integratePsi2lp(maxL,sphr.a,xnlTM(l,n)/sphr.a,sphr.Xnl_TM(l,n)/sphr.a,h).*sphr.AmH(l,n).*sphr.AmH(2:maxL+1,n).*normAlp(l,n).*coeffTM(l,n);
        #TE part
        tmp=dot((dot(dOrien(2,2),ylm2DivSin) + dot(dOrien(3,3),dylmDylmSin)),j2r2TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:36
        # + ((dOrien(3,2) + dOrien(3,2))*ylmDylm)*j2r2TElp; # l and l+1;
        res=res + dot(sum(tmp(arange(2,end()))),2) + tmp(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:38
        tmp1=dot(dot(dOrien(1,1),ylmYlmSin(arange(),arange(2,maxL))),j2(arange(2,maxL)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:41
        tmp2=dot(dot(dOrien(2,2),dylmDylmSin(arange(),arange(2,maxL))),psi2(arange(2,maxL)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:42
        tmp3=dot(dot(dOrien(3,3),ylm2DivSin(arange(),arange(2,maxL))),psi2(arange(2,maxL)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:43
        #tmp = dOrien(1,1)*ylmYlmSin*j2 + (dOrien(1,3) + dOrien(3,1))*ylmYlm*psiJ + dOrien(2,2)*dylmDylmSin*psi2 + dOrien(3,3)*ylm2DivSin*psi2;#...
             #+ dOrien(1,2)*ylmDylmSin*psiJlp + dOrien(2,1)*ylmDylmSinD*psilpJ + (dOrien(3,2) + dOrien(2,3))*ylmDylm*psi2lp;
        tmp=tmp1 + tmp2 + tmp3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:47
        res=res + dot(sum(tmp(arange(1,end()))),2) + tmp(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/purcellIntegration.m:48
    
    return res
    
if __name__ == '__main__':
    pass
    