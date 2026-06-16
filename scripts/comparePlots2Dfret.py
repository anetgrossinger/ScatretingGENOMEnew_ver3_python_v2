# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def comparePlots2Dfret(sphr=None,l1=None,l2=None,n1=None,n2=None,mode=None,range_=None,toSave=None,normal2plane=None,dValue=None,*args,**kwargs):
    varargin = comparePlots2Dfret.varargin
    nargin = comparePlots2Dfret.nargin

    close_('all')
    #len = 50;
    h=dot(range_,2) / sphr.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:4
    addpath(genpath('..'))
    sphr1.ordersN = copy(n1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:6
    Ex1=displayFieldData2D(sphr1,strcat('FRET',mode,normal2plane),range_,1,0.03,sprintf('MIE_%s',mode),normal2plane,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:7
    Ex2=displayFieldData2D(sphr2,strcat('GEN',mode,normal2plane),range_,2,0.03,sprintf('GENOME_%s',mode),normal2plane,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:8
    diffX=(Ex1 - Ex2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:9
    x=linspace(- range_,range_,sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:10
    y=linspace(- range_,range_,sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:11
    X1,X2=meshgrid(x,y,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:13
    if (normal2plane == 'Z'):
        phi,th,r=cart2sph(X1,X2,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:15
    else:
        if (normal2plane == 'Y'):
            phi,th,r=cart2sph(X1,0,X2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:18
        else:
            phi,th,r=cart2sph(0,X1,X2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:20
    
    #pointsNum = (len-1)^3;
     #sqrt(abs(sum(sum(sum(real(diffX.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffY.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffZ.^2))))))/pointsNum
    ext=r > 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:27
    pointsNumX=sum(sum(real(multiply(Ex1,ext)) ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2Dfret.m:28
    sqrt(sum(sum(real(multiply(diffX,ext)) ** 2)) / pointsNumX)
    
    #      pointsNumX = sum(sum(real(ExMIE).^2));
#      pointsNumY = sum(sum(real(EyMIE).^2));
#      pointsNumZ = sum(sum(real(EzMIE).^2));
#      sqrt(sum(sum(real(diffX).^2))/pointsNumX)
#      sqrt(sum(sum(real(diffY).^2))/pointsNumY)
#      sqrt(sum(sum(real(diffZ).^2))/pointsNumZ)
    return diffX,diffY,diffZ
    
if __name__ == '__main__':
    pass
    