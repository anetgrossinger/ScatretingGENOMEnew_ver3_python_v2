# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def lModeCheck(*args,**kwargs):
    varargin = lModeCheck.varargin
    nargin = lModeCheck.nargin

    addpath(genpath('..'))
    #close all;
    Nindx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:4
    
    bg_Nindx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:5
    len_=58
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:7
    a=dot(5,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:8
    k=dot(2,pi) / 563 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:9
    maxL=20
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:10
    maxN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:11
    accN=14
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:12
    accL=14
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:13
    l=copy(accL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:14
    range_=dot(2,a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:15
    rD=concat([a / 2,1e-05,pi / 2])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:16
    dD=concat([1,0,0])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:18
    
    serialNum=copy(l)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:21
    
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:23
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:24
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:25
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:26
    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:27
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:29
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:30
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:31
    coeffTE0=zeros(length(Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:32
    coeffTM0=zeros(length(Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:33
    coeffTE=zeros(length(Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:34
    coeffTM=zeros(length(Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:35
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:36
    sphr=saveSphr(maxL,maxN,a,k,Nindx,bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:37
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:38
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:39
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:40
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:41
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:42
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:43
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:45
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:46
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:47
    ## Calc
    
    G=greentensor(dot(sphr.k,sqrt(sphr.ep)),xD,yD,zD,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:50
    
    G[arange(),1]=dot(G(arange(),1),oD(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:53
    G[arange(),2]=dot(G(arange(),2),oD(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:54
    G[arange(),3]=dot(G(arange(),3),oD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:55
    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:56
    E0=transpose(reshape(vecG,3,len_ ** 3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:57
    Ex=reshape(E0(arange(),1),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:58
    Ey=reshape(E0(arange(),2),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:59
    Ez=reshape(E0(arange(),3),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:60
    dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:61
    ext=r > a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:63
    dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:64
    
    
    #      saveG0Data(maxN,accN,maxL,l,a,k,bg_Nindx,Nindx,len,range,2,rD,dD,serialNum,true);
    mode='Re'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:68
    ExGENre,EyGENre,EzGENre=displayFieldData(sphr,'GENGRN',range_,accN,accL,2,10 ** 7,false,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:69
    
    
    mode='Im'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:72
    ExGENim,EyGENim,EzGENim=displayFieldData(sphr,'GENGRN',range_,accN,accL,2,10 ** 6,false,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:73
    
    #      ExGENre = ExGENre/sphr.k^2; 
#      EyGENre =  EyGENre/sphr.k^2; 
#      EzGENre =  EzGENre/sphr.k^2;
#      
#      ExGENim = ExGENim/sphr.k^2; 
#      EyGENim =  EyGENim/sphr.k^2; 
#      EzGENim =  EzGENim/sphr.k^2;
    
    diffX=(real(Ex) - ExGENre)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:84
    diffY=(real(Ey) - EyGENre)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:85
    diffZ=(real(Ez) - EzGENre)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:86
    
    # y = linspace(-range,range,len);
   # z = linspace(-range,range,len);
   # [X,Y,Z] = meshgrid(x,y,z);
   # [phi,th,r] = cart2sph(X,Y,Z);
     #pointsNum = (len-1)^3;
    
    #insd = r<1-h;
    Lx0,Ly0,Lz0=lMode(xD,yD,zD,ravel(X),ravel(Y),ravel(Z),oD(1),oD(2),oD(3),sphr.a,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:95
    factor1=- 1 / 4 / pi / sphr.epi / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:97
    Lx=dot(multiply(reshape(Lx0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:98
    Ly=dot(multiply(reshape(Ly0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:99
    Lz=dot(multiply(reshape(Lz0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:100
    
    Er,Eth,Ephi=myCart2sphr(Ex,Ey,Ez,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:103
    ErGEN,EthGEN,EphiGEN=myCart2sphr(ExGENre + dot(1j,ExGENim),EyGENre + dot(1j,EyGENim),EzGENre + dot(1j,EzGENim),X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:104
    Ex,Ey,Ez=mySph2cart(Er,Eth,Ephi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:106
    fact=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:108
    factL=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:109
    tmp2=dot(sqrt(2),x)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:110
    displayFields1D(dot(fact,ExGENre) + dot(1j,ExGENim),dot(fact,EyGENre) + dot(1j,EyGENim),dot(fact,EzGENre) + dot(1j,EzGENim),Ex,Ey,Ez,tmp2,'',sphr.a,25,cellarray([]))
    
    
    
    
    #displayFields1D(fact*ErGEN ,fact*EthGEN,fact*EphiGEN,Er,Eth,Ephi,tmp2,'',sphr.a,25,{'GENOME';'Analytic'});
    displayFields1D(dot(fact,ErGEN),dot(fact,EthGEN),dot(fact,EphiGEN),Er,Eth,Ephi,tmp2,'',sphr.a,25,cellarray([]))
    
    
    #   displayFields2D( real(Ex(:,:,25)) , real(Ey(:,:,25)) , real(Ez(:,:,25)) ,X(:,:,25),Y(:,:,25), accN,accL,1,2, 10^7,'','Z',sphr.a);
    
    #displayFields( diffX , diffY , diffZ ,X,Y,Z, accN,accL,1,dispx,3, 10^7,'');
     #displayFields( diffX.^2./real(Ex).^2 , diffY.^2./real(Ey).^2 , diffZ.^2./real(Ez).^2 ,X,Y,Z, accN,accL,1,dispx,3, 1,'');
    
    pointsNumX=sum(sum(sum(real(Ex) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:125
    pointsNumY=sum(sum(sum(real(Ey) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:126
    pointsNumZ=sum(sum(sum(real(Ez) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/lModeCheck.m:127
    sprintf('relative error')
    sqrt(sum(sum(sum((diffX) ** 2))) / pointsNumX)
    sqrt(sum(sum(sum((diffY) ** 2))) / pointsNumY)
    sqrt(sum(sum(sum((diffZ) ** 2))) / pointsNumZ)
    return
    
if __name__ == '__main__':
    pass
    