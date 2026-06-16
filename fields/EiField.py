# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def EiField(l=None,EiR=None,EiTh=None,EiPhi=None,E0r=None,E0th=None,E0phi=None,coeff1=None,coeff2=None,Mr=None,Mth=None,Mphi=None,Nr=None,Nth=None,Nphi=None,*args,**kwargs):
    varargin = EiField.varargin
    nargin = EiField.nargin

    resR=EiR + multiply(multiply(multiply(E0r,1j ** (l)),(dot(2.0,l) + 1)) / l / (l + 1),(multiply(coeff1(l),Mr) - multiply(multiply(1j,coeff2(l)),Nr)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField.m:2
    resTh=EiTh + multiply(multiply(multiply(E0th,1j ** (l)),(dot(2.0,l) + 1)) / l / (l + 1),(multiply(Mth,coeff1(l)) - multiply(multiply(1j,coeff2(l)),Nth)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField.m:3
    resPhi=EiPhi + multiply(multiply(multiply(E0phi,1j ** (l)),(dot(2.0,l) + 1)) / l / (l + 1),(multiply(Mphi,coeff1(l)) - multiply(multiply(1j,coeff2(l)),Nphi)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/EiField.m:4
    return resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    