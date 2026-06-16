# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveManySphrsNew(Nindx_bg=None,radius=None,*args,**kwargs):
    varargin = saveManySphrsNew.varargin
    nargin = saveManySphrsNew.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:2
    ordersN=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:3
    # 
# data = load('../data/palik_Au.txt');
# data = epsiInterpulation(data(1:30,1:3),90);
    
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=0.633
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:10
    # permittivity = data(:,2) + data(:,3)*1i;
# a = 2*10^-8;
#rD = [3*a;pi/4;pi];
    len_=100
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:14
    # q = 0.633;
    k=dot(2,pi) / lambda_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:16
    for aindx in arange(1,length(radius)).reshape(-1):
        for p in arange(1,length(Nindx_bg)).reshape(-1):
            a=radius(aindx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:19
            Nindx=sqrt(2.25)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:20
            sphrG=saveSphr(maxL,ordersN,a,k,Nindx,Nindx_bg(p),len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/saveManySphrsNew.m:21
            fprintf('finish sphr %f\n',dot(a,k))
    