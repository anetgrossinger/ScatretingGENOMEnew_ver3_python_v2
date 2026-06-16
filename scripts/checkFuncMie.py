# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkFuncMie(mode=None,serialNum=None,Nindx=None,len_=None,*args,**kwargs):
    varargin = checkFuncMie.varargin
    nargin = checkFuncMie.nargin

    addpath(genpath('..'))
    data=load('Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:3
    toPlot=copy(false)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:4
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:5
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:8
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:9
    a=dot(2.5,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:10
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:12
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:13
    #k = 2*pi/lambda(j);
#Nindx = sqrt(permittivity(j));
#Nindx = 1.5; #sqrt(-8.2008+1.72626i);
    BG_Nindx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:17
    #range = 0.1995*10^-6;
    
    range_=dot(40,10 ** - 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:20
    #len = 80;
    
    accL=14
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:23
    accN=14
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:24
    maxL=25
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:25
    maxN=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:26
    #accN = 3;
#rD = [a*3,0.00001,pi/2];
    rD=concat([0,1e-05,pi / 2])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:29
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:31
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:32
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:33
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:34
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:35
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:36
    pwR=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:38
    pwTh=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:39
    pwPhi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:40
    sphrG=loadSphr(maxL,maxN,a,k,Nindx(1),BG_Nindx,len_,mode)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:42
    dD=concat([1,0,0])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:43
    
    l=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:46
    ExGEN,EyGEN,EzGEN=displayFieldData(sphrG,mode,range_,accN,accL,2,10 ** 6,toPlot,0,serialNum,'Re',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:50
    ExGENim,EyGENim,EzGENim=displayFieldData(sphrG,mode,range_,accN,accL,2,10 ** 5,toPlot,0,serialNum,'Im',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:51
    #
    Ex=ExGEN + dot(1j,ExGENim)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:53
    Ey=EyGEN + dot(1j,EyGENim)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:54
    Ez=EzGEN + dot(1j,EzGENim)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:55
    # 
#spherical coordinates
    ext=r > sphrG.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:58
    h=(dot(2,range_)) / (len_ - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:59
    Exx,Exy,Exz=gradient(Ex,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:60
    Exyx,Exyy,Exyz=gradient(Exy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:61
    Exzx,Exyz,Exzz=gradient(Exz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:62
    Exxx,Exxy,Exxz=gradient(Exx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:63
    Eyx,Eyy,Eyz=gradient(Ey,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:65
    Eyxx,Eyyx,Eyxz=gradient(Eyx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:66
    Eyxz,Eyyz,Eyzz=gradient(Eyz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:67
    Eyyx,Eyyy,Eyyz=gradient(Eyy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:68
    Ezx,Ezy,Ezz=gradient(Ez,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:70
    Ezxx,Ezxy,Ezzx=gradient(Ezx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:71
    Ezxy,Ezyy,Ezzy=gradient(Ezy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:72
    Ezzx,Ezzy,Ezzz=gradient(Ezz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:73
    
    if (or_(strcmp(mode,'MIEPS'),strcmp(mode,'MIEPW'))):
        epsiNL=sphrG.epi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:79
    else:
        epsiNL=sphrG.ep
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:81
    
    #         resX = (Eyyx - Exyy - Exzz + Ezzx)./(epsiNL.*(~ext) + ext)./sphrG.k^2;
#         resY = (Ezzy - Eyzz - Eyxx + Exyx)./(epsiNL.*(~ext) + ext)./sphrG.k^2;
#         resZ = (Exzx - Ezxx - Ezyy + Eyyz)./(epsiNL.*(~ext) + ext)./sphrG.k^2;
    
    resX=- (Exxx + Exyy + Exzz) / (multiply(epsiNL,(logical_not(ext))) + ext) / sphrG.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:87
    resY=- (Eyxx + Eyyy + Eyzz) / (multiply(epsiNL,(logical_not(ext))) + ext) / sphrG.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:88
    resZ=- (Ezxx + Ezyy + Ezzz) / (multiply(epsiNL,(logical_not(ext))) + ext) / sphrG.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:89
    # else
#        resX = (Eyyx - Exyy - Exzz + Ezzx).*r.^2/l/(l+1);
#        resY = (Ezzy - Eyzz - Eyxx + Exyx).*r.^2/l/(l+1);
#        resZ = (Exzx - Ezxx - Ezyy + Eyyz).*r.^2/l/(l+1);
#        resX = -(Exxx + Exyy + Exzz ).*r.^2/l/(l+1);
#        resY = -(Eyxx + Eyyy + Eyzz ).*r.^2/l/(l+1);
#        resZ = -(Ezxx  + Ezyy + Ezzz).*r.^2/l/(l+1);
   # end
#    [Fxx,Fxy,Fxz] = gradient(Fx,h,h,h);
#    [Fyx,Fyy,Fyz] = gradient(Fy,h,h,h);
#    [Fzx,Fzy,Fzz] = gradient(Fz,h,h,h);
#    
#    diffE = Exx + Eyy + Ezz;
#    diffF = Fxx + Fyy + Fzz;
# diffF = divergence(X,Y,Z,Fx,Fy,Fz);
    diffX=multiply((resX - Ex) / resX,(r > (sphrG.a + dot(2,h)) + r < (sphrG.a - dot(2,h))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:106
    diffY=multiply((resY - Ey) / resY,(r > (sphrG.a + dot(2,h)) + r < (sphrG.a - dot(2,h))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:107
    diffZ=multiply((resZ - Ez) / resZ,(r > (sphrG.a + dot(2,h)) + r < (sphrG.a - dot(2,h))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:108
    mean(mean(mean(diffX)))
    mean(mean(mean(diffY)))
    mean(mean(mean(diffZ)))
    #   displayFields( real(Ex) , real(Ey) , real(Ez) ,X,Y,Z, accN,accL,1,0,2,range);
    if (toPlot):
        dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:114
        displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,accN,accL,1,dispx,3,10,'')
        displayFields(real(resX),real(resY),real(resZ),X,Y,Z,accN,accL,1,dispx,3,10,'')
    
    tmp2=dot(sqrt(2),x)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:118
    borderX=dot(mean(mean(mean(abs(Ex)))),5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:119
    borderY=dot(mean(mean(mean(abs(Ey)))),5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:120
    borderZ=dot(mean(mean(mean(abs(Ez)))),5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFuncMie.m:121
    displayFields1D(multiply(resX,(abs(resX) < borderX)),multiply(resY,(abs(resY) < borderY)),multiply(resZ,(abs(resZ) < borderZ)),Ex,Ey,Ez,tmp2,'',sphrG.a,dot(len_,3) / 8,cellarray(['diff','field']))
    #displayFields1D(Exxx.*(abs(resX)<border)./sphrG.k^2,Exyy.*(abs(resY)<border)./sphrG.k^2,Exzz.*(abs(resZ)<border)./sphrG.k^2,Eyxx.*(abs(resY)<border)./sphrG.k^2,Eyyy.*(abs(resY)<border)./sphrG.k^2,Eyzz.*(abs(resY)<border)./sphrG.k^2,tmp2,'',sphrG.a,30,{'Ex diff','Ey diff'});
    
    return
    
if __name__ == '__main__':
    pass
    