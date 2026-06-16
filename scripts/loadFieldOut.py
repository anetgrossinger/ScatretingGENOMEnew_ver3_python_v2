# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadFieldOut(bg_Nindx=None,mode=None,*args,**kwargs):
    varargin = loadFieldOut.varargin
    nargin = loadFieldOut.nargin

    #a = 20*10^-9;
#k = 1.152*10^7;
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:4
    n=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:5
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:6
    addpath(genpath('..'))
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:8
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:10
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:11
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:12
    #Zr = load('../poyntingComsol/Ez_z_dipole.txt');
    
    #  Xt = load('../poyntingComsol/sphere_point_dipole_a=10_rdp=40_dir=0_0_1_Ex.txt');
#  Yt = load('../poyntingComsol/sphere_point_dipole_a=10_rdp=40_dir=0_0_1_Ey.txt');
#  Zt = load('../poyntingComsol/sphere_point_dipole_a=10_rdp=40_dir=0_0_1_Ez.txt');
    
    Xt=load('../poyntingComsol/sphere_point_dipole_a=10_rdp=40_dir=0_1_0_Ex.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:19
    Yt=load('../poyntingComsol/sphere_point_dipole_a=10_rdp=40_dir=0_1_0_Ey.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:20
    Zt=load('../poyntingComsol/sphere_point_dipole_a=10_rdp=40_dir=0_1_0_Ez.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:21
    Ex=reshape(Xt(arange(),4),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:24
    Ey=reshape(Yt(arange(),4),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:25
    Ez=reshape(Zt(arange(),4),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:26
    # x = reshape(Xt(:,1),len,len,len);
# y = reshape(Xt(:,2),len,len,len);
# z = reshape(Xt(:,3),len,len,len);
    
    ExRe=zeros(30,30,30)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:31
    EyRe=zeros(30,30,30)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:32
    EzRe=zeros(30,30,30)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:33
    for q in arange(11,40).reshape(-1):
        ExRe[arange(),arange(),q - 10]=transpose(Ex(arange(11,40),arange(11,40),q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:35
        EyRe[arange(),arange(),q - 10]=transpose(Ey(arange(11,40),arange(11,40),q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:36
        EzRe[arange(),arange(),q - 10]=transpose(Ez(arange(11,40),arange(11,40),q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:37
    
    #  ExRe = Ex(11:40,11:40,11:40);
#  EyRe = Ey(11:40,11:40,11:40);
#  EzRe = Ez(11:40,11:40,11:40);
#the coordinates are transposed
    X,Y,Z=meshgrid(arange(- 0.348,0.348,0.024),arange(- 0.348,0.348,0.024),arange(- 0.348,0.348,0.024),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:43
    #dispx = [x(floor(sphr.len/2))];
    displayFields(ExRe,EyRe,EzRe,X,Y,Z,n,l,m,0,0,10 ** 16,'')
    addpath(genpath('..'))
    data=load('Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:48
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:49
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:52
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:53
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:54
    #k = 2*pi/lambda(j);
#sphr_Nindx = sqrt(permittivity(j));
    
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:58
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:59
    sphr_Nindx=sqrt(- 8.2008 + 1.72626j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:61
    #bg_Nindx = 2.1;
    range_=dot(0.348,10 ** - 6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:63
    len_=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:64
    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:66
    maxN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:67
    accN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:68
    accL=6
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:69
    sphrG=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:71
    ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,sprintf('GEN%s','PS'),range_,accN,accL,2,10 ** 16,true,0,1,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:72
    #sphrG = loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len,'MIEPS');
#[ExGEN,EyGEN,EzGEN] = displayFieldData(sphrG,sprintf('MIE#s','PS'),range,accN,accL,2,10^16,true,0,1);
    ExGEN[isnan(ExRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:75
    EyGEN[isnan(EyRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:76
    EzGEN[isnan(EzRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:77
    ExRe[isnan(ExRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:78
    EyRe[isnan(EyRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:79
    EzRe[isnan(EzRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:80
    diffX=(ExRe - ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:82
    diffY=(EyRe - EyGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:83
    diffZ=(EzRe - EzGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:84
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:85
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:86
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:87
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:88
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:89
    
    ext=r > dot(a,3.4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:91
    errX=dot(diffX ** 2 / ExRe ** 2.0,(ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:92
    errY=dot(diffY ** 2 / EyRe ** 2.0,(ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:93
    errZ=dot(diffZ ** 2 / EzRe ** 2.0,(ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:94
    
    pointsNumX=sum(sum(sum(real(multiply(ExRe,(ext))) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:96
    pointsNumY=sum(sum(sum(real(multiply(EyRe,(ext))) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:97
    pointsNumZ=sum(sum(sum(real(multiply(EzRe,(ext))) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadFieldOut.m:98
    sprintf('relative error')
    sqrt(sum(sum(sum(real(multiply(diffX,(ext))) ** 2))) / pointsNumX)
    sqrt(sum(sum(sum(real(multiply(diffY,(ext))) ** 2))) / pointsNumY)
    sqrt(sum(sum(sum(real(multiply(diffZ,(ext))) ** 2))) / pointsNumZ)
    return errX,errY,errZ
    
if __name__ == '__main__':
    pass
    