# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadFieldsForPoynting(bg_Nindx=None,orientation=None,q=None,*args,**kwargs):
    varargin = loadFieldsForPoynting.varargin
    nargin = loadFieldsForPoynting.nargin

    # a = 20*10^-9;
# k = 1.152*10^7;
    l=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:4
    n=25
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:5
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:6
    addpath(genpath('..'))
    #len = 100;
    
    close_('all')
    mode=''
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:11
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:12
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:13
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:14
    #Zr = load('../poyntingComsol/Ez_z_dipole.txt');
    
    len_=58
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:17
    range_=dot(0.1995,10 ** - 6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:18
    load(sprintf('data/comsol/poynting_len=%d_%s.mat',len_,orientation),'poynting')
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:21
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:22
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:23
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:24
    displayFields(poynting,0,0,X,Y,Z,n,l,m,0,0,10 ** 30,'')
    #second resolution
# len = 30;
# range = 0.348*10^-6;
# load(sprintf('data/comsol/poynting_len=#d_#s.mat',len,orientation),'poynting');
# 
# x = linspace(-range,range,len);
# y = linspace(-range,range,len);
# z = linspace(-range,range,len);
# [X,Y,Z] = meshgrid(x,y,z);
# 
# displayFields( poynting , 0 , 0 ,X,Y,Z, n,l,m,0,0, 10^30,'');
    
    data=load('Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:42
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:43
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:46
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:47
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:48
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:50
    #k = 2*pi/lambda(j);
#sphr_Nindx = sqrt(permittivity(j));
    
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:54
    sphr_Nindx=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:55
    
    #bg_Nindx = 2.1;
    
    #len = 58;
    
    maxL=12
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:61
    maxN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:62
    accN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:63
    accL=9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:64
    #q = 2;
    sphrG=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:67
    if (orientation == 'r'):
        serialNum=1 + q + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:69
        ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,'POYNT',range_,accN,accL,2,10 ** 30,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:70
    else:
        serialNum=2 + q + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:72
        ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,'POYNT',range_,accN,accL,2,10 ** 30,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:73
    
    name1=sprintf('GEN_{n=1-%d,l=1-%d}',accN,accL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:75
    accN=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:78
    accL=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:79
    #sphrG = loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len,'GEN');
    if (orientation == 'r'):
        serialNum=1 + q + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:83
        poyntingGEN,EyGEN,EzGEN=displayFieldData(sphrG,'POYNT',range_,accN,accL,2,10 ** 30,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:84
    else:
        serialNum=2 + q + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:86
        poyntingGEN,EyGEN,EzGEN=displayFieldData(sphrG,'POYNT',range_,accN,accL,2,10 ** 30,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:87
    
    name2=sprintf('GEN_{n=1-%d,l=1-%d}',accN,accL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:89
    ExGEN[isnan(poynting)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:90
    # EyGEN(isnan(EyRe)) = 0 ;
# EzGEN(isnan(EzRe)) = 0 ;
    poynting[isnan(poynting)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:93
    # EyRe(isnan(EyRe)) = 0 ;
# EzRe(isnan(EzRe)) = 0 ;
    
    accN=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:97
    accL=9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:98
    if (orientation == 'r'):
        serialNum=1 + q + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:101
        poyntingGEN2,EyGEN,EzGEN=displayFieldData(sphrG,'POYNT',range_,accN,accL,2,10 ** 30,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:102
    else:
        serialNum=2 + q + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:104
        poyntingGEN2,EyGEN,EzGEN=displayFieldData(sphrG,'POYNT',range_,accN,accL,2,10 ** 30,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:105
    
    name3=sprintf('GEN_{n=1-%d,l=1-%d}',accN,accL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:107
    ExGEN[isnan(poynting)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:109
    # EyGEN(isnan(EyRe)) = 0 ;
# EzGEN(isnan(EzRe)) = 0 ;
    poynting[isnan(poynting)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:112
    diffX=(poynting - ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:114
    diffY=(poynting - poyntingGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:115
    diffZ=(poynting - poyntingGEN2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:116
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:117
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:118
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:119
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:120
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:121
    
    ext=r > dot(a,3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:123
    insd=r < dot(280,10 ** - 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:124
    errX=sqrt(multiply(dot(diffX ** 2 / ExGEN ** 2.0,(ext)),insd))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:125
    errY=dot(diffY ** 2 / poyntingGEN ** 2.0,(multiply(ext,insd)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:126
    errZ=dot(diffZ ** 2 / poyntingGEN2 ** 2.0,(multiply(ext,insd)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:127
    pointsNumX=sum(sum(sum(real(multiply(multiply(ExGEN,(ext)),insd)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:130
    pointsNumY=sum(sum(sum(real(multiply(multiply(poyntingGEN,(ext)),insd)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:131
    pointsNumZ=sum(sum(sum(real(multiply(multiply(poyntingGEN2,(ext)),insd)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:132
    sprintf('relative error')
    sqrt(sum(sum(sum(real(multiply(multiply(diffX,insd),(ext))) ** 2))) / pointsNumX)
    sqrt(sum(sum(sum(real(multiply(multiply(diffY,(ext)),insd)) ** 2))) / pointsNumY)
    sqrt(sum(sum(sum(real(multiply(multiply(diffZ,(ext)),insd)) ** 2))) / pointsNumZ)
    figure
    fontsize=16
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:138
    subplot(1,3,1)
    st=len_ / 2 + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:140
    tmp1=dot(Y(arange(st,end()),len_ / 2,len_ / 2),10 ** 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:142
    semilogy(tmp1,poynting(arange(st,end()),len_ / 2,len_ / 2),'r',tmp1,ExGEN(arange(st,end()),len_ / 2,len_ / 2),'g',tmp1,poyntingGEN(arange(st,end()),len_ / 2,len_ / 2),'b',tmp1,poyntingGEN2(arange(st,end()),len_ / 2,len_ / 2),'k',concat([20,20]),concat([min(poyntingGEN2(arange(st,end()),len_ / 2,len_ / 2)),max(poyntingGEN2(arange(st,end()),len_ / 2,len_ / 2))]),'--k')
    title('X direction','fontsize',fontsize + 4)
    xlabel('r [nm]','fontsize',fontsize)
    ylabel('Poynting vector','fontsize',fontsize)
    legend('Comsol',name1,name2,name3)
    set(gca,'fontsize',fontsize)
    subplot(1,3,2)
    st=len_ / 2 + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:153
    nd=len_ / 2 + len_ / 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:154
    tmp1=dot(Y(arange(st,nd),len_ / 2,len_ / 2),10 ** 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:157
    semilogy(tmp1,poynting(arange(st,nd),len_ / 2,len_ / 2),'r',tmp1,ExGEN(arange(st,nd),len_ / 2,len_ / 2),'g',tmp1,poyntingGEN(arange(st,nd),len_ / 2,len_ / 2),'b',tmp1,poyntingGEN2(arange(st,nd),len_ / 2,len_ / 2),'k',concat([20,20]),concat([min(poyntingGEN2(arange(st,end()),len_ / 2,len_ / 2)),max(poyntingGEN2(arange(st,end()),len_ / 2,len_ / 2))]),'--k')
    title('X direction','fontsize',fontsize + 4)
    xlabel('r [nm]','fontsize',fontsize)
    ylabel('Poynting vector','fontsize',fontsize)
    legend('Comsol',name1,name2,name3)
    set(gca,'fontsize',fontsize)
    subplot(1,3,3)
    st=len_ / 2 + len_ / 4 + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:168
    nd=len_ - 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:169
    tmp1=dot(Y(arange(st,nd),len_ / 2,len_ / 2),10 ** 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldsForPoynting.m:170
    semilogy(tmp1,poynting(arange(st,nd),len_ / 2,len_ / 2),'r',tmp1,ExGEN(arange(st,nd),len_ / 2,len_ / 2),'g',tmp1,poyntingGEN(arange(st,nd),len_ / 2,len_ / 2),'b',tmp1,poyntingGEN2(arange(st,nd),len_ / 2,len_ / 2),'k')
    title('X direction','fontsize',fontsize + 4)
    xlabel('r [nm]','fontsize',fontsize)
    ylabel('Poynting vector','fontsize',fontsize)
    legend('Comsol',name1,name2,name3)
    set(gca,'fontsize',fontsize)
    #     tmp1 = X(len/2,st:end,len/2)*10^9;
#      semilogy(tmp1,poynting(len/2,st:end,len/2),'r',tmp1,ExGEN(len/2,st:end,len/2),'g',tmp1,poyntingGEN(len/2,st:end,len/2),'b',tmp1,poyntingGEN2(len/2,st:end,len/2),'k');
#     hold on
#     title('Y direction','fontsize',fontsize+4);
#     xlabel('r [nm]','fontsize',fontsize);
#     ylabel('Poynting vector','fontsize',fontsize);
#     legend('Comsol',name1,name2,name3)
#     set(gca,'fontsize',fontsize);   
#     hold off
#     subplot(1,3,3);
#     tmp1 = Z(len/2,len/2,st:end)*10^9;
#     tmp2 = poynting(len/2,len/2,st:end);
#     tmp3 = ExGEN(len/2,len/2,st:end);
#     tmp4 = poyntingGEN(len/2,len/2,st:end);
#     tmp5 = poyntingGEN2(len/2,len/2,st:end);
#     
#     semilogy(tmp1(:),tmp2(:),'r',tmp1(:),tmp3(:),'g',tmp1(:),tmp4(:),'b',tmp1(:),tmp5(:),'k',[20,20],[min(tmp5(:)),max(tmp5(:))],'--k');
#     hold on
# 
#      title('Z direction','fontsize',fontsize+4);
#     xlabel('r [nm]','fontsize',fontsize);
#     ylabel('Poynting vector','fontsize',fontsize);
#     legend('Comsol',name1,name2,name3,'r = a')
#     set(gca,'fontsize',fontsize);
    hold('off')
    return errX,errY,errZ
    
if __name__ == '__main__':
    pass
    