# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def powerMethod(A=None,v0=None,iter=None,*args,**kwargs):
    varargin = powerMethod.varargin
    nargin = powerMethod.nargin

    v=copy(v0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/powerMethod.m:2
    for n in arange(1,iter).reshape(-1):
        v=dot(A,v) / norm(dot(A,v))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/powerMethod.m:4
    
    lambda_=(dot(dot(v.T,A),v)) / (dot(v.T,v))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/powerMethod.m:6
    return lambda_,v
    
if __name__ == '__main__':
    pass
    