# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def EiField2(l=None,m=None,EiR=None,EiTh=None,EiPhi=None,E0r=None,E0th=None,E0phi=None,coeff1=None,coeff2=None,Mr=None,Mth=None,Mphi=None,Nr=None,Nth=None,Nphi=None,*args,**kwargs):
    varargin = EiField2.varargin
    nargin = EiField2.nargin

    coeff=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField2.m:2
    resR=EiR + multiply(multiply(E0r,coeff),(multiply(coeff1,Mr) + multiply(coeff2,Nr)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField2.m:3
    resTh=EiTh + multiply(multiply(E0th,coeff),(multiply(Mth,coeff1) + multiply(coeff2,Nth)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField2.m:4
    resPhi=EiPhi + multiply(multiply(E0phi,coeff),(multiply(Mphi,coeff1) + multiply(coeff2,Nphi)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField2.m:5
    return resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    