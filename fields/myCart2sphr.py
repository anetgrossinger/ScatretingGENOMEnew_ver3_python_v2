# Generated with SMOP  0.41
from libsmop import *
# 

    # https://en.wikipedia.org/wiki/Del_in_cylindrical_and_spherical_coordinates
    
@function
def myCart2sphr(xField=None,yField=None,zField=None,x=None,y=None,z=None,*args,**kwargs):
    varargin = myCart2sphr.varargin
    nargin = myCart2sphr.nargin

    r=sqrt(x ** 2 + y ** 2 + z ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/myCart2sphr.m:3
    rField=(multiply(xField,x) + multiply(yField,y) + multiply(zField,z)) / r
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/myCart2sphr.m:4
    thField=(multiply((multiply(xField,x) + multiply(yField,y)),z) - multiply((x ** 2 + y ** 2),zField)) / r / sqrt(x ** 2 + y ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/myCart2sphr.m:5
    phiField=(multiply(- xField,y) + multiply(yField,x)) / sqrt(x ** 2 + y ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/myCart2sphr.m:6
    return rField,thField,phiField
    
if __name__ == '__main__':
    pass
    