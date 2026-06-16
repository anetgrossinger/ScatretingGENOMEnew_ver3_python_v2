# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def createShape(range_=None,rV=None,sizeV=None,type_=None,sphr=None,*args,**kwargs):
    varargin = createShape.varargin
    nargin = createShape.nargin

    #UNTITLED3 Creates a logical matrix of the shape
#   type - SPHERE, CUBE, BOX, ELIPSOID,...
#   len - size of 3D matrix
#   rV - location vector of shape in space. 0 is the center.
#   sizeV - dimensions of shape
    
    # m = zeros(len,len,len);
    
    if 'SPHERE' == type_:
        x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/createShape.m:12
        y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/createShape.m:13
        z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/createShape.m:14
        X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/createShape.m:15
        phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/createShape.m:16
        #         th = pi/2 - th;
        m=r <= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/createShape.m:18
    else:
        error('Type %s is not supported by this version',type_)
    
    return m
    
if __name__ == '__main__':
    pass
    