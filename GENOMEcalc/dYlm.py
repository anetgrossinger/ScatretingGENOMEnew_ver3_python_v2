# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def dYlm(l=None,m=None,th=None,phi=None,*args,**kwargs):
    varargin = dYlm.varargin
    nargin = dYlm.nargin

    ylm=Ylm(l,m,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dYlm.m:3
    ylmP=Ylm(l,m + 1,th,phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dYlm.m:4
    coeff=sqrt(multiply((l - m),(l + m + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dYlm.m:5
    value=multiply(multiply(m,cot(th)),ylm) + multiply(multiply(coeff,exp(dot(- 1j,phi))),ylmP)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/dYlm.m:6
    return value
    
if __name__ == '__main__':
    pass
    