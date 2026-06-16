# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def cart2sphvec(v=None,th=None,phi=None,*args,**kwargs):
    varargin = cart2sphvec.varargin
    nargin = cart2sphvec.nargin

    #     s = sqrt(x.^2 + y.^2 + z.^2);
#     rho = sqrt(x.^2 + y.^2);
#     r = [x./s;y./s;z./s];
#     elevation = [x.*z;y.*z;-rho.^2]./s./rho;
#     azimuth = [-y;x;0]./rho;
    sth=sin(dot(th / 180,pi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:7
    cth=cos(dot(th / 180,pi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:8
    sph=sin(dot(phi / 180,pi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:9
    cph=cos(dot(phi / 180,pi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:10
    M=concat([[dot(sth,cph),dot(sth,sph),cth],[dot(cth,cph),dot(cth,sph),- sth],[- sph,cph,0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:11
    res=dot(M,v)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:13
    r=res(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:14
    elevation=res(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:15
    azimuth=res(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/cart2sphvec.m:16
    return azimuth,elevation,r
    
if __name__ == '__main__':
    pass
    