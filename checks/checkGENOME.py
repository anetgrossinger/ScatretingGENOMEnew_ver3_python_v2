# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkGENOME(maxL=None,maxN=None,a=None,k=None,toSave=None,len_=None,Nindx=None,saveEachL=None,saveEachN=None,checkBoundary=None,*args,**kwargs):
    varargin = checkGENOME.varargin
    nargin = checkGENOME.nargin

    #planeWaveTE 
#maxL = 5;
#l=1;
#m=1;
#maxN = 7;
    range_=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:7
    #close all
# addpath(genpath('..'))
    sphr,X,Y,Z,r,th,phi=constructSystem(len_,range_,a,k,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:10
    epiNL_TE,epiNL_TM=calcEpiNL(sphr,10,true,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:11
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:12
    sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:13
    # EiR = E0*exp(1i*cos(th).*(r)*k).*sin(th).*cos(phi);
# EiTh = E0*exp(1i*cos(th).*(r)*k).*cos(th).*cos(phi);
# EiPhi = -E0*exp(1i*cos(th).*(r)*k).*sin(phi);
    if (checkBoundary):
        #r = 0.01 : 0.02:range;
        delta=10 ** - 7
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:20
        r=concat([sphr.a - delta,sphr.a + delta])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:21
        th=pi / 6 + 0.1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:22
        phi=- pi / 5 - 0.1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:23
    
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:25
    EiR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:26
    EiTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:27
    EiPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:28
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:30
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:31
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:32
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:33
    E0th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:34
    E0phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:35
    # l = maxL;
    l=arange(1,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:37
    coeffAngular=multiply(- sqrt(multiply((dot(2.0,l) + 1),pi)),1j ** (l))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:38
    #for n= maxN:-1:1
#    for l=maxL:-1:1
    for n in arange(1,maxN).reshape(-1):
        for l in arange(1,maxL).reshape(-1):
            if (n == 1):
                MrJi,MthJi,MphiJi,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,1,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:44
                NrJi,NthJi,NphiJi,NrH,NthH,NphiH=NEField(r,th,phi,sphr.k,l,1,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:45
                EiR,EiTh,EiPhi=EiField(l,EiR,EiTh,EiPhi,E0r,E0th,E0phi,ones(1,l),ones(1,l),MrJi,MthJi,MphiJi,NrJi,NthJi,NphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:47
            coeffTE=(sphr.epi - 1) / ((epiNL_TE / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:51
            coeffTM=(sphr.epi - 1) / ((epiNL_TM / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:52
            intTETE=dot(integrationTETE(E0,l,sphr.a,sphr.k,epiNL_TE(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,epiNL_TE(l,n),'E'))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:53
            intTMTM=dot(dot(dot(integrationTMTM(E0,l,sphr.a,sphr.k,epiNL_TM(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,epiNL_TM(l,n),'M')) / epiNL_TM(l,n) ** 2,sphr.k),sphr.a ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:55
            for m in arange(- 1,1,2).reshape(-1):
                TEr,TEth,TEphi=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:58
                TMr,TMth,TMphi=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:59
                resR=resR + dot(coeffAngular(l),(dot(dot(TEr,intTETE),coeffTE(l,n)) - dot(dot(dot(dot(1j,TMr),m),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:60
                resTh=resTh + dot(coeffAngular(l),(dot(dot(TEth,intTETE),coeffTE(l,n)) - dot(dot(dot(dot(1j,TMth),m),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:62
                resPhi=resPhi + dot(coeffAngular(l),(dot(dot(TEphi,intTETE),coeffTE(l,n)) - dot(dot(dot(dot(1j,TMphi),m),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:64
            if (saveEachN and l == maxL and logical_not(saveEachL)):
                Ex,Ey,Ez=mySph2cart(EiR + resR,EiTh + resTh,EiPhi + resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:68
                saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_PW_GENOME_n=%d_l=%d_m=1',n,l),len_)
            else:
                if (saveEachN and saveEachL):
                    Ex,Ey,Ez=mySph2cart(EiR + resR,EiTh + resTh,EiPhi + resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:72
                    saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_PW_GENOME_n=%d_l=%d_m=1',n,l),len_)
        if (saveEachL):
            Ex,Ey,Ez=mySph2cart(EiR + resR,EiTh + resTh,EiPhi + resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:78
            saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_PW_GENOME_n=%d_l=%d_m=1',maxN,l),len_)
    
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:82
    
    #resTh = Eth + resTh ;
 #resPhi = Ephi + resPhi;
    if (logical_not(checkBoundary)):
        #[Ex,Ey,Ez] = mySph2cart(resR + EiR, resTh + EiTh,   resPhi + EiPhi,th,phi);
     #[Ex,Ey,Ez] = mySph2cart(resR , resTh ,   resPhi ,th,phi);
        Ex=multiply(dot(resR,sphr.epi),(logical_not(ext))) + multiply(ext,resR)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:89
        Ey=copy(resTh)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:90
        Ez=copy(resPhi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME.m:91
        if (toSave):
            saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_PW_GENOME_n=%d_l=%d_m=1',maxN,maxL),len_)
        else:
            displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,maxN,maxL,1,0,2,0,'')
    else:
        resTh(1)
        resTh(2)
        resPhi(1)
        resPhi(2)
        dot((resR(1) + EiR(1)),sphr.epi)
        (resR(2) + EiR(2))
        #     ext = r>1;
#     figure;
#     plot(r,real(resTh),'-');
#     title('E Theta');
#     figure;
#     plot(r,real(resPhi),'-');
#     title('E Phi');
#     figure;
# 
#     plot(r,real(resR.*ext +  sphr.epi*resR.*(~ext)),'-');
#     title('D R');
    
    #  epiNL_TM(l,1)
#  epiNL_TE(l,1)
#  Jx = real(Ex);
#  Jy = real(Ey);
#  Jz = real(Ez);
# dispx = 0;
# displayFields( Jx , Jy , Jz , X, Y, Z, n,l,m,dispx,1, 0);
#
    return resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    