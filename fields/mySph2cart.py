# Generated with SMOP  0.41
from libsmop import *
# 

    # according to  https://en.wikipedia.org/wiki/Del_in_cylindrical_and_spherical_coordinates
    
@function
def mySph2cart(rField=None,thField=None,phiField=None,th=None,phi=None,*args,**kwargs):
    varargin = mySph2cart.varargin
    nargin = mySph2cart.nargin

    s1=sin(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:3
    s2=sin(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:4
    c1=cos(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:5
    c2=cos(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:6
    X=multiply(multiply(s1,c2),rField) + multiply(multiply(c1,c2),thField) - multiply(s2,phiField)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:7
    Y=multiply(multiply(s1,s2),rField) + multiply(multiply(c1,s2),thField) + multiply(c2,phiField)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:8
    Z=multiply(c1,rField) - multiply(s1,thField)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/mySph2cart.m:9
    return X,Y,Z
    
if __name__ == '__main__':
    pass
    