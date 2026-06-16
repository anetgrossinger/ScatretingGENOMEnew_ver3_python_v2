# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def errorGENOMEpoint(l=None,m=None,name=None,mode=None,maxN=None,len_=None,toSave=None,x=None,y=None,z=None,*args,**kwargs):
    varargin = errorGENOMEpoint.varargin
    nargin = errorGENOMEpoint.nargin

    #close all
#len = 50;
    
    step=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:5
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:6
    load('data/sphrData.mat','sphr')
    range_=dot(sphr.a,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:8
    h=dot(range_,2) / len_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:9
    name1=sprintf('%s%s_l=%d_m=%d',name,mode,l,m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:11
    load(sprintf('data/new/%s_r%g_k%g_eps%g_grid%d.mat',name1,sphr.a,sphr.k,sphr.epi,len_),'Ex','Ey','Ez')
    ExMIE=copy(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:13
    EyMIE=copy(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:14
    EzMIE=copy(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:15
    resX=zeros(1,maxN / step)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:16
    resY=zeros(1,maxN / step)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:17
    resZ=zeros(1,maxN / step)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:18
    indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:19
    for n in arange(1,maxN,step).reshape(-1):
        name2=sprintf('%s%s_GENOME_n=%d_l=%d_m=%d',name,mode,n,l,m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:21
        load(sprintf('data/new/%s_r%g_k%g_eps%g_grid%d.mat',name2,sphr.a,sphr.k,sphr.epi,len_),'Ex','Ey','Ez')
        resX[indx]=abs(real(ExMIE(x,y,z) - Ex(x,y,z)) / real(ExMIE(x,y,z)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:24
        resY[indx]=abs(real(EyMIE(x,y,z) - Ey(x,y,z)) / real(EyMIE(x,y,z)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:25
        resZ[indx]=abs(real(EzMIE(x,y,z) - Ez(x,y,z)) / real(EzMIE(x,y,z)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:27
        #      pointsNum = length(x)*length(y)*length(z);
#     resX(indx) = sqrt(sum(sum(sum(real(diffX).^2)))...
#         /sum(sum(sum(real(ExMIE(x,y,z)).^2))))/pointsNum;
#     resY(indx) = sqrt(sum(sum(sum(real(diffY).^2)))...
#         /sum(sum(sum(real(EyMIE(x,y,z))))))/pointsNum;
#     resZ(indx) = sqrt(sum(sum(sum(real(diffZ).^2)))...
#     /sum(sum(sum(real(EzMIE(x,y,z)).^2))))/pointsNum;
        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:36
    
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOMEpoint.m:38
    subplot(1,3,1)
    ploting(arange(1,maxN,step),resX,'d',sprintf(' X component\n ',mode,l,m),'','relative error',16)
    subplot(1,3,2)
    ploting(arange(1,maxN,step),resY,'d',sprintf(' Y component\n',mode,l,m),'number of GENOME modes','',16)
    subplot(1,3,3)
    ploting(arange(1,maxN,step),resZ,'d',sprintf(' Z component\n',mode,l,m),'','',16)
    
    #  polyfit(log(1:step:maxN),log(resY),1)
 #  polyfit(log(1:step:maxN),log(resZ),1)
    if (toSave):
        saveas(h,sprintf('figures/2D/%s_r%g_k%g_eps%g_grid%d.fig',name1,sphr.a,sphr.k,sphr.epi,len_))
    