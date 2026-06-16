# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def savePointSourceData2L(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,EiR=None,EiTh=None,EiPhi=None,firstIndx=None,*args,**kwargs):
    varargin = savePointSourceData2L.varargin
    nargin = savePointSourceData2L.nargin

    ##
# dD - orientation of dipole
# rD - position of dipole.
    
    ## Init
#addpath(genpath('..'));
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:8
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:9
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:10
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:11
    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:12
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:14
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:15
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:16
    coeffTE0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:17
    coeffTM0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:18
    coeffTE=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:19
    coeffTM=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:20
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:21
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx(1),bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:22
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:33
    #L = isInsideShape(shape, dipoleR); #locationM is the matrix that holds coefficients. they are calculated for if both,neither or only one vector are inside the object (usually sphere).
#  1+L.*( (epsilon_i - epsilon_b)/(epsilon_m - epsilon_i) -1)
    if (sphr.a > rD(1)):
        L=logical_not(L)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:37
    
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:39
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:40
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:41
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:42
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:43
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:44
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:46
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:47
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:48
    ## Calc
    
    
    
    
    #     E0x = reshape(E0(:,1),len,len,len);
#     E0y = reshape(E0(:,2),len,len,len);
#     E0z = reshape(E0(:,3),len,len,len);
#      Ex = 1i*Ex/epsi0/pi/4/sphr.ep;
#     Ey = 1i*Ey/epsi0/pi/4/sphr.ep;
#     Ez = 1i*Ez/epsi0/pi/4/sphr.ep;
    
    #for just a dipole skip the next part
    
    #[EiR,EiTh,EiPhi] = GreenMie(maxL,k,sourcePosition,sourceOrientation,r,th,phi);
    
    Lx0,Ly0,Lz0=lMode(xD,yD,zD,ravel(X),ravel(Y),ravel(Z),oD(1),oD(2),oD(3),a,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:66
    ext=r >= a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:67
    for aindx in arange(1,length(a)).reshape(-1):
        for kindx in arange(1,length(k)).reshape(-1):
            for q in arange(1,length(sphr_Nindx)).reshape(-1):
                indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:73
                #             sphr = loadSphr(maxL, maxN, a(aindx), k(kindx), sphr_Nindx(q),bg_Nindx, len, 'GEN');
#                G = greentensor(sphr.k*sqrt(sphr.ep), xD,yD,zD,X(:),Y(:),Z(:));
# 
#     #G is a symmetric tensor
#             G(:,1)=G(:,1)*oD(1);
#             G(:,2)=G(:,2)*oD(2);
#             G(:,3)=G(:,3)*oD(3);
#             vecG = sum(G,2);
#             E0 = transpose(reshape(vecG,3,len^3));
#             
#                ##
#             #for spherical coordinates
#             tmpTh = th(:);
#             tmpPhi = phi(:);
#             tmpTh = pi/2 - tmpTh;
#             E0sph = zeros(3,length(tmpTh));
#             for thIndx = 1:length(tmpTh)
#                 #for phiIndx = 1:length(tmpPhi)
#                     E0sph(:,thIndx) = cart2sphvec(transpose(E0(thIndx,:)),tmpPhi(thIndx)*180/pi,tmpTh(thIndx)*180/pi);
#                # end
#             end
#              E0sph = transpose(E0sph);
#              EiPhi = reshape(E0sph(:,1),len,len,len);
#              EiTh = -reshape(E0sph(:,2),len,len,len);
#              EiR = reshape(E0sph(:,3),len,len,len);
                #lognitudinal mode
#             factor1 = -1/4/pi/sphr.epi*(sphr.epi-sphr.ep)/sphr.ep ;
#               Lx = reshape(Lx0,len,len,len).*(~ext)*factor1;
#               Ly = reshape(Ly0,len,len,len).*(~ext)*factor1;
#               Lz = reshape(Lz0,len,len,len).*(~ext)*factor1;
#
                coeffTE0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:106
                coeffTM0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:107
                coeffTE[q,arange(),arange()]=(sphr.epi - sphr.ep) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:108
                coeffTM[q,arange(),arange()]=(sphr.epi - sphr.ep) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:109
                for l in arange(1,accL(end())).reshape(-1):
                    for n in arange(1,accN).reshape(-1):
                        coeffNL_TE=(multiply(coeffTE0(q,l,n),L) + coeffTE(q,l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:113
                        coeffNL_TM=(multiply(coeffTM0(q,l,n),L) + coeffTM(q,l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:114
                        for m in arange(- l,l).reshape(-1):
                            Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:116
                            R,Th,Phi=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:117
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:118
                            #intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-rD(2))*180/pi),sourceOrientation);
                            resR=resR + multiply(dot(R,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:122
                            resTh=resTh + multiply(dot(Th,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:123
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:124
                            Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:126
                            R,Th,Phi=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:127
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:128
                            resR=resR + multiply(dot(R,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:130
                            resTh=resTh + multiply(multiply(Th,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:131
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:132
                    factor1=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:135
                    factor2=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:136
                    Ex,Ey,Ez=mySph2cart(multiply(EiR,(logical_not(L))) + resR,multiply(EiTh,(logical_not(L))) + resTh,multiply(EiPhi,(logical_not(L))) + resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:138
                    #   [Ext,Eyt,Ezt] = mySph2cart( EiR +  resR*factor2  , EiTh + resTh*factor2 , EiPhi + resPhi*factor2 ,th,phi);
#                  Ex = EiR.*(~L) + resR*factor2;  
#                 Ey = EiTh.*(~L) + resTh*factor2; 
#                 Ez = EiPhi.*(~L) + resPhi*factor2;
               # ext = r>=a;
           #    if(sphr_Nindx == 1.5) #dielectric
                    Ex=(Ex) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:147
                    Ey=(Ey) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:148
                    Ez=(Ez) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:149
                    #     Ex = (Ext - Lx) /epsi0/c/sphr.k ;
            #     Ey = (Eyt - Ly) /epsi0/c/sphr.k ;
            #     Ez = (Ezt - Lz) /epsi0/c/sphr.k ;
            #   end
#                  #Ex = Ex/epsi0/4/pi;
                 # Ey = Ey/epsi0/4/pi;
                 # Ez = Ez/epsi0/4/pi;
                    if (bitand(saveMode,1) == 1 and accL(indx) == l):
                        saveFieldDataCSV(sphr,Ex,Ey,Ez,'GENPS',accN,l,0,range_)
                    if (bitand(saveMode,2) == 2 and accL(indx) == l):
                        Ex[isnan(Ex)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:163
                        Ey[isnan(Ey)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:164
                        Ez[isnan(Ez)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:165
                        saveFieldData(sphr,Ex,Ey,Ez,'GENPS',accN,l,range_,0,rD,dD,firstIndx)
                        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:167
                        firstIndx=firstIndx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:168
                    else:
                        if (bitand(saveMode,1) == 1 and accL(indx) == l):
                            indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2L.m:171
    
    return
    
if __name__ == '__main__':
    pass
    