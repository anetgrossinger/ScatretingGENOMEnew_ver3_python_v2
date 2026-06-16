# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveManySphrs(Nindx_bg=None,radius=None,len_=None,*args,**kwargs):
    varargin = saveManySphrs.varargin
    nargin = saveManySphrs.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:2
    ordersN=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:3
    data=load('../data/palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:5
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:6
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:10
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:11
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:12
    #rD = [3*a;pi/4;pi];
    len_=100
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:14
    for aindx in arange(1,length(radius)).reshape(-1):
        for p in arange(1,length(Nindx_bg)).reshape(-1):
            for q in arange(1,length(data)).reshape(-1):
                k=dot(2,pi) / lambda_(q)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:18
                a=radius(aindx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:19
                Nindx=sqrt(permittivity(q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:20
                sphrG=saveSphr(maxL,ordersN,a,k,Nindx,Nindx_bg(p),len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrs.m:21
    