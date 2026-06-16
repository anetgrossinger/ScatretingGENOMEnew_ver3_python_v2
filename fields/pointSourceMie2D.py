# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def pointSourceMie2D(maxN=None,maxL=None,accL=None,a1=None,k=None,toSave=None,len_=None,bg_Nindx=None,sphr_Nindx=None,saveEachL=None,rD=None,dD=None,normal2plane=None,dValue=None,*args,**kwargs):
    varargin = pointSourceMie2D.varargin
    nargin = pointSourceMie2D.nargin

    #planeWaveTE 
#maxL = 5;
#l=1;
#m=1;
#maxN = 7;
    range_=dot(5,a1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:7
    #close all
    
    sphr=loadSphr(maxL,maxN,a1,k,sphr_Nindx,bg_Nindx,len_,'MIEPS')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:10
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:12
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:13
    X,Y=meshgrid(x,y,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:15
    Z=dot(ones(len_ + 1,len_ + 1),dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:16
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:17
    EiRIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:19
    EiThIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:20
    EiPhiIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:21
    EiROut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:23
    EiThOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:24
    EiPhiOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:25
    # else
# #calculate E0 via green function
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:28
    k=dot(sphr.k,sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:29
    len_=sphr.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:30
    Z=dot(ones(size(X)),dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:31
    if (normal2plane == 'Z'):
        G=greentensor(k,xD,yD,zD,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:33
    else:
        if (normal2plane == 'Y'):
            G=greentensor(k,xD,yD,zD,ravel(Y),ravel(Z),ravel(X))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:36
        else:
            G=greentensor(k,xD,yD,zD,ravel(Z),ravel(X),ravel(Y))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:38
    
    dDcart=sph2cartvec(transpose(dD),dot((pi / 2 - rD(2)),180) / pi,dot(rD(3),180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:41
    
    G[arange(),1]=dot(G(arange(),1),dDcart(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:43
    G[arange(),2]=dot(G(arange(),2),dDcart(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:44
    G[arange(),3]=dot(G(arange(),3),dDcart(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:45
    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:46
    E0=transpose(reshape(vecG,3,len_ ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:48
    E0x=reshape(E0(arange(),1),len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:49
    E0y=reshape(E0(arange(),2),len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:50
    E0z=reshape(E0(arange(),3),len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:51
    # 
#     tmpTh = th(:);
#     tmpPhi = phi(:);
#     tmpTh = pi/2 - tmpTh;
#     E0shp = zeros(3,length(tmpTh));
#     for thIndx = 1:length(tmpTh)
#         #for phiIndx = 1:length(tmpPhi)
#             E0shp(:,thIndx) = cart2sphvec(transpose(E0(thIndx,:)),tmpPhi(thIndx)*180/pi,tmpTh(thIndx)*180/pi);
#        # end
#     end
#     E0shp = transpose(E0shp);
#     EiPhi = reshape(E0shp(:,1),len,len,len);
#     EiTh = -reshape(E0shp(:,2),len,len,len);
#     EiR = reshape(E0shp(:,3),len,len,len);
# end
    a=sphr.AmE
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:67
    b=sphr.AmH
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:68
    c=sphr.BmE
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:69
    d=sphr.BmH
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:70
    
    #  resR = zeros(size(r));
#  resTh = zeros(size(th));
#  resPhi = zeros(size(phi));
    posPhi=rD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:76
    posTh=rD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:77
    posR=rD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:78
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:80
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:81
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:82
    ELR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:85
    ELTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:86
    ELPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:87
    ESR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:90
    ESTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:91
    ESPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:92
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:95
    E0th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:96
    E0phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:97
    coeff=zeros(maxL,maxL + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:99
    ## calc
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            coeff[l,m + 1]=dot(dot(min(m + 1,2),(dot(2.0,l) + 1)) / l / (l + 1) / 4.0,factorial(l - m)) / factorial(l + m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:105
    
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:109
    for l in arange(1,accL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            #for l = maxL:-1:1
            #   coeff = min(m+1,2)*(2.*((1:maxL) + 1)./(1:maxL)./((1:maxL) + 1)/4.*factorial((1:maxL)-m)./factorial((1:maxL)+m));
            #   l = maxL;
            #source
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(posR,posTh,posPhi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:122
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(posR,posTh,posPhi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:123
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(posR,posTh,posPhi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:124
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(posR,posTh,posPhi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:125
            factor=dot(dot(1j,sphr.k),sqrt(sphr.ep)) / pi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:127
            SvO=dot(dot(factor,(dot(MOrJi,Jr) + dot(MOthJi,Jth) + dot(MOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:129
            TvO=dot(dot(factor,(dot(NOrJi,Jr) + dot(NOthJi,Jth) + dot(NOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:130
            PvO=dot(dot(factor,(dot(MOrH,Jr) + dot(MOthH,Jth) + dot(MOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:131
            QvO=dot(dot(factor,(dot(NOrH,Jr) + dot(NOthH,Jth) + dot(NOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:132
            #         vec = [MOphiJi;-MOthJi;MOrJi];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         SvO = factor * intRes * coeff(l,m+1);
#         
#         vec = [NOphiJi;-NOthJi;NOrJi];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         TvO = factor * intRes * coeff(l,m+1);
#         
#         vec = [MOphiH;-MOthH;MOrH];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         PvO = factor * intRes * coeff(l,m+1);
#      
#         vec = [NOphiH;-NOthH;NOrH];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         QvO = factor * intRes * coeff(l,m+1);
#
            UvO=dot(a(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:151
            VvO=dot(b(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:152
            FvO=dot(c(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:153
            GvO=dot(d(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:154
            SvE=dot(dot(factor,(dot(MErJi,Jr) + dot(MEthJi,Jth) + dot(MEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:156
            TvE=dot(dot(factor,(dot(NErJi,Jr) + dot(NEthJi,Jth) + dot(NEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:157
            PvE=dot(dot(factor,(dot(MErH,Jr) + dot(MEthH,Jth) + dot(MEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:158
            QvE=dot(dot(factor,(dot(NErH,Jr) + dot(NEthH,Jth) + dot(NEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:159
            #         vec = [MEphiJi;-MEthJi;MErJi];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         SvE = factor * intRes * coeff(l,m+1);
#         
#         vec = [NEphiJi;-NEthJi;NErJi];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         TvE = factor * intRes * coeff(l,m+1);
#         
#         vec = [MEphiH;-MEthH;MErH];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         PvE = factor * intRes * coeff(l,m+1);
#      
#         vec = [NEphiH;-NEthH;NErH];
#         intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
#         QvE = factor * intRes * coeff(l,m+1);
            UvE=dot(a(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:178
            VvE=dot(b(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:179
            FvE=dot(c(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:180
            GvE=dot(d(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:181
            MOrJ,MOthJ,MOphiJ,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:184
            NErJ,NEthJ,NEphiJ,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:185
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:187
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:188
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:190
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:191
            MErJ,MEthJ,MEphiJ,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:193
            NOrJ,NOthJ,NOphiJ,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:194
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvO,GvO,multiply(MOrJ,(logical_not(ext))),multiply(MOthJ,(logical_not(ext))),multiply(MOphiJ,(logical_not(ext))),multiply(NOrJ,(logical_not(ext))),multiply(NOthJ,(logical_not(ext))),multiply(NOphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:196
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvO,VvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:197
            #
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvE,GvE,multiply(MErJ,(logical_not(ext))),multiply(MEthJ,(logical_not(ext))),multiply(MEphiJ,(logical_not(ext))),multiply(NErJ,(logical_not(ext))),multiply(NEthJ,(logical_not(ext))),multiply(NEphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:199
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvE,VvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:200
            EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvO,TvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:202
            EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvE,TvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:203
            EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvO,QvO,MOrJi,MOthJi,MOphiJi,NOrJi,NOthJi,NOphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:205
            EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvE,QvE,MErJi,MEthJi,MEphiJi,NErJi,NEthJi,NEphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:206
            #        [MrJ,MthJ,MphiJ,MrH,MthH,MphiH] = MEField(r,th,phi,sphr,l,m,sphr.epi);
#        [NrJ,NthJ,NphiJ,NrH,NthH,NphiH] = NOField(r,th,phi,sphr,l,m,sphr.epi);
#         
#        [HiR,HiTh,HiPhi] = HiField(sphr,1,1,l,HiR,HiTh,HiPhi,H0r,H0th,H0phi,ones(1,l),ones(1,l),MrJ.*ext,MthJ.*ext,MphiJ.*ext,NrJ.*ext,NthJ.*ext,NphiJ.*ext);
#        [HLR,HLTh,HLPhi] = HiField(sphr,sphr.epi,1,l,HLR,HLTh,HLPhi,H0r,H0th,H0phi,d,c,MrJ.*(~ext),MthJ.*(~ext),MphiJ.*(~ext),NrJ.*(~ext),NthJ.*(~ext),NphiJ.*(~ext));
#        [HSR,HSTh,HSPhi] = HiField(sphr,1,1,l,HSR,HSTh,HSPhi,H0r,H0th,H0phi,-a,-b,MrH,MthH,MphiH,NrH,NthH,NphiH);
            if (saveEachL):
                ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:216
                EiR=multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:217
                EiTh=multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:218
                EiPhi=multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:219
                Ex,Ey,Ez=mySph2cart(multiply(EiR,ext) + ESR + ELR,multiply(EiTh,ext) + ESTh + ELTh,multiply(EiPhi,ext) + ESPhi + ELPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:220
                saveFieldData(sphr,Ex + multiply(E0x,(ext)),Ey + multiply(E0y,(ext)),Ez + multiply(E0z,(ext)),sprintf('scattering_field_PS_MIE_n=%d_l=%d_m=1',maxN,l),len_)
    
    
    
    
    ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:229
    EiR=multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:230
    EiTh=multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:231
    EiPhi=multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:232
    
    Ex,Ey,Ez=mySph2cart(ESR + multiply(ELR,(logical_not(ext))) + multiply(EiR,ext),ESTh + multiply(ELTh,(logical_not(ext))) + multiply(EiTh,(ext)),ESPhi + multiply(ELPhi,(logical_not(ext))) + multiply(EiPhi,ext),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:235
    
    #Ex =  resR;
     #Ey =  resTh;
     #Ez =  resPhi;
    if (toSave):
        saveFieldData(sphr,Ex,Ey,Ez,'MIEPS',maxN,accL,0,range_)
    else:
        displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,maxN,accL,1,0,2,max(max(max(imag(dot(Ex,1.5))))),'')
        #  displayFields( real(E0x) , real(E0y) , real(E0z) ,X,Y,Z, maxN,maxL,1,1,2,0.1,'');
    
    
    return Ex,Ey,Ez
    
if __name__ == '__main__':
    pass
    
    
    
@function
def pointSourceMie2D(sphr=None,acL=None,acN=None,toSave=None,usingGreen=None,normal2plane=None,range_=None,dValue=None,includeSource=None,*args,**kwargs):
    varargin = pointSourceMie2D.varargin
    nargin = pointSourceMie2D.nargin

    # [ Ex, Ey ,Ez ] = loadFieldData(sphr,strcat('MIEPS',normal2plane),len);
# if numel(Ex) > 1 || numel(Ey) > 1|| numel(Ez) > 1
#     return;
# end
    
    #range = 1.25;
#close all
    sourcePosition=concat([[sphr.a],[sphr.a],[sphr.a]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:266
    sourceOrientation=concat([[0],[0],[1]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:267
    X,Y,r,th,phi=constructSystem2D(sphr,range_,normal2plane,dValue,nargout=5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:268
    if (logical_not(usingGreen)):
        EiRIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:271
        EiThIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:272
        EiPhiIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:273
        EiROut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:275
        EiThOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:276
        EiPhiOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:277
    else:
        #calculate E0 via green function
        k=dot(sphr.k,sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:280
        len_=sphr.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:281
        Z=dot(ones(size(X)),dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:282
        if (normal2plane == 'Z'):
            G=greentensor(k,sourcePosition(1),sourcePosition(2),sourcePosition(2),ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:284
        else:
            if (normal2plane == 'Y'):
                G=greentensor(k,sourcePosition(1),sourcePosition(2),sourcePosition(3),ravel(Y),ravel(Z),ravel(X))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:287
            else:
                G=greentensor(k,sourcePosition(1),sourcePosition(2),sourcePosition(3),ravel(Z),ravel(X),ravel(Y))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:289
        #G is a symmetric tensor
        G[arange(),1]=dot(G(arange(),1),sourceOrientation(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:294
        G[arange(),2]=dot(G(arange(),2),sourceOrientation(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:295
        G[arange(),3]=dot(G(arange(),3),sourceOrientation(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:296
        vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:297
        E0=transpose(reshape(vecG,3,len_ ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:298
        #     E0x = reshape(E0(:,1),len,len);
#     E0y = reshape(E0(:,2),len,len);
#     E0z = reshape(E0(:,3),len,len);
    #for spherical coordinates
        tmpTh=ravel(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:303
        tmpPhi=ravel(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:304
        tmpTh=pi / 2 - tmpTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:305
        E0sph=zeros(3,length(tmpTh))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:306
        for thIndx in arange(1,length(tmpTh)).reshape(-1):
            #for phiIndx = 1:length(tmpPhi)
            E0sph[arange(),thIndx]=cart2sphvec(transpose(E0(thIndx,arange())),dot(tmpPhi(thIndx),180) / pi,dot(tmpTh(thIndx),180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:309
        E0sph=transpose(E0sph)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:312
        EiPhi=reshape(E0sph(arange(),1),len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:313
        EiTh=- reshape(E0sph(arange(),2),len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:314
        EiR=reshape(E0sph(arange(),3),len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:315
    
    a,b,c,d=calcCoeff2(sphr,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:317
    
    #  resR = zeros(size(r));
#  resTh = zeros(size(th));
#  resPhi = zeros(size(phi));
    posPhi,posTh,posR=cart2sph(sourcePosition(1),sourcePosition(2),sourcePosition(3),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:324
    J=cart2sphvec(sourceOrientation,dot(posPhi,180) / pi,dot(posTh,180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:326
    posTh=pi / 2 - posTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:328
    Jr=J(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:329
    Jth=- J(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:330
    Jphi=J(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:331
    ELR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:334
    ELTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:335
    ELPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:336
    ESR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:338
    ESTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:339
    ESPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:340
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:343
    E0th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:344
    E0phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:345
    coeff=zeros(acL,acL + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:347
    for l in arange(1,acL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            coeff[l,m + 1]=dot(dot(min(m + 1,2),(dot(2.0,l) + 1)) / l / (l + 1) / 4.0,factorial(l - m)) / factorial(l + m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:350
    
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:354
    for l in arange(1,acL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            #for l = acL:-1:1
            #   coeff = min(m+1,2)*(2.*((1:acL) + 1)./(1:acL)./((1:acL) + 1)/4.*factorial((1:acL)-m)./factorial((1:acL)+m));
            #   l = acL;
            #source
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:366
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:367
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:368
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:369
            factor=dot(dot(1j,sphr.k),sqrt(sphr.ep)) / pi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:371
            SvO=dot(dot(factor,(dot(MOrJi,Jr) + dot(MOthJi,Jth) + dot(MOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:373
            TvO=dot(dot(factor,(dot(NOrJi,Jr) + dot(NOthJi,Jth) + dot(NOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:374
            PvO=dot(dot(factor,(dot(MOrH,Jr) + dot(MOthH,Jth) + dot(MOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:375
            QvO=dot(dot(factor,(dot(NOrH,Jr) + dot(NOthH,Jth) + dot(NOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:376
            UvO=dot(a(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:380
            VvO=dot(b(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:381
            FvO=dot(c(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:382
            GvO=dot(d(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:383
            SvE=dot(dot(factor,(dot(MErJi,Jr) + dot(MEthJi,Jth) + dot(MEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:385
            TvE=dot(dot(factor,(dot(NErJi,Jr) + dot(NEthJi,Jth) + dot(NEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:386
            PvE=dot(dot(factor,(dot(MErH,Jr) + dot(MEthH,Jth) + dot(MEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:387
            QvE=dot(dot(factor,(dot(NErH,Jr) + dot(NEthH,Jth) + dot(NEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:388
            UvE=dot(a(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:392
            VvE=dot(b(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:393
            FvE=dot(c(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:394
            GvE=dot(d(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:395
            MOrJ,MOthJ,MOphiJ,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:398
            NErJ,NEthJ,NEphiJ,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:399
            if (logical_not(usingGreen)):
                MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:401
                NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:402
                MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:404
                NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:405
            MErJ,MEthJ,MEphiJ,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:407
            NOrJ,NOthJ,NOphiJ,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:408
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvO,GvO,multiply(MOrJ,(logical_not(ext))),multiply(MOthJ,(logical_not(ext))),multiply(MOphiJ,(logical_not(ext))),multiply(NOrJ,(logical_not(ext))),multiply(NOthJ,(logical_not(ext))),multiply(NOphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:410
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvO,VvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:411
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvE,GvE,multiply(MErJ,(logical_not(ext))),multiply(MEthJ,(logical_not(ext))),multiply(MEphiJ,(logical_not(ext))),multiply(NErJ,(logical_not(ext))),multiply(NEthJ,(logical_not(ext))),multiply(NEphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:413
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvE,VvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:414
            if (logical_not(usingGreen)):
                #calculate dipole field
                EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvO,TvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:417
                EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvE,TvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:418
                EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvO,QvO,MOrJi,MOthJi,MOphiJi,NOrJi,NOthJi,NOphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:420
                EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvE,QvE,MErJi,MEthJi,MEphiJi,NErJi,NEthJi,NEphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:421
            #          if(saveEachL)
#             ext1 = r>posR;
#             EiR = EiRIn.*(~ext1) + EiROut.*ext1;
#             EiTh = EiThIn.*(~ext1) + EiThOut.*ext1;
#             EiPhi = EiPhiIn.*(~ext1) + EiPhiOut.*ext1;
#            [Ex,Ey,Ez] = mySph2cart( EiR.*ext + ESR + ELR  , EiTh.*ext+ ESTh + ELTh   , EiPhi.*ext+ ESPhi + ELPhi    ,th,phi);
#            if(normal2plane == 'Z')
#                 saveFieldData(sphr,  Ex,  Ey,  Ez,sprintf('scattering_field_XY_PS_MIE_n=#d_l=#d_m=1',acN,acL),len);
#            else
#                 if(normal2plane == 'Y')
#                     saveFieldData(sphr,  Ex,  Ey,  Ez,sprintf('scattering_field_XZ_PS_MIE_n=#d_l=#d_m=1',acN,acL),len);
#                 else
#                     saveFieldData(sphr,  Ex,  Ey,  Ez,sprintf('scattering_field_YZ_PS_MIE_n=#d_l=#d_m=1',acN,acL),len);
#                 end
#            end
#         end
    
    
    if (logical_not(usingGreen)):
        ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:444
        EiR=multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:445
        EiTh=multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:446
        EiPhi=multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:447
    
    if (logical_not(includeSource)):
        Ex,Ey,Ez=mySph2cart(ESR + multiply(ELR,(logical_not(ext))) - multiply(EiR,(logical_not(ext))),ESTh + multiply(ELTh,(logical_not(ext))) - multiply(EiTh,(logical_not(ext))),ESPhi + multiply(ELPhi,(logical_not(ext))) - multiply(EiPhi,(logical_not(ext))),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:450
    else:
        Ex,Ey,Ez=mySph2cart(ESR + multiply(ELR,(logical_not(ext))) + multiply(EiR,ext),ESTh + multiply(ELTh,(logical_not(ext))) + multiply(EiTh,(ext)),ESPhi + multiply(ELPhi,(logical_not(ext))) + multiply(EiPhi,ext),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie2D.m:452
    
    # [Ex,Ey,Ez] = mySph2cart( EiR  , EiTh , EiPhi ,th,phi);
    
    #Ex =  resR;
     #Ey =  resTh;
     #Ez =  resPhi;
    if (toSave):
        saveFieldData(sphr,Ex,Ey,Ez,strcat('MIEPS',normal2plane),1,dValue)
    else:
        displayFields2D(real(Ex),real(Ey),real(Ez),X,Y,acN,acL,0,2,0.0,'',normal2plane)
        #  displayFields( real(E0x) , real(E0y) , real(E0z) ,X,Y,Z, acN,acL,1,1,2,0.1,'');
    
    
    return sphr,Ex,Ey,Ez
    
if __name__ == '__main__':
    pass
    
    