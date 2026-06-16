# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def FieldCompare(E1=None,E2=None,sphr=None,accL=None,accN=None,range_=None,level=None,maxPlotValue=None,toPlot=None,mode=None,*args,**kwargs):
    varargin = FieldCompare.varargin
    nargin = FieldCompare.nargin

    diffX=(E1 - E2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:2
    len_=sphr.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:3
    x=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:4
    y=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:5
    z=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:6
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:7
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:8
    
    #ext = r>a;
     #insd = r<1-h;
    dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:12
    sprintf('relative error')
    if (toPlot):
        d=round(dot((len_ - 1) / 5,3),0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:17
        aD=sqrt(sphr.a ** 2 - (dot((range_(2) - range_(1)) / (len_ - 1),abs(d - (len_ / 2)))) ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:18
        if (strcmp(mode,'Re')):
            #displayFields( real(E1) , real(E2) ,abs(diffX)./abs(E2)  ,X,Y,Z, accN,accL,1,dispx, level,maxPlotValue,'');
            displayFields2D(real(E1(arange(),arange(),d)),real(E2(arange(),arange(),d)),abs(diffX(arange(),arange(),d)) / abs(E2(arange(),arange(),d)),X(arange(),arange(),d),Y(arange(),arange(),d),accN,accL,1,level,maxPlotValue,'','Z',aD)
        else:
            #displayFields( imag(E1) , imag(E2) ,abs(diffX)./abs(E2)   ,X,Y,Z, accN,accL,1,dispx, level,maxPlotValue,'');
            displayFields2D(imag(E1(arange(),arange(),d)),imag(E2(arange(),arange(),d)),abs(diffX(arange(),arange(),d)) / abs(E2(arange(),arange(),d)),X(arange(),arange(),d),Y(arange(),arange(),d),accN,accL,1,level,maxPlotValue,'','Z',aD)
    else:
        pointsNumX=sum(sum(sum(abs(E2) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/FieldCompare.m:27
        sqrt(sum(sum(sum(abs(diffX) ** 2))) / pointsNumX)
    
    return
    
if __name__ == '__main__':
    pass
    