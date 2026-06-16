# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def dylmDylmSinIntegration(maxL=None,maxM=None,*args,**kwargs):
    varargin = dylmDylmSinIntegration.varargin
    nargin = dylmDylmSinIntegration.nargin

    l,m=meshgrid(arange(1,maxL),arange(0,maxM),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/dylmDylmSinIntegration.m:2
    res=multiply(((l - m) + m / (l + 1) / 2) / l,triu(ones(maxM + 1,maxL),- 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/dylmDylmSinIntegration.m:4
    return res
    
if __name__ == '__main__':
    pass
    