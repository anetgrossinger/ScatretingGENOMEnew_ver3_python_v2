# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadMagneticField(bg_Nindx=None,mode=None,orientation=None,*args,**kwargs):
    varargin = loadMagneticField.varargin
    nargin = loadMagneticField.nargin

    # a = 20*10^-9;
# k = 1.152*10^7;
    accN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:4
    accL=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:5
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:6
    addpath(genpath('..'))
    len_=58
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:8
    close_('all')
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:10
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:11
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:12
    #Zr = load('../poyntingComsol/Ez_z_dipole.txt');
    range_=dot(0.1995,10 ** - 6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:14
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:15
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:16
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:17
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:18
    if (orientation == 'r'):
        Ex,Ey,Ez=ComsolLoad('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100_H',mode,100,len_,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:20
    else:
        Ex,Ey,Ez=ComsolLoad('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100_H',mode,100,len_,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:22
    
    ExRe,EyRe,EzRe=myCart2sphr(Ex,Ey,Ez,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:24
    displayFields(ExRe,EyRe,EzRe,X,Y,Z,accN,accL,m,0,0,10 ** 13,'')
    figure
    plot(Y(arange((len_ / 2 + 2),end()),len_ / 2,len_ / 2),EzRe(arange((len_ / 2 + 2),end()),len_ / 2,len_ / 2))
    ## GENOME + comparing
    addpath(genpath('..'))
    data=load('Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:33
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:34
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:37
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:38
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:39
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:41
    #k = 2*pi/lambda(j);
#sphr_Nindx = sqrt(permittivity(j));
    
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:45
    sphr_Nindx=sqrt(- 8.2008 + 1.72626j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:46
    #bg_Nindx = 2.1;
#range = 0.348*10^-6;
    len_=58
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:50
    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:52
    maxN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:53
    accN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:54
    accL=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:55
    sphrG=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:57
    if (orientation == 'r'):
        serialNum=1 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:59
        ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,sprintf('GEN%s','PSH'),range_,accN,accL,2,10 ** 13,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:60
    else:
        serialNum=2 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:62
        ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,sprintf('GEN%s','PSH'),range_,accN,accL,2,10 ** 13,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:63
    
    #sphrG = loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len,'MIEPS');
#[ExGEN,EyGEN,EzGEN] = displayFieldData(sphrG,sprintf('MIE#s','PS'),range,accN,accL,2,10^16,true,0,1);
    ExGEN[isnan(ExRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:67
    EyGEN[isnan(EyRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:68
    EzGEN[isnan(EzRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:69
    ExRe[isnan(ExRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:70
    EyRe[isnan(EyRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:71
    EzRe[isnan(EzRe)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:72
    diffX=(ExRe - ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:74
    diffY=(EyRe - EyGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:75
    diffZ=(EzRe - EzGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:76
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:77
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:78
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:79
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:80
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:81
    
    ext=r > dot(a,1.2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:83
    errX=dot(diffX ** 2 / ExRe ** 2.0,(ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:84
    errY=dot(diffY ** 2 / EyRe ** 2.0,(ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:85
    errZ=dot(diffZ ** 2 / EzRe ** 2.0,(ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:86
    displayFields(errX,errY,errZ,X,Y,Z,n,l,m,0,0,1,'')
    displayFields(multiply(diffX,ext),multiply(diffY,ext),multiply(diffZ,ext),X,Y,Z,n,l,m,0,0,0,'')
    
    pointsNumX=sum(sum(sum(real(multiply(ExRe,(ext))) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:91
    pointsNumY=sum(sum(sum(real(multiply(EyRe,(ext))) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:92
    pointsNumZ=sum(sum(sum(real(multiply(EzRe,(ext))) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadMagneticField.m:93
    sprintf('relative error')
    sqrt(sum(sum(sum(real(multiply(diffX,(ext))) ** 2))) / pointsNumX)
    sqrt(sum(sum(sum(real(multiply(diffY,(ext))) ** 2))) / pointsNumY)
    sqrt(sum(sum(sum(real(multiply(diffZ,(ext))) ** 2))) / pointsNumZ)
    return errX,errY,errZ
    
if __name__ == '__main__':
    pass
    