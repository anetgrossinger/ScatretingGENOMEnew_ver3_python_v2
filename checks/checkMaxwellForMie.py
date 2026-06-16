# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkMaxwellForMie(l=None,n=None,m=None,a=None,k=None,name=None,mode=None,len_=None,Nindx=None,*args,**kwargs):
    varargin = checkMaxwellForMie.varargin
    nargin = checkMaxwellForMie.nargin

    #     Nindx = 1.5;
    #len = 50;
    range_=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:4
    h=(dot(2,range_)) / (len_ - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:5
    
    #[sphr,X,Y,Z,r,th,phi] = constructSystem(len,range,a,k);
    #ordersN = 30;
    close_('all')
    
    ep=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:11
    epi=Nindx ** 2 / ep
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:12
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:13
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:14
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:15
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:16
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:17
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:18
    
    #    [funcR,funcTh,funcPhi] = generateMieMode(r,th,phi,sphr,l,m);
    #else
    #    [funcR,funcTh,funcPhi] = TMFieldNew(r,th,phi,sphr,epiNL_TM,n,l,m);
    #end
#     [Ex,Ey,Ez] = saveMieMode(l,m,a,k,mode,false,len,1.5);#mySph2cart(funcR,funcTh,funcPhi,th,phi);
    name1=sprintf('%s%s_MIE_n=%d_l=%d_m=%d',name,mode,n,l,m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:25
    load(sprintf('data/new/%s_r%g_k%g_eps%g_grid%d.mat',name1,a,k,epi,len_),'Ex','Ey','Ez')
    
    ext=r > a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:29
    deltax=abs(Ex) < 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:30
    deltay=abs(Ey) < 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:31
    deltaz=abs(Ez) < 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:32
    sum(sum(sum(logical_not(deltax))))
    Ex=multiply(Ex,deltax) + (logical_not(deltax))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:34
    Ey=multiply(Ey,deltay) + (logical_not(deltay))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:35
    Ez=multiply(Ez,deltaz) + (logical_not(deltaz))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:36
    plotrange=0.1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:38
    
    # displayFields( real(Ex), real(Ey) , real(Ez) ,X,Y,Z, 1,l,m,0,1,plotrange,'' );   
#     resX = zeros(size(Ex));
#     resY = zeros(size(Ey));
#     resZ = zeros(size(Ez));
    Exx,Exy,Exz=gradient(Ex,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:43
    Exyx,Exyy,Exyz=gradient(Exy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:44
    Exzx,Exyz,Exzz=gradient(Exz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:45
    Eyx,Eyy,Eyz=gradient(Ey,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:47
    Eyxx,Eyyx,Eyxz=gradient(Eyx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:48
    Eyxz,Eyyz,Eyzz=gradient(Eyz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:49
    Ezx,Ezy,Ezz=gradient(Ez,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:51
    Ezxx,Ezxy,Ezzx=gradient(Ezx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:52
    Ezxy,Ezyy,Ezzy=gradient(Ezy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:53
    epi=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:55
    resX=(Eyyx - Exyy - Exzz + Ezzx) / (dot(dot(epi,(logical_not(ext))),k ** 2) + dot(k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:56
    resY=(Ezzy - Eyzz - Eyxx + Exyx) / (dot(dot(epi,(logical_not(ext))),k ** 2) + dot(k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:57
    resZ=(Exzx - Ezxx - Ezyy + Eyyz) / (dot(dot(epi,(logical_not(ext))),k ** 2) + dot(k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:58
    diffX=multiply((real(resX) - real(Ex)),(Y < 0))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:60
    
    diffY=multiply((resY - Ey) / Ey,(Y < 0))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:61
    
    diffZ=multiply((resZ - Ez) / Ez,(Y < 0))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMie.m:62
    
    
    displayFields(real(resX),real(resY),real(resZ),X,Y,Z,n,l,m,0,2,plotrange,'')
    displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,n,l,m,0,2,plotrange,'')
    displayFields(real(resX - Ex),multiply(real(resY - Ey),(Y < 0)),multiply(real(resZ - Ez),(Y < 0)),X,Y,Z,n,l,m,0,2,plotrange / 100,'')
    
    return diffX,diffY,diffZ
    
if __name__ == '__main__':
    pass
    