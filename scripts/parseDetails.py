# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def parseDetails(details=None,name=None,*args,**kwargs):
    varargin = parseDetails.varargin
    nargin = parseDetails.nargin

    vec=sscanf(details,strcat(name,'_n=%g_l=%g_r=%g_k=%g_bgEps=%g_sphrEps=%g+i%g_grid=%d_range=%g,%g_d=%g_direction=(%g,%g,%g)_position=(%g,%g,%g)'))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:2
    maxL=vec(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:3
    maxN=vec(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:4
    a=vec(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:5
    k=vec(4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:6
    bg_Nindx=sqrt(vec(5))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:7
    sphr_Nindx=sqrt(vec(6) + dot(1j,vec(7)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:8
    len_=vec(8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:9
    range_=vec(arange(9,10))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:10
    d=vec(11)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:11
    oD=vec(arange(12,14))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:12
    pD=vec(arange(15,17))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/parseDetails.m:13
    return maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,range_,d,oD,pD
    
if __name__ == '__main__':
    pass
    