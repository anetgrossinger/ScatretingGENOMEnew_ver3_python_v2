# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def summationCheck(n=None,l=None,m=None,a=None,k=None,len_=None,*args,**kwargs):
    varargin = summationCheck.varargin
    nargin = summationCheck.nargin

    Nindx=- 20 + 1.5j
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:2
    Nindx_bg=1.8
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:3
    #len = 80;
    addpath(genpath('..'))
    range_=copy(a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:6
    maxLGenome=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:7
    ordersN=20
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:8
    saveSphr(maxLGenome,ordersN,a,k,Nindx,Nindx_bg,len_,'GEN')
    sphr=loadSphr(maxLGenome,ordersN,a,k,Nindx,Nindx_bg,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:10
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:11
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:12
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:13
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:14
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:15
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:16
    funcR,funcTh,funcPhi=TEFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:18
    funcRAdj,funcThAdj,funcPhiAdj=TEFieldNewAdj(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:19
    ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:20
    Ex,Ey,Ez=mySph2cart(multiply(funcR,(logical_not(ext))),multiply(funcTh,(logical_not(ext))),multiply(funcPhi,(logical_not(ext))),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:21
    ExA,EyA,EzA=mySph2cart(multiply((logical_not(ext)),funcRAdj),multiply((logical_not(ext)),funcThAdj),multiply((logical_not(ext)),funcPhiAdj),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:22
    tmp=dot((multiply(Ex,ExA) + multiply(Ey,EyA) + multiply(Ez,EzA)),(dot(2,range_) / (len_ - 1)) ** 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:24
    summTE=sum(sum(sum(tmp)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:25
    funcR,funcTh,funcPhi=TMFieldNew(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:26
    funcRAdj,funcThAdj,funcPhiAdj=TMFieldNewAdj(r,th,phi,sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:27
    Ex,Ey,Ez=mySph2cart(multiply(funcR,(logical_not(ext))),multiply(funcTh,(logical_not(ext))),multiply(funcPhi,(logical_not(ext))),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:28
    ExA,EyA,EzA=mySph2cart(multiply((logical_not(ext)),funcRAdj),multiply((logical_not(ext)),funcThAdj),multiply((logical_not(ext)),funcPhiAdj),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:29
    tmp=dot(((multiply(Ex,ExA)) + (multiply(Ey,EyA)) + (multiply(Ez,EzA))),(dot(2,range_) / (len_ - 1)) ** 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:31
    summTM=sum(sum(sum(tmp)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/summationCheck.m:32
    return summTE,summTM
    
if __name__ == '__main__':
    pass
    