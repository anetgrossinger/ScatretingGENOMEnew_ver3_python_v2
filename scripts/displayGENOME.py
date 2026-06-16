# Generated with SMOP  0.41
from libsmop import *
# 

    # function [ExGEN,EyGEN,EzGEN]=displayGENOME(maxN,accN,maxL,accL,a,k,bg_Nindx,sphr_Nindx,range,mode)
    
    
@function
def displayGENOME(name=None,mode=None,indx=None,*args,**kwargs):
    varargin = displayGENOME.varargin
    nargin = displayGENOME.nargin

    
    ExGEN,EyGEN,EzGEN=displayFieldData(name,indx,mode,25,20,true,false,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/displayGENOME.m:5
    return ExGEN,EyGEN,EzGEN
    
if __name__ == '__main__':
    pass
    