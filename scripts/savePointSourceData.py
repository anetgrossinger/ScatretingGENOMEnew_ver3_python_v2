# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def savePointSourceData(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,firstIndx=None,noAdditions=None,*args,**kwargs):
    varargin = savePointSourceData.varargin
    nargin = savePointSourceData.nargin

    ##
# dD - orientation of dipole
# rD - position of dipole.
    
    ## Init
#addpath(genpath('..'));
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:8
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:9
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:10
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:11
    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:12
    Jr=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:14
    Jth=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:15
    Jphi=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:16
    coeffTE0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:17
    coeffTM0=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:18
    coeffTE=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:19
    coeffTM=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:20
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:21
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx(1),bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:22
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:33
    #L = isInsideShape(shape, dipoleR); #locationM is the matrix that holds coefficients. they are calculated for if both,neither or only one vector are inside the object (usually sphere).
#  1+L.*( (epsilon_i - epsilon_b)/(epsilon_m - epsilon_i) -1)
    if (sphr.a > rD(1)):
        L=logical_not(L)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:37
    
    x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:39
    y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:40
    z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:41
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:42
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:43
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:44
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:46
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:47
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:48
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
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:66
    ext=r >= a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:67
    EiR=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:69
    EiTh=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:70
    EiPhi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:71
    for aindx in arange(1,length(a)).reshape(-1):
        # ext = r>=a(aindx);
        for kindx in arange(1,length(k)).reshape(-1):
            for q in arange(1,length(sphr_Nindx)).reshape(-1):
                indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:76
                sphr=loadSphr(maxL,maxN,a(aindx),k(kindx),sphr_Nindx(q),bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:77
                if (noAdditions == false):
                    G=greentensor(dot(sphr.k,sqrt(sphr.ep)),xD,yD,zD,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:79
                    G[arange(),1]=dot(G(arange(),1),oD(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:82
                    G[arange(),2]=dot(G(arange(),2),oD(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:83
                    G[arange(),3]=dot(G(arange(),3),oD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:84
                    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:85
                    E0=transpose(reshape(vecG,3,len_ ** 3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:86
                    #for spherical coordinates
                    tmpTh=ravel(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:90
                    tmpPhi=ravel(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:91
                    tmpTh=pi / 2 - tmpTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:92
                    E0sph=zeros(3,length(tmpTh))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:93
                    for thIndx in arange(1,length(tmpTh)).reshape(-1):
                        #for phiIndx = 1:length(tmpPhi)
                        E0sph[arange(),thIndx]=cart2sphvec(transpose(E0(thIndx,arange())),dot(tmpPhi(thIndx),180) / pi,dot(tmpTh(thIndx),180) / pi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:96
                    E0sph=transpose(E0sph)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:99
                    EiPhi=reshape(E0sph(arange(),1),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:100
                    EiTh=- reshape(E0sph(arange(),2),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:101
                    EiR=reshape(E0sph(arange(),3),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:102
                #lognitudinal mode
                factor1=dot(- 1 / 4 / pi / sphr.epi,(sphr.epi - sphr.ep)) / sphr.ep
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:105
                Lx=dot(multiply(reshape(Lx0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:106
                Ly=dot(multiply(reshape(Ly0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:107
                Lz=dot(multiply(reshape(Lz0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:108
                coeffTE0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:110
                coeffTM0[q,arange(),arange()]=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:111
                coeffTE[q,arange(),arange()]=(sphr.epi - sphr.ep) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:112
                coeffTM[q,arange(),arange()]=(sphr.epi - sphr.ep) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:113
                for n in arange(1,accN(end())).reshape(-1):
                    for l in arange(1,accL).reshape(-1):
                        coeffNL_TE=(dot(L,coeffTE0(q,l,n)) + coeffTE(q,l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:116
                        coeffNL_TM=(dot(L,coeffTM0(q,l,n)) + coeffTM(q,l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:117
                        for m in arange(- l,l).reshape(-1):
                            Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:119
                            R,Th,Phi=TEFieldNew(r,th,phi,sphr,n,l,m,ext,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:120
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:121
                            #intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-rD(2))*180/pi),sourceOrientation);
                            resR=resR + multiply(dot(R,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:125
                            resTh=resTh + multiply(dot(Th,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:126
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:127
                            Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:129
                            R,Th,Phi=TMFieldNew(r,th,phi,sphr,n,l,m,ext,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:130
                            intRes=dot(Jr,Radj) + dot(Jth,Thadj) + dot(Jphi,Phiadj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:131
                            resR=resR + multiply(dot(R,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:133
                            resTh=resTh + multiply(multiply(Th,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:134
                            resPhi=resPhi + multiply(dot(Phi,intRes),coeffNL_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:135
                    factor1=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:138
                    factor2=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:139
                    Ex,Ey,Ez=mySph2cart(multiply(EiR,(logical_not(L))) + resR,multiply(EiTh,(logical_not(L))) + resTh,multiply(EiPhi,(logical_not(L))) + resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:141
                    #                                [Ext,Eyt,Ezt] = mySph2cart( EiR.*(~L)*factor1 + resR*factor2  , EiTh.*(~L)*factor1 + resTh*factor2 ,  EiPhi.*(~L)*factor1 + resPhi*factor2 ,th,phi);
#                   Ex = EiR.*(~L) + resR*factor2;  
#                  Ey = EiTh.*(~L) + resTh*factor2; 
#                  Ez = EiPhi.*(~L) + resPhi*factor2;
#                # ext = r>=a;
#                if(sphr_Nindx == 1.5) #dielectric
                    Ex=(Ex + Lx) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:150
                    Ey=(Ey + Ly) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:151
                    Ez=(Ez + Lz) / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:152
                    # #                else
#                  Ex = (Ext - Lx) /epsi0/c/sphr.k ;
#                  Ey = (Eyt - Ly) /epsi0/c/sphr.k ;
#                  Ez = (Ezt - Lz) /epsi0/c/sphr.k ;
#                end
#                  #Ex = Ex/epsi0/4/pi;
                 # Ey = Ey/epsi0/4/pi;
                 # Ez = Ez/epsi0/4/pi;
                    if (bitand(saveMode,1) == 1 and accN(indx) == n):
                        saveFieldDataCSV(sphr,Ex,Ey,Ez,'GENPS',n,accL,0,range_)
                    if (bitand(saveMode,2) == 2 and accN(indx) == n):
                        Ex[isnan(Ex)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:166
                        Ey[isnan(Ey)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:167
                        Ez[isnan(Ez)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:168
                        saveFieldData(sphr,Ex,Ey,Ez,'GENPS',n,accL,range_,0,rD,dD,firstIndx)
                        indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:170
                        firstIndx=firstIndx + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:171
                    else:
                        if (bitand(saveMode,1) == 1 and accN(indx) == n):
                            indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePointSourceData.m:174
    
    return
    
if __name__ == '__main__':
    pass
    