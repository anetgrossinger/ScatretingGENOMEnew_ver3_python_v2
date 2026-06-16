# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def comparePlots2(l=None,name=None,len_=None,range_=None,n=None,toSave=None,*args,**kwargs):
    varargin = comparePlots2.varargin
    nargin = comparePlots2.nargin

    close_('all')
    #range = 2;
    addpath(genpath('..'))
    ExMIE,EyMIE,EzMIE=displayFieldData(sprintf('%s_MEI_l=%d',name,l),range_,len_,1,l,1,1,0,'',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:5
    ExGEN,EyGEN,EzGEN=displayFieldData(sprintf('%s_GENOME_n=%d_l=%d',name,n,l),range_,len_,n,l,1,2,0,'',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:6
    diffX=(ExMIE - ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:7
    diffY=(EyMIE - EyGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:8
    diffZ=(EzMIE - EzGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:9
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:10
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:11
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:12
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:13
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:14
    
    #sqrt(abs(sum(sum(sum(real(diffX.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffY.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffZ.^2))))))/pointsNum
     #ext = r>1+h;
     #insd = r<1-h;
    pointsNumX=sum(sum(sum(real(ExMIE) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:21
    pointsNumY=sum(sum(sum(real(EyMIE) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:22
    pointsNumZ=sum(sum(sum(real(EzMIE) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2.m:23
    sqrt(sum(sum(sum(real(diffX) ** 2))) / pointsNumX)
    sqrt(sum(sum(sum(real(diffY) ** 2))) / pointsNumY)
    sqrt(sum(sum(sum(real(diffZ) ** 2))) / pointsNumZ)
    return
    
if __name__ == '__main__':
    pass
    