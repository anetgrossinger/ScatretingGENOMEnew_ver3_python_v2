# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def vectorPointing(r=None,th=None,phi=None,sphr=None,n=None,l=None,*args,**kwargs):
    varargin = vectorPointing.varargin
    nargin = vectorPointing.nargin

    R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:4
    Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:5
    Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:6
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:9
    coeff=1 / c
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:10
    for m in arange(- l,l).reshape(-1):
        rTE,thTE,phiTE=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:12
        rTM,thTM,phiTM=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:14
        ## Result
        R=R + multiply(coeff,(multiply(thTE,phiTM) - multiply(phiTE,thTM)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:17
        Th=Th + multiply(multiply(coeff,thTE),rTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:18
        Phi=phi + multiply(multiply(coeff,phiTE),rTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/vectorPointing.m:19
    
    return R,Th,Phi
    
if __name__ == '__main__':
    pass
    