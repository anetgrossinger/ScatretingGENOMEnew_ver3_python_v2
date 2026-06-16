# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Xlm(th=None,phi=None,l=None,m=None,*args,**kwargs):
    varargin = Xlm.varargin
    nargin = Xlm.nargin

    xlmTh=dot(dot(- 1,m),Ylm(l,m,th,phi)) / sin(th) / sqrt(dot(l,(l + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Xlm.m:3
    xlmPhi=multiply((- 1j) / sqrt(dot(l,(l + 1))),dYlm(l,m,th,phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Xlm.m:5
    return xlmTh,xlmPhi
    
if __name__ == '__main__':
    pass
    