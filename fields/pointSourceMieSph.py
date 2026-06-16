# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def pointSourceMieSph(maxL=None,maxN=None,a=None,k=None,toSave=None,len_=None,Nindx=None,saveEachL=None,*args,**kwargs):
    varargin = pointSourceMieSph.varargin
    nargin = pointSourceMieSph.nargin

    #planeWaveTE 
#maxL = 5;
#l=1;
#m=1;
#maxN = 7;
    range_=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:7
    #close all
    sourcePosition=concat([[0],[4],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:9
    sourceOrientation=concat([[1],[0],[0]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:10
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:11
    # background properties
    sphr.ep = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:14
    
    # field properties
    sphr.k = copy(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:17
    
    # sphrinder properties
    sphr.a = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:20
    sphr.ordersN = copy(20)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:21
    x,y,z=sphere(len_,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:23
    phi,th,r=cart2sph(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:24
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:25
    #[sphr,X,Y,Z,r,th,phi] = constructSystem(len,range,a,k);
    sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:27
    #calculate E0 via green function
    G=greentensor(sphr.k,sourcePosition(1),sourcePosition(2),sourcePosition(3),ravel(x),ravel(y),ravel(z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:30
    G[arange(),1]=dot(G(arange(),1),sourceOrientation(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:31
    G[arange(),2]=dot(G(arange(),2),sourceOrientation(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:32
    G[arange(),3]=dot(G(arange(),3),sourceOrientation(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:33
    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:34
    E0=transpose(reshape(vecG,3,(len_ + 1) ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:35
    E0x=reshape(E0(arange(),1),len_ + 1,len_ + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:36
    E0y=reshape(E0(arange(),2),len_ + 1,len_ + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:37
    E0z=reshape(E0(arange(),3),len_ + 1,len_ + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:38
    tmpTh=ravel(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:40
    tmpPhi=ravel(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:41
    tmpTh=pi / 2 - tmpTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:42
    E0shp=zeros(3,length(tmpTh))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:43
    for thIndx in arange(1,length(tmpTh)).reshape(-1):
        #for phiIndx = 1:length(tmpPhi)
        E0shp[arange(),thIndx]=cart2sphvec(transpose(E0(thIndx,arange())),dot(tmpPhi(thIndx),180) / pi,dot(tmpTh(thIndx),180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:46
    
    E0shp=transpose(E0shp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:49
    EiPhi=reshape(E0shp(arange(),1),len_ + 1,len_ + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:50
    EiTh=- reshape(E0shp(arange(),2),len_ + 1,len_ + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:51
    EiR=reshape(E0shp(arange(),3),len_ + 1,len_ + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:52
    a,b,c,d=calcCoeff2(sphr,sphr.ep,maxL,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:54
    
    #  resR = zeros(size(r));
#  resTh = zeros(size(th));
#  resPhi = zeros(size(phi));
    posPhi,posTh,posR=cart2sph(sourcePosition(1),sourcePosition(2),sourcePosition(3),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:61
    J=cart2sphvec(sourceOrientation,dot(posPhi,180) / pi,dot(posTh,180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:64
    posTh=pi / 2 - posTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:65
    Jr=J(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:67
    Jth=- J(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:68
    Jphi=J(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:69
    EiRIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:71
    EiThIn=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:72
    EiPhiIn=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:73
    #
    EiROut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:75
    EiThOut=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:76
    EiPhiOut=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:77
    ELR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:80
    ELTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:81
    ELPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:82
    ESR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:85
    ESTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:86
    ESPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:87
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:90
    E0th=ones(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:91
    E0phi=ones(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:92
    coeff=zeros(maxL,maxL + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:94
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            coeff[l,m + 1]=dot(dot(min(m + 1,2),(dot(2.0,l) + 1)) / l / (l + 1) / 4.0,factorial(l - m)) / factorial(l + m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:97
    
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:100
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            #for l = maxL:-1:1
            #   coeff = min(m+1,2)*(2.*((1:maxL) + 1)./(1:maxL)./((1:maxL) + 1)/4.*factorial((1:maxL)-m)./factorial((1:maxL)+m));
            #   l = maxL;
            #source
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(posR,posTh,posPhi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:112
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(posR,posTh,posPhi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:113
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(posR,posTh,posPhi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:114
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(posR,posTh,posPhi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:115
            factor=dot(1j,sphr.k ** 3) / pi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:117
            #         SvO = factor*( MOrJi*Jr *(cos(MOthJi)*cos(Jth) + sin(MOthJi)*sin(Jth)*cos(MOphiJi-Jphi)))*coeff(l,m+1);
#         TvO = factor*( NOrJi*Jr *(cos(NOthJi)*cos(Jth) + sin(NOthJi)*sin(Jth)*cos(NOphiJi-Jphi)))*coeff(l,m+1);
#         PvO = factor*( MOrH*Jr *(cos(MOthH)*cos(Jth) + sin(MOthH)*sin(Jth)*cos(MOphiH-Jphi)));
#         QvO = factor*( NOrH*Jr *(cos(NOthH)*cos(Jth) + sin(NOthH)*sin(Jth)*cos(NOphiH-Jphi)));
            SvO=dot(dot(factor,(dot(MOrJi,Jr) + dot(MOthJi,Jth) + dot(MOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:123
            TvO=dot(dot(factor,(dot(NOrJi,Jr) + dot(NOthJi,Jth) + dot(NOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:124
            PvO=dot(dot(factor,(dot(MOrH,Jr) + dot(MOthH,Jth) + dot(MOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:125
            QvO=dot(dot(factor,(dot(NOrH,Jr) + dot(NOthH,Jth) + dot(NOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:126
            UvO=dot(a(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:129
            VvO=dot(b(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:130
            FvO=dot(c(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:131
            GvO=dot(d(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:132
            #         SvE = factor*( MErJi*Jr *(cos(MEthJi)*cos(Jth) + sin(MEthJi)*sin(Jth)*cos(MEphiJi-Jphi)))*coeff(l,m+1);
#         TvE = factor*( NErJi*Jr *(cos(NEthJi)*cos(Jth) + sin(NEthJi)*sin(Jth)*cos(NEphiJi-Jphi)))*coeff(l,m+1);
#         PvE = factor*( MErH*Jr *(cos(MEthH)*cos(Jth) + sin(MEthH)*sin(Jth)*cos(MEphiH-Jphi)));
#         QvE = factor*( NErH*Jr *(cos(NEthH)*cos(Jth) + sin(NEthH)*sin(Jth)*cos(NEphiH-Jphi)));
            SvE=dot(dot(factor,(dot(MErJi,Jr) + dot(MEthJi,Jth) + dot(MEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:138
            TvE=dot(dot(factor,(dot(NErJi,Jr) + dot(NEthJi,Jth) + dot(NEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:139
            PvE=dot(dot(factor,(dot(MErH,Jr) + dot(MEthH,Jth) + dot(MEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:140
            QvE=dot(dot(factor,(dot(NErH,Jr) + dot(NEthH,Jth) + dot(NEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:141
            UvE=dot(a(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:143
            VvE=dot(b(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:144
            FvE=dot(c(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:145
            GvE=dot(d(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:146
            MOrJ,MOthJ,MOphiJ,MOrH,MOthH,MOphiH=MOFieldDebug(sphr.a,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:149
            NErJ,NEthJ,NEphiJ,NErH,NEthH,NEphiH=NEFieldDebug(sphr.a,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:150
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOFieldDebug(sphr.a,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:152
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEFieldDebug(sphr.a,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:153
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEFieldDebug(sphr.a,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:155
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOFieldDebug(sphr.a,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:156
            MErJ,MEthJ,MEphiJ,MErH,MEthH,MEphiH=MEFieldDebug(sphr.a,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:158
            NOrJ,NOthJ,NOphiJ,NOrH,NOthH,NOphiH=NOFieldDebug(sphr.a,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:159
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvO,GvO,multiply(MOrJ,(logical_not(ext))),multiply(MOthJ,(logical_not(ext))),multiply(MOphiJ,(logical_not(ext))),multiply(NOrJ,(logical_not(ext))),multiply(NOthJ,(logical_not(ext))),multiply(NOphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:161
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvO,VvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:162
            #
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvE,GvE,multiply(MErJ,(logical_not(ext))),multiply(MEthJ,(logical_not(ext))),multiply(MEphiJ,(logical_not(ext))),multiply(NErJ,(logical_not(ext))),multiply(NEthJ,(logical_not(ext))),multiply(NEphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:164
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvE,VvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:165
            #   
      #  [EiROut,EiThOut,EiPhiOut] = EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvO,TvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH);       
      #  [EiROut,EiThOut,EiPhiOut] = EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvE,TvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH);
            # [EiRIn,EiThIn,EiPhiIn] = EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvO,QvO,MOrJi,MOthJi,MOphiJi,NOrJi,NOthJi,NOphiJi);       
       # [EiRIn,EiThIn,EiPhiIn] = EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvE,QvE,MErJi,MEthJi,MEphiJi,NErJi,NEthJi,NEphiJi);
            #        [MrJ,MthJ,MphiJ,MrH,MthH,MphiH] = MEField(r,th,phi,sphr,l,m,sphr.epi);
#        [NrJ,NthJ,NphiJ,NrH,NthH,NphiH] = NOField(r,th,phi,sphr,l,m,sphr.epi);
#         
#        [HiR,HiTh,HiPhi] = HiField(sphr,1,1,l,HiR,HiTh,HiPhi,H0r,H0th,H0phi,ones(1,l),ones(1,l),MrJ.*ext,MthJ.*ext,MphiJ.*ext,NrJ.*ext,NthJ.*ext,NphiJ.*ext);
#        [HLR,HLTh,HLPhi] = HiField(sphr,sphr.epi,1,l,HLR,HLTh,HLPhi,H0r,H0th,H0phi,d,c,MrJ.*(~ext),MthJ.*(~ext),MphiJ.*(~ext),NrJ.*(~ext),NthJ.*(~ext),NphiJ.*(~ext));
#        [HSR,HSTh,HSPhi] = HiField(sphr,1,1,l,HSR,HSTh,HSPhi,H0r,H0th,H0phi,-a,-b,MrH,MthH,MphiH,NrH,NthH,NphiH);
            if (saveEachL):
                #     ext1 = r>posR;
       #     EiR = EiRIn.*(~ext1) + EiROut.*ext1;
        #    EiTh = EiThIn.*(~ext1) + EiThOut.*ext1;
        #    EiPhi = EiPhiIn.*(~ext1) + EiPhiOut.*ext1;
           #[Ex,Ey,Ez] = mySph2cart( EiR.*ext + ESR + ELR  , EiTh.*ext+ ESTh + ELTh   , EiPhi.*ext+ ESPhi + ELPhi    ,th,phi);
                saveFieldData(sphr,Ex + multiply(E0x,(ext)),Ey + multiply(E0y,(ext)),Ez + multiply(E0z,(ext)),sprintf('scattering_field_sphr_PS_MIE_n=%d_l=%d_m=1',maxN,l),len_)
    
    
    ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:191
    EiR=multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:192
    EiTh=multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:193
    EiPhi=multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:194
    #  [Ex,Ey,Ez] = mySph2cart( ESR + ELR.*(~ext)   ,  ESTh + ELTh.*(~ext),  ESPhi + ELPhi.*(~ext)   ,th,phi);
# [Ex,Ey,Ez] = mySph2cart( EiR  , EiTh , EiPhi ,th,phi);
    
    resR=ESR + multiply(ELR,(logical_not(ext))) + multiply(EiR,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:198
    resTh=ESTh + multiply(ELTh,(logical_not(ext))) + multiply(EiTh,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:199
    resPhi=ESPhi + multiply(ELPhi,(logical_not(ext))) + multiply(EiPhi,ext)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:200
    # if(toSave)
#     saveFieldData(sphr,  resR,  resTh,  resPhi,sprintf('scattering_field_sphr_PS_MIE_n=#d_l=#d_m=1',maxN,maxL),len);
# else
#   #  displayFields( real(Ex - E0x.*(~ext)) , real(Ey - E0y.*(~ext)) , real(Ez - E0z.*(~ext)) ,X,Y,Z, maxN,maxL,1,0,2,0.1,'');
#   
#   displayFields( real(resR)) , real(resTh) , real(resPhi) ,X,Y,Z, maxN,maxL,1,0,2,0.1,'');
#     
#   #  displayFields( real(E0x) , real(E0y) , real(E0z) ,X,Y,Z, maxN,maxL,1,1,2,0.1,'');
#  end
    value=pi / 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:210
    r_in_E=copy(ELR)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:212
    r_out_E=EiR + ESR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:213
    theta_in_E=copy(ELTh)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:214
    theta_out_E=EiTh + ESTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:215
    phi_in_E=copy(ELPhi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:216
    phi_out_E=EiPhi + ESPhi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:217
    n=copy(maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:219
    l=copy(maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:220
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:221
    indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:222
    h=ploting(diag(th),real(diag(phi_in_E)),'d',sprintf('n = %d, l = %d, m = %d',n,l,m),'angle','theta field real value',16)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:223
    hold('on')
    plot(diag(th),real(diag(phi_out_E)),'or')
    legend('in','out')
    saveas(h,sprintf('figures/boundryCheckMie%dTh%gn%dl%dm%d.jpeg',indx,value,n,l,m))
    #h = ploting(diag(th),real(diag(phi_out_E)),'d',sprintf('n = #d, l = #d, m = #d',n,l,m),'angle','theta field real value',16);
    
    hold('off')
    indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:232
    h=ploting(diag(th),real(diag(theta_in_E)),'d',sprintf('n = %d, l = %d, m = %d',n,l,m),'angle','phi field real value',16)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMieSph.m:233
    hold('on')
    plot(diag(th),real(diag(theta_out_E)),'or')
    legend('in','out')
    saveas(h,sprintf('figures/boundryCheckMie%dTh%gn%dl%dm%d.jpeg',indx,value,n,l,m))
    hold('off')
    return resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    
    