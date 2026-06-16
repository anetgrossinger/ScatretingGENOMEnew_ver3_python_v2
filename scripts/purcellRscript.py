# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def purcellRscript(Nindx_bg=None,orientation=None,*args,**kwargs):
    varargin = purcellRscript.varargin
    nargin = purcellRscript.nargin

    maxL=20
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:2
    ordersN=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:3
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:4
    n=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:5
    normal2plane='Y'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:6
    addpath(genpath('..'))
    data=load('data/palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:8
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:9
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:13
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:14
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:15
    steps=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:16
    greenIm=zeros(steps,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:17
    range_=dot(2,a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:19
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:20
    if (orientation == 'T'):
        dD=concat([[0],[1],[1]]) / sqrt(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:22
    else:
        if (orientation == 'R'):
            dD=concat([[1],[0],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:25
        else:
            dD=concat([[1],[1],[1]]) / sqrt(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:27
    
    #rD = [3*a;pi/4;pi];
    r=linspace(dot(0.05,a),dot(2,a),steps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:32
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:33
    for q in arange(1,steps).reshape(-1):
        # k = 2*pi/lambda(j);
    #Nindx = sqrt(permittivity(j));
        k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:38
        sphr_Nindx=sqrt(- 8.2008 + 1.72626j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:39
        rD=concat([[r(q)],[0.0001],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:40
        sphrG=loadSphr(maxL,ordersN,a,k,sphr_Nindx,Nindx_bg,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:41
        greenIm[q]=Purcellrate1(sphrG,dD,rD)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:43
    
    name=sprintf('GreenImag%s',orientation)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:47
    fileName=sprintf('data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,sphrG.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/purcellRscript.m:48
    save(fileName,'r','greenIm')
    return
    
if __name__ == '__main__':
    pass
    