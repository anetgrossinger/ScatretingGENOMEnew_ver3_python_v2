# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def poyntingRscript(Nindx_bg=None,orientation=None,*args,**kwargs):
    varargin = poyntingRscript.varargin
    nargin = poyntingRscript.nargin

    maxL=12
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:2
    ordersN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:3
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:4
    n=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:5
    normal2plane='Y'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:6
    addpath(genpath('..'))
    data=load('data/palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:8
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:9
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:13
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:14
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:15
    len_=100
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:16
    steps=copy(len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:17
    greenIm=zeros(steps,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:18
    range_=dot(2,a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:20
    if (or_(orientation == 'T',orientation == 't')):
        dD=concat([[0],[0],[- 1]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:23
    else:
        if (or_(orientation == 'R',orientation == 'r')):
            dD=concat([[1],[0],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:26
        else:
            dD=concat([[1],[1],[1]]) / sqrt(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:28
    
    #rD = [3*a;pi/4;pi];
    r=linspace(a,dot(4,a),steps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:33
    th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:34
    phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:35
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:36
    #for q = 1:steps
#     k = 2*pi/lambda(j);
#     Nindx = sqrt(permittivity(j));
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:41
    sphr_Nindx=sqrt(- 8.2008 + 1.72626j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:42
    rD=concat([[a / 2],[0.0001],[pi / 2]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:43
    sphrG=saveSphr(maxL,ordersN,a,k,sphr_Nindx,Nindx_bg,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:44
    
    poynting=Poynting_vector_full(r,th,phi,sphrG,dD,rD,'E')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:46
    
    #end
    
    name=sprintf('poynting%s',orientation)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:50
    fileName=sprintf('data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,sphrG.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/poyntingRscript.m:51
    save(fileName,'r','poynting')
    return
    
if __name__ == '__main__':
    pass
    