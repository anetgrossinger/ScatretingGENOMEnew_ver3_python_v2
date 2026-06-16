# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def pointSourceMie(maxN=None,maxL=None,accL=None,a1=None,k=None,toSave=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveEachL=None,rD=None,dD=None,*args,**kwargs):
    varargin = pointSourceMie.varargin
    nargin = pointSourceMie.nargin

    #planeWaveTE 
#maxL = 5;
#l=1;
#m=1;
#maxN = 7;
    
    #close all
    c0=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:9
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:10
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:11
    sphr=loadSphr(maxL,maxN,a1,k,sphr_Nindx,bg_Nindx,len_,'MIEPS')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:13
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:15
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:16
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:17
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:18
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:19
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:20
    EiRIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:22
    EiThIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:23
    EiPhiIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:24
    EiROut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:26
    EiThOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:27
    EiPhiOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:28
    # else
# #calculate E0 via green function
#     [xD,yD,zD] = sph2cart(pi/2 - rD(2),rD(3),rD(1));
#     G = greentensor(sphr.k*sqrt(sphr.ep), xD,yD,zD,X(:),Y(:),Z(:));
#     G(:,1)=G(:,1)*dD(1);
#     G(:,2)=G(:,2)*dD(2);
#     G(:,3)=G(:,3)*dD(3);
#     vecG = sum(G,2);
#     E0 = transpose(reshape(vecG,3,len^3));
#     E0x = reshape(E0(:,1),len,len,len);
#     E0y = reshape(E0(:,2),len,len,len);
#     E0z = reshape(E0(:,3),len,len,len);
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:56
    b=sphr.BmE
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:57
    c=sphr.AmH
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:58
    d=sphr.BmH
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:59
    
    #  resR = zeros(size(r));
#  resTh = zeros(size(th));
#  resPhi = zeros(size(phi));
    posPhi=rD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:65
    posTh=rD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:66
    posR=rD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:67
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:69
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:70
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:71
    ELR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:74
    ELTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:75
    ELPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:76
    ESR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:79
    ESTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:80
    ESPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:81
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:84
    E0th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:85
    E0phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:86
    coeff=zeros(maxL,maxL + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:88
    ## calc
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            coeff[l,m + 1]=dot(dot(min(m + 1,2),(dot(2.0,l) + 1)) / l / (l + 1) / 4.0,factorial(l - m)) / factorial(l + m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:94
    
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:98
    for l in arange(1,accL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            #for l = maxL:-1:1
            #   coeff = min(m+1,2)*(2.*((1:maxL) + 1)./(1:maxL)./((1:maxL) + 1)/4.*factorial((1:maxL)-m)./factorial((1:maxL)+m));
            #   l = maxL;
            #source
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:111
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:112
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:113
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:114
            factor=dot(dot(1j,sphr.k ** 3),sqrt(sphr.ep)) / pi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:116
            SvO=dot(dot(factor,(dot(MOrJi,Jr) + dot(MOthJi,Jth) + dot(MOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:118
            TvO=dot(dot(factor,(dot(NOrJi,Jr) + dot(NOthJi,Jth) + dot(NOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:119
            PvO=dot(dot(factor,(dot(MOrH,Jr) + dot(MOthH,Jth) + dot(MOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:120
            QvO=dot(dot(factor,(dot(NOrH,Jr) + dot(NOthH,Jth) + dot(NOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:121
            vec=concat([[MOphiJi],[- MOthJi],[MOrJi]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:123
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:140
            VvO=dot(b(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:141
            FvO=dot(c(l),PvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:142
            GvO=dot(d(l),QvO)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:143
            SvE=dot(dot(factor,(dot(MErJi,Jr) + dot(MEthJi,Jth) + dot(MEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:145
            TvE=dot(dot(factor,(dot(NErJi,Jr) + dot(NEthJi,Jth) + dot(NEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:146
            PvE=dot(dot(factor,(dot(MErH,Jr) + dot(MEthH,Jth) + dot(MEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:147
            QvE=dot(dot(factor,(dot(NErH,Jr) + dot(NEthH,Jth) + dot(NEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:148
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:167
            VvE=dot(b(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:168
            FvE=dot(c(l),PvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:169
            GvE=dot(d(l),QvE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:170
            MOrJ,MOthJ,MOphiJ,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:173
            NErJ,NEthJ,NEphiJ,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:174
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:176
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:177
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:179
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:180
            MErJ,MEthJ,MEphiJ,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:182
            NOrJ,NOthJ,NOphiJ,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:183
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvO,GvO,multiply(MOrJ,(logical_not(ext))),multiply(MOthJ,(logical_not(ext))),multiply(MOphiJ,(logical_not(ext))),multiply(NOrJ,(logical_not(ext))),multiply(NOthJ,(logical_not(ext))),multiply(NOphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:185
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvO,VvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:186
            #
            ELR,ELTh,ELPhi=EiField2(l,m,ELR,ELTh,ELPhi,E0r,E0th,E0phi,FvE,GvE,multiply(MErJ,(logical_not(ext))),multiply(MEthJ,(logical_not(ext))),multiply(MEphiJ,(logical_not(ext))),multiply(NErJ,(logical_not(ext))),multiply(NEthJ,(logical_not(ext))),multiply(NEphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:188
            ESR,ESTh,ESPhi=EiField2(l,m,ESR,ESTh,ESPhi,E0r,E0th,E0phi,UvE,VvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:189
            EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvO,TvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:191
            EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvE,TvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:192
            EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvO,QvO,MOrJi,MOthJi,MOphiJi,NOrJi,NOthJi,NOphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:194
            EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvE,QvE,MErJi,MEthJi,MEphiJi,NErJi,NEthJi,NEphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:195
            #        [MrJ,MthJ,MphiJ,MrH,MthH,MphiH] = MEField(r,th,phi,sphr,l,m,sphr.epi);
#        [NrJ,NthJ,NphiJ,NrH,NthH,NphiH] = NOField(r,th,phi,sphr,l,m,sphr.epi);
#         
#        [HiR,HiTh,HiPhi] = HiField(sphr,1,1,l,HiR,HiTh,HiPhi,H0r,H0th,H0phi,ones(1,l),ones(1,l),MrJ.*ext,MthJ.*ext,MphiJ.*ext,NrJ.*ext,NthJ.*ext,NphiJ.*ext);
#        [HLR,HLTh,HLPhi] = HiField(sphr,sphr.epi,1,l,HLR,HLTh,HLPhi,H0r,H0th,H0phi,d,c,MrJ.*(~ext),MthJ.*(~ext),MphiJ.*(~ext),NrJ.*(~ext),NthJ.*(~ext),NphiJ.*(~ext));
#        [HSR,HSTh,HSPhi] = HiField(sphr,1,1,l,HSR,HSTh,HSPhi,H0r,H0th,H0phi,-a,-b,MrH,MthH,MphiH,NrH,NthH,NphiH);
            if (saveEachL):
                ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:205
                EiR=multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:206
                EiTh=multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:207
                EiPhi=multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:208
                Ex,Ey,Ez=mySph2cart(multiply(EiR,ext) + ESR + ELR,multiply(EiTh,ext) + ESTh + ELTh,multiply(EiPhi,ext) + ESPhi + ELPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:209
                saveFieldData(sphr,Ex + multiply(E0x,(ext)),Ey + multiply(E0y,(ext)),Ez + multiply(E0z,(ext)),sprintf('scattering_field_PS_MIE_n=%d_l=%d_m=1',maxN,l),len_)
    
    ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:214
    EiR=multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:215
    EiTh=multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:216
    EiPhi=multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:217
    
    # [Ex,Ey,Ez] = mySph2cart( ESR/4.28 + ELR.*(~ext)/4.28 + 0*EiR.*ext   ,  ESTh/4.28 + ELTh.*(~ext)/4.28 +0* EiTh.*(ext),  ESPhi/4.28 + ELPhi.*(~ext)/4.28 +0* EiPhi.*ext   ,th,phi);
    Ex,Ey,Ez=mySph2cart(ESR + multiply(ELR,(logical_not(ext))) + multiply(EiR,ext),ESTh + multiply(ELTh,(logical_not(ext))) + multiply(EiTh,(ext)),ESPhi + multiply(ELPhi,(logical_not(ext))) + multiply(EiPhi,ext),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:221
    
    #      Ex =  ESR + ELR.*(~ext) + EiR.*ext  ;
#      Ey =  ESTh + ELTh.*(~ext) + EiTh.*(ext);
#      Ez =    ESPhi + ELPhi.*(~ext) + EiPhi.*ext ;
    
    Ex=Ex / epsi0 / c0 / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:229
    Ey=Ey / epsi0 / c0 / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:230
    Ez=Ez / epsi0 / c0 / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/pointSourceMie.m:231
    if (toSave):
        saveFieldData(sphr,Ex,Ey,Ez,'MIEPS',maxN,accL,range_,0,rD,dD,accL)
    else:
        displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,maxN,accL,1,0,2,max(max(max(imag(dot(Ex,1.5))))),'')
        #  displayFields( real(E0x) , real(E0y) , real(E0z) ,X,Y,Z, maxN,maxL,1,1,2,0.1,'');
    
    
    return EiR,EiTh,EiPhi
    
if __name__ == '__main__':
    pass
    
    