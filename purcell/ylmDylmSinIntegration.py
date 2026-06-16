# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def ylmDylmSinIntegration(maxL=None,maxM=None,*args,**kwargs):
    varargin = ylmDylmSinIntegration.varargin
    nargin = ylmDylmSinIntegration.nargin

    #[l,m] = meshgrid(1:maxL,0:maxM);
    #coeff = -2i*pi/sqrt(l.*(l+1)).*triu(ones(maxL,maxM+1),-1);
    th=linspace(1 / 1000,pi,1000)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmDylmSinIntegration.m:4
    res=zeros(maxM + 1,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmDylmSinIntegration.m:5
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,maxM).reshape(-1):
            coeff=dot(dot(- 2,pi),1j) / sqrt(multiply(l,(l + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmDylmSinIntegration.m:8
            res[m + 1,l]=dot(coeff,trapz(th,multiply((multiply(Ylm(l,m,th,0),dYlm(l - 1,m,th,0))),sin(th))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/ylmDylmSinIntegration.m:9
    
    return res
    
if __name__ == '__main__':
    pass
    