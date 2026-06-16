# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def errorGENOME(l=None,m=None,name=None,mode=None,maxN=None,len_=None,toSave=None,p=None,*args,**kwargs):
    varargin = errorGENOME.varargin
    nargin = errorGENOME.nargin

    #close all
#len = 50;
    
    step=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:5
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:6
    load('data/sphrData.mat','sphr')
    range_=dot(sphr.a,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:8
    h=dot(range_,2) / len_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:9
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:10
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:11
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:12
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:13
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:14
    resX=zeros(p,maxN / step)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:15
    resY=zeros(p,maxN / step)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:16
    resZ=zeros(p,maxN / step)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:17
    q=copy(l)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:18
    
    
    name1=sprintf('%s%s_l=%d_m=%d',name,mode,l,m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:21
    load(sprintf('data/mat/%s_r%g_k%g_eps%g_grid%d.mat',name1,sphr.a,sphr.k,sphr.epi,len_),'Ex','Ey','Ez')
    ExMIE=copy(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:23
    EyMIE=copy(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:24
    EzMIE=copy(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:25
    #    name1 = sprintf('#s#s_GENOME_n=#d_l=#d_m=#d',name,mode,1,1,m);
#    load(sprintf('data/new/#s_r#g_k#g_eps#g_grid#d.mat',name1,sphr.a,sphr.k,sphr.epi,len),'Ex','Ey','Ez');
#    ExTot = Ex;
#    EyTot = Ey;
#    EzTot = Ez;
    indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:32
    for n in arange(1,maxN,step).reshape(-1):
        name2=sprintf('%s%s_GENOME_n=%d_l=%d_m=%d',name,mode,n,l,m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:34
        load(sprintf('data/mat/%s_r%g_k%g_eps%g_grid%d.mat',name2,sphr.a,sphr.k,sphr.epi,len_),'Ex','Ey','Ez')
        diffX=(ExMIE - (Ex))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:37
        diffY=(EyMIE - (Ey))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:38
        diffZ=(EzMIE - (Ez))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:39
        ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:41
        insd=logical_not(ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:42
        pointsNum=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:43
        resX[q,indx]=sqrt(sum(sum(sum(real(multiply(diffX,(ext + insd))) ** 2))) / sum(sum(sum(real(multiply(ExMIE,(ext + insd))) ** 2)))) / pointsNum
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:44
        resY[q,indx]=sqrt(sum(sum(sum(real(multiply(diffY,(ext + insd))) ** 2))) / sum(sum(sum(real(multiply(EyMIE,(ext + insd))) ** 2)))) / pointsNum
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:46
        resZ[q,indx]=sqrt(sum(sum(sum(real(multiply(diffZ,(ext + insd))) ** 2))) / sum(sum(sum(real(multiply(EzMIE,(ext + insd))) ** 2)))) / pointsNum
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:48
        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:50
    
    #     diffX = (ExMIE - (ExTot -Ex));
#     diffY = (EyMIE - (EyTot -Ey ));
#     diffZ = (EzMIE - (EzTot -Ez));
#     
#     ext = r>sphr.a;
#      insd = ~ext;#r<sphr.a-h;
#      pointsNum = 1;#sum(sum(sum(ext+insd)));
#     resX(q,indx) = sqrt(sum(sum(sum(real(diffX.*(ext+insd)).^2)))...
#         /sum(sum(sum(real(ExMIE.*(ext+insd)).^2))))/pointsNum;
#     resY(q,indx) = sqrt(sum(sum(sum(real(diffY.*(ext+insd)).^2)))...
#         /sum(sum(sum(real(EyMIE.*(ext+insd)).^2))))/pointsNum;
#     resZ(q,indx) = sqrt(sum(sum(sum(real(diffZ.*(ext+insd)).^2)))...
#     /sum(sum(sum(real(EzMIE.*(ext+insd)).^2))))/pointsNum;
    
    #end
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/errorGENOME.m:67
    subplot(1,3,1)
    ploting(arange(1,maxN,step),resX(l,arange()),'d',sprintf(' X component\n ',mode,l,m),'','relative error',16)
    #    for q = p-1:-1:1
#     semilogy(1:step:maxN,resX(q,:),'d','Color',decimalToBinaryVector(q,3));
#    end
    subplot(1,3,2)
    ploting(arange(1,maxN,step),resY(l,arange()),'d',sprintf(' Y component\n',mode,l,m),'number of GENOME modes','',16)
    #    for q = p-1:-1:1
#         semilogy(1:step:maxN,resY(q,:),'d','Color',decimalToBinaryVector(q,3));
#    end
    subplot(1,3,3)
    ploting(arange(1,maxN,step),resZ(l,arange()),'d',sprintf(' Z component\n',mode,l,m),'','',16)
    #    for q = p-1:-1:1
#       semilogy(1:step:maxN,resZ(q,:),'d','Color',decimalToBinaryVector(q,3));
#    end
    
    if (toSave):
        saveas(h,sprintf('figures/2D/%s_r%g_k%g_eps%g_grid%d.fig',name1,sphr.a,sphr.k,sphr.epi,len_))
    