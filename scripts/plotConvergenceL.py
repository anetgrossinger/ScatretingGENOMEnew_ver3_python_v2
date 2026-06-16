# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotConvergenceL(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,range_=None,mode=None,toPlot=None,len_=None,rD=None,dD=None,firstIndx=None,*args,**kwargs):
    varargin = plotConvergenceL.varargin
    nargin = plotConvergenceL.nargin

    #close all
# resX = zeros(size(accN));
# resY = zeros(size(accN));
# resZ = zeros(size(accN));
    
    resX=zeros(size(accL))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:7
    resY=zeros(size(accL))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:8
    resZ=zeros(size(accL))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:9
    h=dot(range_,2) / len_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:11
    addpath(genpath('..'))
    sphrM=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,sprintf('MIE%s',mode))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:13
    sphrG=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:14
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:16
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:17
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:18
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:19
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:20
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:21
    #[ExMIE,EyMIE,EzMIE] = displayFieldData(sphrM,sprintf('MIE#s',mode),range,maxN,accL,1,0,toPlot,0,1,'Re');
    indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:23
    E0R=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:24
    E0Th=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:25
    E0Phi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:26
    ExMIE,EyMIE,EzMIE=displayFieldData(sphrM,sprintf('MIE%s',mode),range_,maxN,max(accL),1,0,toPlot,0,max(accL),'',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:27
    for l in arange(1,max(accL)).reshape(-1):
        # [E0R,E0Th,E0Phi] = GreenMie(l,a,k,rD,dD,r,th,phi,true,E0R,E0Th,E0Phi);
        E0x,E0y,E0z=mySph2cart(E0R,E0Th,E0Phi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:31
        ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,sprintf('GEN%s',mode),range_,accN,l,2,0,toPlot,0,firstIndx + indx,'',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:33
        ExGEN[isnan(ExGEN)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:35
        EyGEN[isnan(EyGEN)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:36
        EzGEN[isnan(EzGEN)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:37
        ExMIE[isnan(ExMIE)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:38
        EyMIE[isnan(EyMIE)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:39
        EzMIE[isnan(EzMIE)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:40
        #      ExGEN = ExGEN + E0x;
#      EyGEN = EyGEN + E0y;
#      EzGEN = EzGEN + E0z;
        diffX=(abs(ExMIE) - abs(ExGEN))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:45
        diffY=(abs(EyMIE) - abs(EyGEN))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:46
        diffZ=(abs(EzMIE) - abs(EzGEN))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:47
        x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:48
        y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:49
        z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:50
        X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:51
        phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:52
        #sqrt(abs(sum(sum(sum(real(diffX.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffY.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffZ.^2))))))/pointsNum
        ext=r > a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:57
        pointsNumX=sum(sum(sum(abs(multiply(ExMIE,ext)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:59
        pointsNumY=sum(sum(sum(abs(multiply(EyMIE,ext)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:60
        pointsNumZ=sum(sum(sum(abs(multiply(EzMIE,ext)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:61
        resX[indx]=sqrt(sum(sum(sum((multiply(diffX,ext)) ** 2))) / pointsNumX)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:62
        resY[indx]=sqrt(sum(sum(sum((multiply(diffY,ext)) ** 2))) / pointsNumY)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:63
        resZ[indx]=sqrt(sum(sum(sum((multiply(diffZ,ext)) ** 2))) / pointsNumZ)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:64
        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:65
    
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergenceL.m:67
    subplot(1,3,1)
    ploting(dot(accN,accL),resX,'d',sprintf('Mie vs GENOME, Nmax=%d',accN),'total numer of modes','L_2 (relative error)',18)
    subplot(1,3,2)
    ploting(dot(accN,accL),resY,'d',sprintf('Mie vs GENOME, Nmax=%d',accN),'total numer of modes','L_2 (relative error)',18)
    subplot(1,3,3)
    ploting(dot(accN,accL),resZ,'d',sprintf('Mie vs GENOME, Nmax =%d',accN),'total numer of modes','L_2 (relative error)',18)
    return diffX,diffY,diffZ
    
if __name__ == '__main__':
    pass
    