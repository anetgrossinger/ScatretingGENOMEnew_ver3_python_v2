# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotConvergencePSPW(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,range_=None,toPlot=None,len_=None,ax=None,*args,**kwargs):
    varargin = plotConvergencePSPW.varargin
    nargin = plotConvergencePSPW.nargin

    # this is hard coded for PS and PW only
#close all
    resPS=zeros(size(accN))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:4
    resPW=zeros(size(accN))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:5
    addpath(genpath('..'))
    sphrMS=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'MIEPS')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:8
    sphrMW=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'MIEPW')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:9
    sphrG=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:10
    EiMIEPS=displayFieldData(sphrMS,'MIEPS',range_,maxN,accL,1,0,toPlot,0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:12
    EiMIEPW=displayFieldData(sphrMW,'MIEPW',range_,maxN,accL,1,0,toPlot,0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:13
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:15
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:16
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:17
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:18
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:19
    indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:20
    for n in arange(1,max(accN)).reshape(-1):
        EiGENPW,jnky,jnkz=displayFieldData(sphrG,'GENPW',range_,n,accL,2,0,toPlot,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:24
        EiGENPS,jnky,jnkz=displayFieldData(sphrG,'GENPS',range_,n,accL,2,0,toPlot,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:25
        diffPW=(EiMIEPW - EiGENPW)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:27
        diffPS=(EiMIEPS - EiGENPS)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:28
        ext=r > a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:30
        pointsNumPW=sum(sum(sum(real(multiply(EiGENPW,ext)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:32
        resPW[indx]=sqrt(sum(sum(sum(real(multiply(diffPW,ext)) ** 2))) / pointsNumPW)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:33
        pointsNumPS=sum(sum(sum(real(multiply(EiGENPS,ext)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:34
        resPS[indx]=sqrt(sum(sum(sum(real(multiply(diffPS,ext)) ** 2))) / pointsNumPS)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:35
        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotConvergencePSPW.m:36
    
    subplot(1,2,1)
    ploting(dot(accN,accL),resPW,'d',sprintf('Planewave X, Mie vs GENOME, Lmax=%d',accL),'total numer of modes','L2 (relative error)',16)
    subplot(1,2,2)
    ploting(dot(accN,accL),resPS,'d',sprintf('Point Source X, Mie vs GENOME, Lmax=%d',accL),'total numer of modes','L2 (relative error)',16)
    return diffPW,diffPS
    
if __name__ == '__main__':
    pass
    