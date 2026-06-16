# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def poyntingRscript3D(Nindx_bg=None,orientation=None,q=None,*args,**kwargs):
    varargin = poyntingRscript3D.varargin
    nargin = poyntingRscript3D.nargin

    maxL=12
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:2
    ordersN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:3
    l=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:4
    n=6
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:5
    normal2plane='Y'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:6
    addpath(genpath('..'))
    data=load('data/palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:8
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:9
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:13
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:14
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:15
    range_=dot(0.1995,10 ** - 6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:16
    len_=58
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:17
    steps=copy(len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:18
    greenIm=zeros(steps,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:19
    #range = 2*a;
    rD=concat([[a / 2],[1e-05],[pi / 2]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:22
    if (or_(orientation == 'T',orientation == 't')):
        dD=concat([[0],[1],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:24
    else:
        if (or_(orientation == 'R',orientation == 'r')):
            dD=concat([[1],[0],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:27
        else:
            dD=concat([[1],[1],[1]]) / sqrt(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:29
    
    #rD = [3*a;pi/4;pi];
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:34
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:35
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:36
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:37
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:38
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:39
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:40
    #for q = 1:steps
#     k = 2*pi/lambda(j);
#     Nindx = sqrt(permittivity(j));
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:45
    if (q == 0):
        sphr_Nindx=sqrt(- 8.2008 + 1.72626j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:47
    else:
        sphr_Nindx=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:49
    
    sphrG=saveSphr(maxL,ordersN,a,k,sphr_Nindx,Nindx_bg,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:51
    
    poynting=Poynting_vector_full(r,th,phi,n,l,sphrG,dD,rD,'E')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:53
    
    #end
    if (orientation == 'r'):
        serialNum=1 + q + dot(n,100) + dot(l,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:57
        saveFieldData(sphrG,poynting,0,0,'POYNT',n,l,range_,0,rD,dD,serialNum)
    else:
        serialNum=2 + q + dot(n,100) + dot(l,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:60
        saveFieldData(sphrG,poynting,0,0,'POYNT',n,l,range_,0,rD,dD,serialNum)
    
    name=sprintf('poynting%s',orientation)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:63
    fileName=sprintf('data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,sphrG.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript3D.m:64
    save(fileName,'r','poynting')
    return
    
if __name__ == '__main__':
    pass
    