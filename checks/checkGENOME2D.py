# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkGENOME2D(maxL=None,acN=None,maxN=None,a=None,k=None,toSave=None,len_=None,Nindx=None,saveEachL=None,saveEachN=None,normal2plane=None,dValue=None,*args,**kwargs):
    varargin = checkGENOME2D.varargin
    nargin = checkGENOME2D.nargin

    sphr=loadSphr(maxL,maxN,a,k,Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:2
    range_=1.25
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:4
    #close all
    
    X,Y,r,th,phi=constructSystem2D(sphr,range_,normal2plane,dValue,nargout=5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:7
    epiNL_TE=sphr.epiNL_TE
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:8
    epiNL_TM=sphr.epiNL_TM
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:9
    # EiR = E0*exp(1i*cos(th).*(r)*k).*sin(th).*cos(phi);
# EiTh = E0*exp(1i*cos(th).*(r)*k).*cos(th).*cos(phi);
# EiPhi = -E0*exp(1i*cos(th).*(r)*k).*sin(phi);
    
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:15
    EiR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:16
    EiTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:17
    EiPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:18
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:20
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:21
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:22
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:23
    E0th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:24
    E0phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:25
    # l = maxL;
    l=arange(1,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:27
    coeffAngular=multiply(- sqrt(multiply((dot(2.0,l) + 1),pi)),1j ** (l))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:28
    #for n= maxN:-1:1
#    for l=maxL:-1:1
    for n in arange(1,acN).reshape(-1):
        for l in arange(1,maxL).reshape(-1):
            #      if(n==1)
#         [MrJi,MthJi,MphiJi,MrH,MthH,MphiH] = MOField(r,th,phi,sphr.k,l,1,sphr.a,1);
#         [NrJi,NthJi,NphiJi,NrH,NthH,NphiH] = NEField(r,th,phi,sphr.k,l,1,sphr.a,1);
#    
#          [EiR,EiTh,EiPhi] = EiField(l,EiR,EiTh,EiPhi,E0r,E0th,E0phi,ones(1,l),ones(1,l),MrJi,MthJi,MphiJi,NrJi,NthJi,NphiJi);       
# 
#      end
            coeffTE=(sphr.epi - 1) / ((epiNL_TE / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:41
            coeffTM=(sphr.epi - 1) / ((epiNL_TM / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:42
            intTETE=dot(integrationTETE(E0,l,sphr.a,sphr.k,epiNL_TE(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,epiNL_TE(l,n),'E'))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:43
            intTMTM=dot(dot(dot(integrationTMTM(E0,l,sphr.a,sphr.k,epiNL_TM(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,epiNL_TM(l,n),'M')) / epiNL_TM(l,n) ** 2,sphr.k),sphr.a ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:45
            for m in arange(- 1,1,2).reshape(-1):
                TEr,TEth,TEphi=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:48
                TMr,TMth,TMphi=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:49
                resR=resR + dot(coeffAngular(l),(dot(dot(TEr,intTETE),coeffTE(l,n)) - dot(dot(dot(dot(1j,TMr),m),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:50
                resTh=resTh + dot(coeffAngular(l),(dot(dot(TEth,intTETE),coeffTE(l,n)) - dot(dot(dot(dot(1j,TMth),m),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:52
                resPhi=resPhi + dot(coeffAngular(l),(dot(dot(TEphi,intTETE),coeffTE(l,n)) - dot(dot(dot(dot(1j,TMphi),m),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:54
            if saveEachN and ((l == maxL and logical_not(saveEachL)) or saveEachL):
                Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:58
                saveFieldData(sphr,Ex,Ey,Ez,strcat('GENPW',normal2plane),len_)
        if (saveEachL):
            Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:63
            saveFieldData(sphr,Ex,Ey,Ez,strcat('GENPW',normal2plane),len_)
    
    
    
    #[Ex,Ey,Ez] = mySph2cart(resR + EiR, resTh + EiTh,   resPhi + EiPhi,th,phi);
    Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME2D.m:70
    
    #Ex =  resR;
     #Ey =  resTh;
     #Ez =  resPhi;
    if (toSave):
        saveFieldData(sphr,Ex,Ey,Ez,strcat('GENPW',normal2plane),acN,dValue)
    else:
        displayFields2D(real(Ex),real(Ey),real(Ez),X,Y,acN,maxL,0,2,0.0,'',normal2plane)
    
    #  epiNL_TM(l,1)
#  epiNL_TE(l,1)
#  Jx = real(Ex);
#  Jy = real(Ey);
#  Jz = real(Ez);
# dispx = 0;
# displayFields( Jx , Jy , Jz , X, Y, Z, n,l,m,dispx,1, 0);
#
    return sphr,resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    