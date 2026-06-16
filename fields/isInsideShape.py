# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def isInsideShape(shape=None,dipoleR=None,*args,**kwargs):
    varargin = isInsideShape.varargin
    nargin = isInsideShape.nargin

    #isInsideShape returns a 
#   L - is the matrix that holds coefficients. they are calculated for if 
#     both,neither or only one vector are inside the object (usually sphere).
    
    x,y,z=mySph2cart(dipoleR(1),dipoleR(2),dipoleR(3),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/isInsideShape.m:6
    L=dot(shape(x,y,z),shape)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/isInsideShape.m:7
    return L
    
if __name__ == '__main__':
    pass
    