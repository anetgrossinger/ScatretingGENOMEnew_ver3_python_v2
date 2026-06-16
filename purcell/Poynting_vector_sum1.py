# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Poynting_vector_sum1(sphr=None,dD=None,rD=None,polarization=None,rIntegration=None,*args,**kwargs):
    varargin = Poynting_vector_sum1.varargin
    nargin = Poynting_vector_sum1.nargin

    acL=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:2
    
    acN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:3
    
    sphr.len = copy(50)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:4
    x,y,z=sphere(sphr.len,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:5
    phi,th,r=cart2sph(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:6
    #r = ones
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:8
    r=dot(r,rIntegration)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:10
    S_R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:11
    S_Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:12
    S_Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:14
    sum_thElectric=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:15
    sum_phiElectric=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:16
    sum_thMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:17
    sum_phiMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:18
    for n in arange(1,acN).reshape(-1):
        for l in arange(1,acL).reshape(-1):
            for m in arange(- l,l).reshape(-1):
                # [rMagneticConj,thMagneticConj,phiMagneticConj] = magneticFieldHconj(r,th,phi,sphr,n,l,m,polarization); # components of relevant field
                rMagnetic,thMagnetic,phiMagnetic=magneticFieldH(r,th,phi,sphr,n,l,m,polarization,rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:23
                if (polarization == 'E'):
                    rElectric,thElectric,phiElectric=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:26
                    coeff=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:27
                    Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:28
                    intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:29
                else:
                    coeff=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:31
                    rElectric,thElectric,phiElectric=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:32
                    Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:33
                    intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:34
                sum_thElectric=sum_thElectric + dot(dot(coeff(l,n),thElectric),intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:36
                sum_phiElectric=sum_phiElectric + dot(dot(coeff(l,n),phiElectric),intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:37
                sum_thMagnetic=sum_thMagnetic + dot(coeff(l,n),thMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:38
                sum_phiMagnetic=sum_phiMagnetic + dot(coeff(l,n),phiMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:39
    
    S_R=dot(dot(dot(sum(sum(dot(multiply(sin(th(arange(1,sphr.len),arange(1,sphr.len))),0.5),real(multiply(sum_thElectric(arange(1,sphr.len),arange(1,sphr.len)),conj(sum_phiMagnetic(arange(1,sphr.len),arange(1,sphr.len)))) - multiply(sum_phiElectric(arange(1,sphr.len),arange(1,sphr.len)),conj(sum_thMagnetic(arange(1,sphr.len),arange(1,sphr.len)))))))),(rIntegration) ** 2) / (sphr.len - 1) / sphr.len,2),pi ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum1.m:43
    #     S_Th  = S_Th + coeff.*thTE.*rTM;
    
    #     S_Phi = S_Phi + coeff.*phiTE.*rTM;
    
    return S_R,S_Th,S_Phi
    
if __name__ == '__main__':
    pass
    