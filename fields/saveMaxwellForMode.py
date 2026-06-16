# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveMaxwellForMode(n=None,l=None,m=None,a=None,k=None,mode=None,*args,**kwargs):
    varargin = saveMaxwellForMode.varargin
    nargin = saveMaxwellForMode.nargin

    Nindx=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:2
    
    range_=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:4
    for len_ in arange(50,120,10).reshape(-1):
        h=(dot(2,range_)) / (len_ - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:7
        sphr,X,Y,Z,r,th,phi=constructSystem(len_,range_,a,k,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:9
        sphr.ordersN = copy(30)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:10
        sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:11
        epiNL_TE,epiNL_TM=calcEpiNL(sphr,10,true,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:12
        if (mode == 'E'):
            funcR,funcTh,funcPhi=TEFieldNew(r,th,phi,sphr,epiNL_TE,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:14
        else:
            funcR,funcTh,funcPhi=TMFieldNew(r,th,phi,sphr,epiNL_TM,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:16
        Ex,Ey,Ez=mySph2cart(funcR,funcTh,funcPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:18
        close_('all')
        ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:21
        #   displayFields( real(Ex), real(Ey) , real(Ez) ,X,Y,Z, n,l,m,0,1,plotrange );   
    #     resX = zeros(size(Ex));
    #     resY = zeros(size(Ey));
    #     resZ = zeros(size(Ez));
        Exx,Exy,Exz=gradient(Ex,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:28
        Exyx,Exyy,Exyz=gradient(Exy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:29
        Exzx,Exyz,Exzz=gradient(Exz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:30
        Eyx,Eyy,Eyz=gradient(Ey,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:32
        Eyxx,Eyyx,Eyxz=gradient(Eyx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:33
        Eyxz,Eyyz,Eyzz=gradient(Eyz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:34
        Ezx,Ezy,Ezz=gradient(Ez,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:36
        Ezxx,Ezxy,Ezzx=gradient(Ezx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:37
        Ezxy,Ezyy,Ezzy=gradient(Ezy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:38
        if (mode == 'E'):
            resX=(Eyyx - Exyy - Exzz + Ezzx) / (dot(epiNL_TE(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:41
            resY=(Ezzy - Eyzz - Eyxx + Exyx) / (dot(epiNL_TE(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:42
            resZ=(Exzx - Ezxx - Ezyy + Eyyz) / (dot(epiNL_TE(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:43
        else:
            resX=(Eyyx - Exyy - Exzz + Ezzx) / (dot(epiNL_TM(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:45
            resY=(Ezzy - Eyzz - Eyxx + Exyx) / (dot(epiNL_TM(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:46
            resZ=(Exzx - Ezxx - Ezyy + Eyyz) / (dot(epiNL_TM(l,n) ** 2 / sphr.a ** 2.0,(logical_not(ext))) + dot(sphr.k ** 2.0,ext))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:47
        diffX=multiply((resX - Ex) / resX,(r > (sphr.a + h) + r < (sphr.a - h)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:49
        diffY=multiply((resY - Ey) / resY,(r > (sphr.a + h) + r < (sphr.a - h)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:50
        diffZ=multiply((resZ - Ez) / resZ,(r > (sphr.a + h) + r < (sphr.a - h)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMaxwellForMode.m:51
        saveFieldData(sphr,diffX,diffY,diffZ,sprintf('maxwellModeT%s_n=%d_l=%d_m=%d_len=%d',mode,n,l,m,len_))
    
    return
    
if __name__ == '__main__':
    pass
    