# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Poynting_vector(r=None,th=None,phi=None,sphr=None,n=None,l=None,m=None,mode=None,rD=None,dD=None,*args,**kwargs):
    varargin = Poynting_vector.varargin
    nargin = Poynting_vector.nargin

    S_Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:3
    S_Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:5
    rMagneticConj,thMagneticConj,phiMagneticConj=magneticFieldHconj(r,th,phi,sphr,n,l,m,mode,rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:7
    
    if (mode == 'E'):
        rElectric,thElectric,phiElectric=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:10
        Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:11
        intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:12
        coeff=dot((sphr.epi - sphr.ep) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep) / sphr.k ** 2,intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:13
    else:
        rElectric,thElectric,phiElectric=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:15
        Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:16
        intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:17
        coeff=dot((sphr.epi - sphr.ep) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep) / sphr.k ** 2,intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:18
    
    S_R=dot(dot(dot(0.5,real(multiply(thElectric,phiMagneticConj) - multiply(phiElectric,thMagneticConj))),conj(coeff(l,n))),coeff(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector.m:20
    #     S_Th  = S_Th + coeff.*thTE.*rTM;
    
    #     S_Phi = S_Phi + coeff.*phiTE.*rTM;
    
    return S_R,S_Th,S_Phi
    
if __name__ == '__main__':
    pass
    