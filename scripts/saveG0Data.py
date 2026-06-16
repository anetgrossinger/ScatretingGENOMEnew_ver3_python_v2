# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveG0Data(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,firstIndx=None,saveEachL=None,*args,**kwargs):
    varargin = saveG0Data.varargin
    nargin = saveG0Data.nargin

    ##
# dD - orientation of dipole
# rD - position of dipole.
    
    ## Init
#addpath(genpath('..'));
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:8
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:9
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:10
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:12
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:13
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:14
    coeffTE0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:15
    coeffTM0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:16
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:18
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:19
    #[sphr,X,Y,Z,r,th,phi] = constructSystem(len,range,a,k);
## Relative Location Coefficients
# Add correction for dipole position
# If one inside - 1/k^2 * sum  E/(epsilon_m - epsilon_i) ->G  -> return
# G*orientation. this is what the loop already calculates.
# If both outside - 1/k^2 * sum  (epsilon_i - epsilon_b)*E/(epsilon_m - epsilon_i)/(epsilon_m - epsilon_b)
# If both inside - like 'both outside' with added mode
    
    # TODO - create structure in sphr that holds the shape and material
# properties in voxel form.
    L=createShape(range_,rD,sphr.a,'SPHERE',sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:30
    #L = isInsideShape(shape, dipoleR); #locationM is the matrix that holds coefficients. they are calculated for if both,neither or only one vector are inside the object (usually sphere).
#  1+L.*( (epsilon_i - epsilon_b)/(epsilon_m - epsilon_i) -1)
    if (sphr.a > rD(1)):
        L=logical_not(L)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:34
    
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:36
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:37
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:38
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:39
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:40
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:41
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:43
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:44
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:45
    ## Calc
    ext=r >= a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:48
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:49
    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:50
    E0x,E0y,E0z=lMode(xD,yD,zD,ravel(X),ravel(Y),ravel(Z),oD(1),oD(2),oD(3),sphr.a,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:52
    Exl=multiply(reshape(E0x,len_,len_,len_),(logical_not(ext)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:54
    Eyl=multiply(reshape(E0y,len_,len_,len_),(logical_not(ext)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:55
    Ezl=multiply(reshape(E0z,len_,len_,len_),(logical_not(ext)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:56
    #     G = greentensor(sphr.k*sqrt(sphr.ep), xD,yD,zD,X(:),Y(:),Z(:));
# 
#     #G is a symmetric tensor
#     G(:,1)=G(:,1)*oD(1);
#     G(:,2)=G(:,2)*oD(2);
#     G(:,3)=G(:,3)*oD(3);
#     vecG = sum(G,2);
#     E0 = transpose(reshape(vecG,3,len^3));
#     E0x = reshape(E0(:,1),len,len,len);
#     E0y = reshape(E0(:,2),len,len,len);
#     E0z = reshape(E0(:,3),len,len,len);
#      Ex = 1i*Ex/epsi0/pi/4/sphr.ep;
#     Ey = 1i*Ey/epsi0/pi/4/sphr.ep;
#     Ez = 1i*Ez/epsi0/pi/4/sphr.ep;
    
    #for just a dipole skip the next part 
    ##
    #for spherical coordinates
#     tmpTh = th(:);
#     tmpPhi = phi(:);
#     tmpTh = pi/2 - tmpTh;
#     E0sph = zeros(3,length(tmpTh));
#     for thIndx = 1:length(tmpTh)
#         #for phiIndx = 1:length(tmpPhi)
#             E0sph(:,thIndx) = cart2sphvec(transpose(E0(thIndx,:)),tmpPhi(thIndx)*180/pi,tmpTh(thIndx)*180/pi);
#        # end
#     end
#     E0sph = transpose(E0sph);
#     EiPhi = reshape(E0sph(:,1),len,len,len);
#     EiTh = -reshape(E0sph(:,2),len,len,len);
#     EiR = reshape(E0sph(:,3),len,len,len);
#[EiR,EiTh,EiPhi] = GreenMie(maxL,k,sourcePosition,sourceOrientation,r,th,phi);
    
    for aindx in arange(1,length(a)).reshape(-1):
        for kindx in arange(1,length(k)).reshape(-1):
            for q in arange(1,length(sphr_Nindx)).reshape(-1):
                indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:97
                sphr=loadSphr(maxL,maxN,a(aindx),k(kindx),sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:98
                coeffTE0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:99
                coeffTM0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:100
                for l in arange(1,max(accL)).reshape(-1):
                    for n in arange(1,accN).reshape(-1):
                        coeffNL_TE=coeffTE0(q,l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:104
                        coeffNL_TM=coeffTM0(q,l,n)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:105
                        for m in arange(- l,l).reshape(-1):
                            Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:107
                            R,Th,Phi=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:108
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:109
                            #intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-rD(2))*180/pi),sourceOrientation);
                            resR=resR + multiply(dot(R,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:113
                            resTh=resTh + multiply(dot(Th,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:114
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:115
                            Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:117
                            R,Th,Phi=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:118
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:119
                            resR=resR + multiply(dot(R,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:121
                            resTh=resTh + multiply(multiply(Th,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:122
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:123
                    factor1=- 1 / 4 / pi / sphr.ep
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:126
                    Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:130
                    #                 [Ex,Ey,Ez] = mySph2cart( EiR.*(~L)*factor1 + resR*factor2  , EiTh.*(~L)*factor1 + resTh*factor2 ,  EiPhi.*(~L)*factor1 + resPhi*factor2 ,th,phi);
#                  Ex = EiR.*(~L) + resR*factor2;  
#                 Ey = EiTh.*(~L) + resTh*factor2; 
#                 Ez = EiPhi.*(~L) + resPhi*factor2;
                    Ex=(Ex + dot(Exl,factor1)) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:138
                    Ey=(Ey + dot(Eyl,factor1)) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:139
                    Ez=(Ez + dot(Ezl,factor1)) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:140
                    #                  #Ex = Ex/epsi0/4/pi;
                 # Ey = Ey/epsi0/4/pi;
                 # Ez = Ez/epsi0/4/pi;
                    if (bitand(saveMode,1) == 1 and accL(indx) == l):
                        saveFieldDataCSV(sphr,Ex,Ey,Ez,'GENPS',n,l,0,range_)
                    if (bitand(saveMode,2) == 2 and accL(indx) == l):
                        saveFieldData(sphr,Ex,Ey,Ez,'GENGRN',n,l,range_,0,rD,dD,firstIndx)
                        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:150
                        firstIndx=firstIndx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:151
                    else:
                        if (bitand(saveMode,1) == 1 and accN(indx) == n):
                            indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveG0Data.m:154
    
    return
    
if __name__ == '__main__':
    pass
    