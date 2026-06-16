# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def comparePlots2D(sphr1=None,sphr2=None,mode=None,range_=None,toSave=None,normal2plane=None,dValue=None,*args,**kwargs):
    varargin = comparePlots2D.varargin
    nargin = comparePlots2D.nargin

    close_('all')
    #len = 50;
    addpath(genpath('..'))
    h=dot(range_,2) / sphr1.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:5
    sphr1.ordersN = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:6
    ExMIE,EyMIE,EzMIE=displayFieldData2D(sphr1,sprintf('MIE%s',mode),range_,sphr1.ordersN,sphr1.orders,1,10 ** 16,true,0,sphr1.orders,'Re',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:7
    ExGEN,EyGEN,EzGEN=displayFieldData2D(sphr2,sprintf('GEN%s',mode),range_,sphr2.ordersN,sphr2.orders,1,10 ** 16,true,0,sphr1.orders,'Re',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:8
    diffX=(ExMIE - ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:9
    diffY=(EyMIE - EyGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:10
    diffZ=(EzMIE - EzGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:11
    x=linspace(- range_,range_,sphr1.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:12
    y=linspace(- range_,range_,sphr1.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:13
    X1,X2=meshgrid(x,y,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:15
    if (normal2plane == 'Z'):
        phi,th,r=cart2sph(X1,X2,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:17
    else:
        if (normal2plane == 'Y'):
            phi,th,r=cart2sph(X1,0,X2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:20
        else:
            phi,th,r=cart2sph(0,X1,X2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:22
    
    #pointsNum = (len-1)^3;
     #sqrt(abs(sum(sum(sum(real(diffX.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffY.^2))))))/pointsNum
     #sqrt(abs(sum(sum(sum(real(diffZ.^2))))))/pointsNum
    ext=r > sphr1.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:29
    pointsNumX=sum(sum(real(multiply(ExMIE,logical_not(ext))) ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:30
    pointsNumY=sum(sum(real(multiply(EyMIE,logical_not(ext))) ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:31
    pointsNumZ=sum(sum(real(multiply(EzMIE,logical_not(ext))) ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/comparePlots2D.m:32
    sqrt(sum(sum(real(multiply(diffX,logical_not(ext))) ** 2)) / pointsNumX)
    sqrt(sum(sum(real(multiply(diffY,logical_not(ext))) ** 2)) / pointsNumY)
    sqrt(sum(sum(real(multiply(diffZ,logical_not(ext))) ** 2)) / pointsNumZ)
    #insd = r<1-h;
#      pointsNumX = sum(sum(real(ExMIE).^2));
#      pointsNumY = sum(sum(real(EyMIE).^2));
#      pointsNumZ = sum(sum(real(EzMIE).^2));
#      sqrt(sum(sum(real(diffX).^2))/pointsNumX)
#      sqrt(sum(sum(real(diffY).^2))/pointsNumY)
#      sqrt(sum(sum(real(diffZ).^2))/pointsNumZ)
    return diffX,diffY,diffZ
    
if __name__ == '__main__':
    pass
    