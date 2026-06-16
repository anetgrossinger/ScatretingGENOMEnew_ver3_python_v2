# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def maxwellNumTest(name=None,serialNum=None,mode=None,maxL=None,maxN=None,toPlot=None,toSave=None,maxPlotValue=None,*args,**kwargs):
    varargin = maxwellNumTest.varargin
    nargin = maxwellNumTest.nargin

    addpath(genpath('..'))
    Ex,Ey,Ez,sphr,range_=displayFieldData(name,serialNum,mode,maxL,maxN,toPlot,false,maxPlotValue,nargout=5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/maxwellNumTest.m:3
    checkFunc(name,Ex,Ey,Ez,sphr,range_,false,10,serialNum)
    return
    
if __name__ == '__main__':
    pass
    