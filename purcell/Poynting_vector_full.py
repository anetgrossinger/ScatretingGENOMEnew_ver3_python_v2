# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Poynting_vector_full(r=None,th=None,phi=None,acN=None,acL=None,sphr=None,dD=None,rD=None,polarization=None,*args,**kwargs):
    varargin = Poynting_vector_full.varargin
    nargin = Poynting_vector_full.nargin

    #acL  = 5; # maximal l mode index included in calculation
#acN  = 5; # maximal n mode index included in calculation
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:4
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:5
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:6
    #r = r*rIntegration;
    S_R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:9
    S_Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:10
    S_Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:12
    sum_thElectric=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:13
    sum_phiElectric=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:14
    sum_thMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:15
    sum_phiMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:16
    coeffTE=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:17
    coeffTM=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:18
    for n in arange(1,acN).reshape(-1):
        for l in arange(1,acL).reshape(-1):
            for m in arange(- l,l).reshape(-1):
                # [rMagneticConj,thMagneticConj,phiMagneticConj] = magneticFieldHconj(r,th,phi,sphr,n,l,m,polarization); # components of relevant field
                #if(polarization == 'E')
                rElectricTE,thElectricTE,phiElectricTE=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:26
                Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:28
                intResTE=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:29
                rElectricTM,thElectricTM,phiElectricTM=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:31
                Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:32
                intResTM=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:33
                sum_thElectric=sum_thElectric + dot(dot(coeffTE(l,n),thElectricTE),intResTE) + dot(dot(coeffTM(l,n),thElectricTM),intResTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:35
                sum_phiElectric=sum_phiElectric + dot(dot(coeffTE(l,n),phiElectricTE),intResTE) + dot(dot(coeffTM(l,n),phiElectricTM),intResTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:36
    
    for n1 in arange(1,acN).reshape(-1):
        for l1 in arange(1,acL).reshape(-1):
            for m1 in arange(- l1,l1).reshape(-1):
                # m1 = 0;
                rMagneticTE,thMagneticTE,phiMagneticTE=magneticFieldH(r,th,phi,sphr,n1,l1,m1,'E',rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:44
                rMagneticTM,thMagneticTM,phiMagneticTM=magneticFieldH(r,th,phi,sphr,n1,l1,m1,'M',rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:45
                sum_thMagnetic=sum_thMagnetic + dot(coeffTE(l1,n1),thMagneticTE) + dot(coeffTM(l1,n1),thMagneticTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:47
                sum_phiMagnetic=sum_phiMagnetic + dot(coeffTE(l1,n1),phiMagneticTE) + dot(coeffTM(l1,n1),phiMagneticTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:48
    
    sum_thElectric=dot(- 1j,conj(dot(sum_thElectric / epsi0 / c,sphr.k) / sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:53
    sum_phiMagnetic=dot(- 1j,conj(dot(sum_phiMagnetic / epsi0 / c,sphr.k)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:54
    sum_phiElectric=dot(- 1j,conj(dot(sum_phiElectric / epsi0 / c,sphr.k) / sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:55
    sum_thMagnetic=dot(- 1j,conj(dot(sum_thMagnetic / epsi0 / c,sphr.k)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:56
    S_R=S_R + dot(0.5,real(multiply(sum_thElectric,conj(sum_phiMagnetic)) - multiply(sum_phiElectric,conj(sum_thMagnetic))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_full.m:57
    #     S_Th  = S_Th + coeff.*thTE.*rTM;
    
    #     S_Phi = S_Phi + coeff.*phiTE.*rTM;
    
    return S_R,S_Th,S_Phi
    
if __name__ == '__main__':
    pass
    