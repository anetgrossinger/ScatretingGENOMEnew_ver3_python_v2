# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveManySphrsMie(Nindx_bg=None,*args,**kwargs):
    varargin = saveManySphrsMie.varargin
    nargin = saveManySphrsMie.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:2
    ordersN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:3
    addpath(genpath('..'))
    data=load('data/Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:5
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:6
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:10
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:11
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:12
    len_=26
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:13
    #rD = [3*a;pi/4;pi];
    
    for q in arange(1,length(data)).reshape(-1):
        k=dot(2,pi) / lambda_(q)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:17
        Nindx=sqrt(permittivity(q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:18
        sphrG=saveSphr(maxL,ordersN,a,k,Nindx,Nindx_bg,len_,'MIEPSIn')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveManySphrsMie.m:19
    