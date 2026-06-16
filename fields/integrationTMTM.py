# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integrationTMTM(E0=None,maxL=None,a=None,coeff1=None,coeff2=None,*args,**kwargs):
    varargin = integrationTMTM.varargin
    nargin = integrationTMTM.nargin

    #planeWaveTE
    
    fac=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrationTMTM.m:4
    
    res=multiply(fac,integrateJ2((arange(1,maxL)).T,a,coeff1,coeff2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrationTMTM.m:5
    res=dot(E0,res)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrationTMTM.m:7
    return res
    
if __name__ == '__main__':
    pass
    