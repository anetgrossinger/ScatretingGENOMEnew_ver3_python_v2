# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def savePointSourceDataH(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,firstIndx=None,noAdditions=None,*args,**kwargs):
    varargin = savePointSourceDataH.varargin
    nargin = savePointSourceDataH.nargin

    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:2
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:3
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:4
    x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:5
    y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:6
    z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:7
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:8
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:9
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:10
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:12
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:13
    sum_rMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:16
    sum_thMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:17
    sum_phiMagnetic=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:18
    coeffTE=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:20
    coeffTM=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:21
    for n1 in arange(1,accN).reshape(-1):
        for l1 in arange(1,accL).reshape(-1):
            for m1 in arange(- l1,l1).reshape(-1):
                # m1 = 0;
                rMagneticTE,thMagneticTE,phiMagneticTE=magneticFieldH(r,th,phi,sphr,n1,l1,m1,'E',rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:27
                rMagneticTM,thMagneticTM,phiMagneticTM=magneticFieldH(r,th,phi,sphr,n1,l1,m1,'M',rD,dD,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:28
                sum_rMagnetic=sum_rMagnetic + dot(coeffTE(l1,n1),rMagneticTE) + dot(coeffTM(l1,n1),rMagneticTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:30
                sum_thMagnetic=sum_thMagnetic + dot(coeffTE(l1,n1),thMagneticTE) + dot(coeffTM(l1,n1),thMagneticTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:31
                sum_phiMagnetic=sum_phiMagnetic + dot(coeffTE(l1,n1),phiMagneticTE) + dot(coeffTM(l1,n1),phiMagneticTM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:32
    
    sum_rMagnetic=dot(- 1j,conj(sum_rMagnetic / epsi0 / c / sphr.k / sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:37
    sum_thMagnetic=dot(- 1j,conj(sum_thMagnetic / epsi0 / c / sphr.k / sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:38
    sum_phiMagnetic=dot(- 1j,conj(sum_phiMagnetic / epsi0 / c / sphr.k / sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:39
    #[Hx,Hy,Hz] = mySph2cart( sum_rMagnetic , sum_thMagnetic ,  sum_phiMagnetic ,th,phi);
    Hx=copy(sum_rMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:41
    Hy=copy(sum_thMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:42
    Hz=copy(sum_phiMagnetic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceDataH.m:43
    saveFieldData(sphr,Hx,Hy,Hz,'GENPSH',accN,accL,range_,0,rD,dD,firstIndx)
    return
    
if __name__ == '__main__':
    pass
    