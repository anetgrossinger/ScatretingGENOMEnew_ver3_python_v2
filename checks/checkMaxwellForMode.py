# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkMaxwellForMode(n=None,l=None,m=None,a=None,k=None,mode=None,len_=None,*args,**kwargs):
    varargin = checkMaxwellForMode.varargin
    nargin = checkMaxwellForMode.nargin

    Nindx=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:2
    
    range_=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:4
    h=(dot(2,range_)) / (len_ - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:5
    
    sphr,X,Y,Z,r,th,phi=constructSystem(len_,range_,a,k,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:7
    sphr.ordersN = copy(30)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:8
    sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:9
    epiNL_TE,epiNL_TM=calcEpiNL(sphr,10,true,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:10
    if (mode == 'E'):
        funcR,funcTh,funcPhi=TEFieldNew(r,th,phi,sphr,epiNL_TE,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:12
    else:
        funcR,funcTh,funcPhi=TMFieldNew(r,th,phi,sphr,epiNL_TM,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:14
    
    Ex,Ey,Ez=mySph2cart(funcR,funcTh,funcPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:16
    close_('all')
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:19
    plotrange=abs(max(max(max(real(Ex)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:21
    displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,n,l,m,0,1,plotrange)
    #     resX = zeros(size(Ex));
#     resY = zeros(size(Ey));
#     resZ = zeros(size(Ez));
    Exx,Exy,Exz=gradient(Ex,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:26
    Exyx,Exyy,Exyz=gradient(Exy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:27
    Exzx,Exyz,Exzz=gradient(Exz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:28
    Eyx,Eyy,Eyz=gradient(Ey,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:30
    Eyxx,Eyyx,Eyxz=gradient(Eyx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:31
    Eyxz,Eyyz,Eyzz=gradient(Eyz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:32
    Ezx,Ezy,Ezz=gradient(Ez,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:34
    Ezxx,Ezxy,Ezzx=gradient(Ezx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:35
    Ezxy,Ezyy,Ezzy=gradient(Ezy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:36
    if (mode == 'E'):
        resX=(Eyyx - Exyy - Exzz + Ezzx) / (dot(epiNL_TE(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:39
        resY=(Ezzy - Eyzz - Eyxx + Exyx) / (dot(epiNL_TE(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:40
        resZ=(Exzx - Ezxx - Ezyy + Eyyz) / (dot(epiNL_TE(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:41
    else:
        resX=(Eyyx - Exyy - Exzz + Ezzx) / (dot(epiNL_TM(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:43
        resY=(Ezzy - Eyzz - Eyxx + Exyx) / (dot(epiNL_TM(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:44
        resZ=(Exzx - Ezxx - Ezyy + Eyyz) / (dot(epiNL_TM(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:45
    
    diffX=multiply((resX - Ex) / resX,(r > (sphr.a + h) + r < (sphr.a - h)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:47
    diffY=multiply((resY - Ey) / resX,(r > (sphr.a + h) + r < (sphr.a - h)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:48
    diffZ=multiply((resZ - Ez) / resX,(r > (sphr.a + h) + r < (sphr.a - h)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMaxwellForMode.m:49
    displayFields(real(resX),real(resY),real(resZ),X,Y,Z,n,l,m,0,2,plotrange)
    
    return diffX,diffY,diffZ
    
if __name__ == '__main__':
    pass
    