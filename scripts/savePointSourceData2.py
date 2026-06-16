# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def savePointSourceData2(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,EiR=None,EiTh=None,EiPhi=None,firstIndx=None,*args,**kwargs):
    varargin = savePointSourceData2.varargin
    nargin = savePointSourceData2.nargin

    ##
# dD - orientation of dipole
# rD - position of dipole.
    
    ## Init
#addpath(genpath('..'));
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:8
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:9
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:10
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:11
    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:12
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:14
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:15
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:16
    coeffTE0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:17
    coeffTM0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:18
    coeffTE=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:19
    coeffTM=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:20
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:21
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx(1),bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:22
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:33
    #L = isInsideShape(shape, dipoleR); #locationM is the matrix that holds coefficients. they are calculated for if both,neither or only one vector are inside the object (usually sphere).
#  1+L.*( (epsilon_i - epsilon_b)/(epsilon_m - epsilon_i) -1)
    if (sphr.a > rD(1)):
        L=logical_not(L)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:37
    
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:39
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:40
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:41
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:42
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:43
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:44
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:46
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:47
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:48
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:66
    ext=r >= a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:67
    for aindx in arange(1,length(a)).reshape(-1):
        for kindx in arange(1,length(k)).reshape(-1):
            for q in arange(1,length(sphr_Nindx)).reshape(-1):
                indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:73
                sphr=loadSphr(maxL,maxN,a(aindx),k(kindx),sphr_Nindx(q),bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:74
                G=greentensor(dot(sphr.k,sqrt(sphr.ep)),xD,yD,zD,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:75
                G[arange(),1]=dot(G(arange(),1),oD(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:78
                G[arange(),2]=dot(G(arange(),2),oD(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:79
                G[arange(),3]=dot(G(arange(),3),oD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:80
                vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:81
                E0=transpose(reshape(vecG,3,len_ ** 3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:82
                #for spherical coordinates
                tmpTh=ravel(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:86
                tmpPhi=ravel(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:87
                tmpTh=pi / 2 - tmpTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:88
                E0sph=zeros(3,length(tmpTh))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:89
                for thIndx in arange(1,length(tmpTh)).reshape(-1):
                    #for phiIndx = 1:length(tmpPhi)
                    E0sph[arange(),thIndx]=cart2sphvec(transpose(E0(thIndx,arange())),dot(tmpPhi(thIndx),180) / pi,dot(tmpTh(thIndx),180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:92
                E0sph=transpose(E0sph)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:95
                EiPhi=reshape(E0sph(arange(),1),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:96
                EiTh=- reshape(E0sph(arange(),2),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:97
                EiR=reshape(E0sph(arange(),3),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:98
                #             factor1 = -1/4/pi/sphr.epi*(sphr.epi-sphr.ep)/sphr.ep ;
#               Lx = reshape(Lx0,len,len,len).*(~ext)*factor1;
#               Ly = reshape(Ly0,len,len,len).*(~ext)*factor1;
#               Lz = reshape(Lz0,len,len,len).*(~ext)*factor1;
#
                coeffTE0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:106
                coeffTM0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:107
                coeffTE[q,arange(),arange()]=(sphr.epi - sphr.ep) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:108
                coeffTM[q,arange(),arange()]=(sphr.epi - sphr.ep) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:109
                for n in arange(1,accN(end())).reshape(-1):
                    for l in arange(1,accL).reshape(-1):
                        coeffNL_TE=(multiply(coeffTE0(q,l,n),L) + coeffTE(q,l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:112
                        coeffNL_TM=(multiply(coeffTM0(q,l,n),L) + coeffTM(q,l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:113
                        for m in arange(- l,l).reshape(-1):
                            Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:115
                            R,Th,Phi=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:116
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:117
                            #intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-rD(2))*180/pi),sourceOrientation);
                            resR=resR + multiply(dot(R,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:121
                            resTh=resTh + multiply(dot(Th,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:122
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:123
                            Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:125
                            R,Th,Phi=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:126
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:127
                            resR=resR + multiply(dot(R,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:129
                            resTh=resTh + multiply(multiply(Th,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:130
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:131
                    factor1=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:134
                    factor2=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:135
                    Ex,Ey,Ez=mySph2cart(multiply(EiR,(logical_not(L))) + resR,multiply(EiTh,(logical_not(L))) + resTh,multiply(EiPhi,(logical_not(L))) + resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:137
                    #   [Ext,Eyt,Ezt] = mySph2cart( EiR +  resR*factor2  , EiTh + resTh*factor2 , EiPhi + resPhi*factor2 ,th,phi);
#                  Ex = EiR.*(~L) + resR*factor2;  
#                 Ey = EiTh.*(~L) + resTh*factor2; 
#                 Ez = EiPhi.*(~L) + resPhi*factor2;
               # ext = r>=a;
           #    if(sphr_Nindx == 1.5) #dielectric
                    Ex=(Ex) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:146
                    Ey=(Ey) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:147
                    Ez=(Ez) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:148
                    #     Ex = (Ext - Lx) /epsi0/c/sphr.k ;
            #     Ey = (Eyt - Ly) /epsi0/c/sphr.k ;
            #     Ez = (Ezt - Lz) /epsi0/c/sphr.k ;
            #   end
#                  #Ex = Ex/epsi0/4/pi;
                 # Ey = Ey/epsi0/4/pi;
                 # Ez = Ez/epsi0/4/pi;
                    if (bitand(saveMode,1) == 1 and accN(indx) == n):
                        saveFieldDataCSV(sphr,Ex,Ey,Ez,'GENPS',n,accL,0,range_)
                    if (bitand(saveMode,2) == 2 and accN(indx) == n):
                        Ex[isnan(Ex)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:162
                        Ey[isnan(Ey)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:163
                        Ez[isnan(Ez)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:164
                        saveFieldData(sphr,Ex,Ey,Ez,'GENPS',n,accL,range_,0,rD,dD,firstIndx)
                        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:166
                        firstIndx=firstIndx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:167
                    else:
                        if (bitand(saveMode,1) == 1 and accN(indx) == n):
                            indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData2.m:170
    
    return
    
if __name__ == '__main__':
    pass
    