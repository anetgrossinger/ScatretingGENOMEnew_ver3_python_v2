# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integrationTETE(E0=None,l=None,a=None,coeff1=None,coeff2=None,*args,**kwargs):
    varargin = integrationTETE.varargin
    nargin = integrationTETE.nargin

    #planeWaveTE
    
    fac=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrationTETE.m:5
    
    res=dot(fac,integrateJ2R2(l,a,coeff1,coeff2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrationTETE.m:6
    res=dot(E0,res)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrationTETE.m:8
    return res
    
if __name__ == '__main__':
    pass
    