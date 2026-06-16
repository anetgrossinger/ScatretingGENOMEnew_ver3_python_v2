# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Poynting_vector(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,mode=None,*args,**kwargs):
    varargin = Poynting_vector.varargin
    nargin = Poynting_vector.nargin

    S_Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:3
    S_Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:5
    rMagneticConj,thMagneticConj,phiMagneticConj=magneticFieldHconj(r,th,phi,sphr,n,l,m,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:7
    
    if (mode == 'E'):
        rElectric,thElectric,phiElectric=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:10
        coeff=ones(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:11
    else:
        coeff=ones(l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:13
        rElectric,thElectric,phiElectric=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:14
    
    S_R=dot(dot(dot(0.5,real(multiply(thElectric,phiMagneticConj) - multiply(phiElectric,thMagneticConj))),conj(coeff(l,n))),coeff(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Poynting_vector.m:16
    #     S_Th  = S_Th + coeff.*thTE.*rTM;
    
    #     S_Phi = S_Phi + coeff.*phiTE.*rTM;
    
    return S_R,S_Th,S_Phi
    
if __name__ == '__main__':
    pass
    