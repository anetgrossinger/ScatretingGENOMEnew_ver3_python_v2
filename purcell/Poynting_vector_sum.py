# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Poynting_vector_sum(sphr=None,dD=None,rD=None,polarization=None,rIntegration=None,*args,**kwargs):
    varargin = Poynting_vector_sum.varargin
    nargin = Poynting_vector_sum.nargin

    acL=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:2
    
    acN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:3
    
    sphr.len = copy(50)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:4
    x,y,z=sphere(sphr.len,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:5
    phi,th,r=cart2sph(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:6
    #r = ones
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:8
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:10
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:11
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:12
    r=dot(r,rIntegration)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:14
    S_R=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:15
    S_Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:16
    S_Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:18
    ext=(r >= sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:19
    for n in arange(1,acN).reshape(-1):
        for n1 in arange(1,acN).reshape(-1):
            for l in arange(1,acL).reshape(-1):
                for m in arange(- l,l).reshape(-1):
                    # [rMagneticConj,thMagneticConj,phiMagneticConj] = magneticFieldHconj(r,th,phi,sphr,n,l,m,polarization); # components of relevant field
                    rMagnetic,thMagnetic,phiMagnetic=magneticFieldH(r,th,phi,sphr,n1,l,m,polarization,rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:25
                    if (polarization == 'E'):
                        rElectric,thElectric,phiElectric=TEFieldNew(r,th,phi,sphr,n,l,m,ext,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:28
                        coeff=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:29
                        Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:30
                        intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:31
                    else:
                        coeff=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:33
                        rElectric,thElectric,phiElectric=TMFieldNew(r,th,phi,sphr,n,l,m,ext,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:34
                        Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:35
                        intRes=dot(dD(1),Radj) + dot(dD(2),Thadj) + dot(dD(3),Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:36
                    sum_thElectric=dot(dot(coeff(l,n),thElectric),intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:38
                    sum_phiElectric=dot(dot(coeff(l,n),phiElectric),intRes)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:39
                    sum_thMagnetic=dot(coeff(l,n1),thMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:40
                    sum_phiMagnetic=dot(coeff(l,n1),phiMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:41
                    S_R=S_R + dot(dot(sum(sum(dot(0.5,real(multiply(sum_thElectric(arange(1,sphr.len),arange(1,sphr.len)),conj(sum_phiMagnetic(arange(1,sphr.len),arange(1,sphr.len)))) - multiply(sum_phiElectric(arange(1,sphr.len),arange(1,sphr.len)),conj(sum_thMagnetic(arange(1,sphr.len),arange(1,sphr.len)))))))),(rIntegration) ** 2) / sphr.len ** 2 / epsi0 ** 2 / c ** 2,sphr.k ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Poynting_vector_sum.m:42
    
    #     S_Th  = S_Th + coeff.*thTE.*rTM;
    
    #     S_Phi = S_Phi + coeff.*phiTE.*rTM;
    
    return S_R,S_Th,S_Phi
    
if __name__ == '__main__':
    pass
    