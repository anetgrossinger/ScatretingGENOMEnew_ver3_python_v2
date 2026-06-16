# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def ylmYlmIntegration(maxL=None,maxM=None,*args,**kwargs):
    varargin = ylmYlmIntegration.varargin
    nargin = ylmYlmIntegration.nargin

    th=linspace(0,pi,1000)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmYlmIntegration.m:2
    res=zeros(maxM + 1,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmYlmIntegration.m:3
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,maxM).reshape(-1):
            coeff=dot(dot(- 2,pi),m) / sqrt(multiply(l,(l + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmYlmIntegration.m:6
            res[m + 1,l]=dot(coeff,trapz(th,multiply(Ylm(l,m,th,0),Ylm(l,m,th,0))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmYlmIntegration.m:7
    
    return res
    
if __name__ == '__main__':
    pass
    