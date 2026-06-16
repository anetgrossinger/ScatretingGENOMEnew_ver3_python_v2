# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveDataFunc(flag=None,serialNum=None,Nindx=None,len_=None,*args,**kwargs):
    varargin = saveDataFunc.varargin
    nargin = saveDataFunc.nargin

    addpath(genpath('..'))
    #posible flags: dialectric/plasmonic, radial/angular,save/load sphr, 
#add L-mode, 2D/3D, Display1D/2D/3D, save CSV/MAT, real/imag, 
#data from file + line, Electric/Magnetic field,Cart/Sphr Coords
#flag = 'PW';#'MD','PW','PS','GRN','MIEPW','MIEPS','PLN'
    newSphr=copy(true)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:7
    fromfile=copy(false)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:8
    field='E'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:9
    dim3D=copy(true)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:10
    #serialNum = 1;
    mode='Re'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:12
    toDisplay=copy(false)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:13
    saveMode=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:14
    
    if (fromfile):
        data=load('Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:17
        data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:18
        lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:19
        permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:20
        j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:21
        k=dot(2,pi) / lambda_(j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:22
    else:
        #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
        k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:27
    
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:30
    BG_Nindx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:31
    range_=concat([0,dot(40,10 ** - 9)])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:33
    #len = 80;
    if (or_(strcmp(flag,'PW'),strcmp(flag,'PS'))):
        accL=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:36
        accN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:37
    else:
        accL=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:39
        accN=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:40
    
    maxL=25
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:42
    maxN=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:43
    #accN = 3;
    if (newSphr):
        sphr=saveSphr(maxL,maxN,a,k,Nindx(1),BG_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:46
    else:
        sphr=loadSphr(maxL,maxN,a,k,Nindx(1),BG_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:48
    
    pwR=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:51
    pwTh=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:52
    pwPhi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:53
    #for p = 2:length(Nindx)
#  #   copySphr(sphr,Nindx(p),len, 'GEN'); 
#  #end
    
    jones=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:59
    rD=concat([dot(a,4) / 6,1e-05,pi / 2])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:60
    dD=concat([1,0,0])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:61
    
    if char('MD') == (flag):
        if (mod(serialNum,2)):
            saveModeData(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,'E',dD,serialNum)
        else:
            saveModeData(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,'M',dD,serialNum)
    else:
        if char('PW') == (flag):
            if (field == 'E'):
                savePlaneWaveData(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,jones,dD,serialNum)
            else:
                savePlaneWaveDataH(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,jones,dD,serialNum)
        else:
            if char('PS') == (flag):
                if (field == 'E'):
                    savePointSourceData(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,rD,dD,serialNum)
                else:
                    savePointSourceDataH(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,rD,dD,serialNum)
            else:
                if char('GRN') == (flag):
                    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:82
                    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:83
                    G=greentensor(dot(sphrG.k,sqrt(sphrG.ep)),xD,yD,zD,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:85
                    G[arange(),1]=dot(G(arange(),1),oD(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:88
                    G[arange(),2]=dot(G(arange(),2),oD(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:89
                    G[arange(),3]=dot(G(arange(),3),oD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:90
                    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:91
                    E0=transpose(reshape(vecG,3,len_ ** 3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:92
                    Ex=reshape(E0(arange(),1),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:93
                    Ey=reshape(E0(arange(),2),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:94
                    Ez=reshape(E0(arange(),3),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:95
                    if (bitand(saveMode,1) == 1):
                        saveFieldDataCSV(sphr,Ex,Ey,Ez,'GREEN',accN,accL,0,range_)
                    if (bitand(saveMode,2) == 2):
                        saveFieldData(sphr,Ex,Ey,Ez,'GREEN',accN,accL,range_,0,concat([0,0,1]),concat([0,0,0]),serialNum)
                        serialNum=serialNum + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:101
                else:
                    if char('MIEPW') == (flag):
                        sphr=saveSphr(maxL,maxN,a,k,Nindx,BG_Nindx,len_,'MIEPW')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:104
                        pwR,pwTh,pwPhi=MiePlanewaveSolution(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,jones,dD,serialNum,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:105
                    else:
                        if char('MIEPS') == (flag):
                            #  [pwR,pwTh,pwPhi] = pointSourceMie(maxN,maxL,l,a,k,true,BG_Nindx,Nindx,len,range,0,rD,dD);
                            pass
                        else:
                            if char('PLN') == (flag):
                                savePlaneWaveOnly(maxN,accN,maxL,accL,a,k,BG_Nindx,Nindx,len_,range_,2,jones,dD,serialNum)
    
    
    if (toDisplay):
        if (dim3D):
            if (or_(strcmp(flag,'GRN'),strcmp(flag,'PLN'))):
                ExGEN,EyGEN,EzGEN=displayFieldData(sphr,flag,range_,sphrG.ordersN,sphrG.orders,1,0,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:115
            else:
                ExGEN,EyGEN,EzGEN=displayFieldData(sphr,sprintf('GEN%s',flag),range_,sphrG.ordersN,sphrG.orders,1,0,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:117
        else:
            ExGEN,EyGEN,EzGEN=displayFieldData2D(sphr,sprintf('GEN%s',flag),range_,sphrG.ordersN,sphrG.orders,1,10 ** 19,true,0,serialNum,mode,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveDataFunc.m:120
    
    return
    
if __name__ == '__main__':
    pass
    