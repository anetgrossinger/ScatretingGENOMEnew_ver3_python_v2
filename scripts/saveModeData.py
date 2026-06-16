# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveModeData(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,polarization=None,dD=None,firstIndx=None,noAdditions=None,*args,**kwargs):
    varargin = saveModeData.varargin
    nargin = saveModeData.nargin

    #saveMode: 1 csv, 2 mat,3 both
#addpath(genpath('..'));
    coeffTE=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:4
    coeffTM=zeros(length(sphr_Nindx),maxL,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:5
    c=299900000
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:6
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:7
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:8
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:9
    #len = 50;
    
    l=copy(accL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:12
    coeffAngular=multiply(sqrt(multiply((dot(2.0,l) + 1),pi)),(1j ** (l)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:13
    for aindx in arange(1,length(a)).reshape(-1):
        x=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:15
        y=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:16
        z=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:17
        X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:18
        phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:19
        th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:20
        for kindx in arange(1,length(k)).reshape(-1):
            for p in arange(1,length(bg_Nindx)).reshape(-1):
                resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:25
                resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:26
                resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:27
                sphr=loadSphr(maxL,maxN,a(aindx),k(kindx),sphr_Nindx(kindx),bg_Nindx(p),len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:28
                q=copy(kindx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:29
                # sphr.epi = sphr_Nindx(q).^2;
                indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:32
                coeffTE[q,arange(),arange()]=sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:33
                coeffTM[q,arange(),arange()]=sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:34
                if (polarization == 'E'):
                    for n in arange(accN(1),accN(end())).reshape(-1):
                        intTETE=multiply(integrationTETE(E0,maxL,sphr.a,dot(dot(sphr.k,sqrt(sphr.ep)),ones(maxL,1)),sphr.Xnl_TE(arange(),n) / sphr.a),sphr.AmE(arange(),n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:37
                        for l in arange(accL(1),accL(end())).reshape(-1):
                            #for m = -1:2:1
                            m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:42
                            ext=(r > (sphr.a))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:43
                            TEr,TEth,TEphi=TEFieldNew(r,th,phi,sphr,n,l,m,ext,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:44
                            resR=dot(coeffAngular(l),(dot(dot(TEr,intTETE(l)),coeffTE(q,l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:45
                            resTh=dot(coeffAngular(l),(dot(dot(TEth,intTETE(l)),coeffTE(q,l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:46
                            resPhi=dot(coeffAngular(l),(dot(dot(TEphi,intTETE(l)),coeffTE(q,l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:47
                            Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:50
                            if (bitand(saveMode,1) == 1):
                                saveFieldDataCSV(sphr,Ex,Ey,Ez,'GENMD',n,accL,0,range_)
                            if (bitand(saveMode,2) == 2):
                                for l in arange(accL(1),accL(end())).reshape(-1):
                                    saveFieldData(sphr,Ex,Ey,Ez,'GENMD',n,l,range_,0,concat([0,0,1]),concat([0,0,0]),firstIndx)
                                indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:58
                                firstIndx=firstIndx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:59
                            else:
                                if (bitand(saveMode,1) == 1):
                                    indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:62
                            # end
                        #                  [Ex,Ey,Ez] = mySph2cart(pwR + resR ,pwTh + resTh ,  pwPhi + resPhi ,th,phi);
                    #[Ex,Ey,Ez] = mySph2cart(resR , resTh ,  resPhi ,th,phi);
                    #Ex = Ex + E0*exp(1i*sphr.k*sqrt(sphr.ep)*Z);
                    #Ex = Ex/epsi0/4/pi;
                    #Ey = Ey/epsi0/4/pi;
                    #Ez = Ez/epsi0/4/pi;
                        # end
                else:
                    for n in arange(accN(1),accN(end())).reshape(-1):
                        intTMTM=multiply(multiply(integrationTMTM(E0,maxL,sphr.a,dot(dot(sphr.k,sqrt(sphr.ep)),ones(maxL,1)),sphr.Xnl_TM(arange(),n) / sphr.a),sphr.AmH(arange(),n)),(sphr.Xnl_TM(arange(),n) / sphr.k / sphr.a))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:80
                        for l in arange(accL(1),accL(end())).reshape(-1):
                            #for m = -1:2:1
                            m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:85
                            ext=(r > (sphr.a))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:86
                            TMr,TMth,TMphi=TMFieldNew(r,th,phi,sphr,n,l,m,ext,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:87
                            resR=dot(coeffAngular(l),(dot(dot(dot(dot(- 1j,TMr),m),intTMTM(l)),coeffTM(q,l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:88
                            resTh=dot(coeffAngular(l),(dot(dot(dot(dot(- 1j,TMth),m),intTMTM(l)),coeffTM(q,l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:89
                            resPhi=dot(coeffAngular(l),(dot(dot(dot(dot(- 1j,TMphi),m),intTMTM(l)),coeffTM(q,l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:90
                            Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:93
                            if (bitand(saveMode,1) == 1):
                                saveFieldDataCSV(sphr,Ex,Ey,Ez,'GENMD',n,accL,0,range_)
                            if (bitand(saveMode,2) == 2):
                                saveFieldData(sphr,Ex,Ey,Ez,'GENMD',n,accL,range_,0,concat([0,0,1]),concat([0,0,0]),firstIndx)
                                indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:99
                                firstIndx=firstIndx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:100
                            else:
                                if (bitand(saveMode,1) == 1):
                                    indx=indx + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveModeData.m:103
                            # end
                        #                  [Ex,Ey,Ez] = mySph2cart(pwR + resR ,pwTh + resTh ,  pwPhi + resPhi ,th,phi);
                    #[Ex,Ey,Ez] = mySph2cart(resR , resTh ,  resPhi ,th,phi);
                    #Ex = Ex + E0*exp(1i*sphr.k*sqrt(sphr.ep)*Z);
                    #Ex = Ex/epsi0/4/pi;
                    #Ey = Ey/epsi0/4/pi;
                    #Ez = Ez/epsi0/4/pi;
                        # end
    