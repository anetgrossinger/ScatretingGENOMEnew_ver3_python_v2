# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFieldDataCmp(name1=None,name2=None,range_=None,len_=None,n=None,l=None,m=None,level=None,axisVal=None,nameForPlot=None,*args,**kwargs):
    varargin = displayFieldDataCmp.varargin
    nargin = displayFieldDataCmp.nargin

    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:2
    load('data/sphrData.mat','sphr')
    load(sprintf('data/new/%s_r%g_k%g_eps%g_grid%d.mat',name1,sphr.a,sphr.k,sphr.epi,len_),'Ex','Ey','Ez')
    Ex1=copy(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:5
    Ey1=copy(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:6
    Ez1=copy(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:7
    ExR1=real(Ex1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:8
    EyR1=real(Ey1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:9
    EzR1=real(Ez1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:10
    load('data/sphrData.mat','sphr')
    load(sprintf('data/new/%s_r%g_k%g_eps%g_grid%d.mat',name2,sphr.a,sphr.k,sphr.epi,len_),'Ex','Ey','Ez')
    Ex2=copy(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:14
    Ey2=copy(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:15
    Ez2=copy(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:16
    ExR2=real(Ex2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:17
    EyR2=real(Ey2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:18
    EzR2=real(Ez2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:19
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:21
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:22
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:23
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:24
    
    dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldDataCmp.m:27
    
    
    displayFieldsCmp(ExR1,EyR1,EzR1,ExR2,EyR2,EzR2,X,Y,Z,n,l,m,dispx,level,axisVal,nameForPlot)
    return Ex1,Ey1,Ez1,Ex2,Ey2,Ez2
    
if __name__ == '__main__':
    pass
    