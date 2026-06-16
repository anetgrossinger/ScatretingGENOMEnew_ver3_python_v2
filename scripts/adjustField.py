# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def adjustField(sphr=None,Ex0=None,Ey0=None,Ez0=None,range_=None,orientation=None,lmode=None,*args,**kwargs):
    varargin = adjustField.varargin
    nargin = adjustField.nargin

    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:2
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:3
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:4
    if (orientation == 'r'):
        oD=concat([0,0,1])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:6
    else:
        oD=concat([0,1,0])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:8
    
    xD=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:10
    yD=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:11
    zD=sphr.a / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:12
    len_=sphr.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:13
    x=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:14
    y=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:15
    z=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:16
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:17
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:18
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:19
    #lognitudinal mode
    ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:21
    # sphr = loadSphr(maxL, maxN, a(aindx), k(kindx), sphr_Nindx(q),bg_Nindx, len, 'GEN');
    G=greentensor(dot(sphr.k,sqrt(sphr.ep)),xD,yD,zD,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:24
    #G is a symmetric tensor
    G[arange(),1]=dot(G(arange(),1),oD(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:27
    G[arange(),2]=dot(G(arange(),2),oD(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:28
    G[arange(),3]=dot(G(arange(),3),oD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:29
    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:30
    E0=transpose(reshape(vecG,3,len_ ** 3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:31
    E0x=dot(reshape(E0(arange(),1),len_,len_,len_) / epsi0 / c,sphr.k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:32
    E0y=dot(reshape(E0(arange(),2),len_,len_,len_) / epsi0 / c,sphr.k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:33
    E0z=dot(reshape(E0(arange(),3),len_,len_,len_) / epsi0 / c,sphr.k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:34
    Lx0,Ly0,Lz0=lMode(xD,yD,zD,ravel(X),ravel(Y),ravel(Z),oD(1),oD(2),oD(3),sphr.a,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:36
    factor1=dot(1 / 4 / pi / sphr.epi / epsi0 / c / sphr.k,(sphr.epi - sphr.ep)) / sphr.ep
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:37
    factor2=1 / 4 / pi / sphr.epi / epsi0 / c / sphr.k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:38
    Lx=dot(multiply(reshape(Lx0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:40
    Ly=dot(multiply(reshape(Ly0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:41
    Lz=dot(multiply(reshape(Lz0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:42
    Lx2=dot(multiply(reshape(Lx0,len_,len_,len_),(logical_not(ext))),factor2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:43
    Ly2=dot(multiply(reshape(Ly0,len_,len_,len_),(logical_not(ext))),factor2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:44
    Lz2=dot(multiply(reshape(Lz0,len_,len_,len_),(logical_not(ext))),factor2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:45
    #   iEx = 1i*imag((0*E0x.*(ext) + E0x.*(~ext)) + (Ex0.*(ext) + Ex0.*(~ext)));
#  iEy = 1i*imag((0*E0y.*(ext) + E0y.*(~ext)) + (Ey0.*(ext) + Ey0.*(~ext)));
#  iEz = 1i*imag((0*E0z.*(ext) + E0z.*(~ext)) + (Ez0.*(ext) + Ez0.*(~ext)));
#  f = 0;
#  if(lmode)
#      sum(sum(sum(Lz)))
#     Ex = iEx + real((-f*E0x.*(ext) + E0x.*(~ext)) +(f+1)* (Ex0.*(ext) + Ex0.*(~ext)))  ;
#     Ey = iEy + real((-f*E0y.*(ext) + E0y.*(~ext)) +(f+1)* (Ey0.*(ext) + Ey0.*(~ext))) ;#+Ly*0.5 ;
#     Ez = iEz + real((-f*E0z.*(ext) + E0z.*(~ext)) +(f+1)* (Ez0.*(ext) + Ez0.*(~ext)));#+1i*0.037*10^16;
#  else
#      sum(sum(sum(Lz)))
#      Ex = iEx + real((-f*E0x.*(ext) + E0x.*(~ext)) +(f+1)* (Ex0.*(ext) + Ex0.*(~ext))) -Lx2  ;
#     Ey = iEy + real((-f*E0y.*(ext) + E0y.*(~ext)) +(f+1)* (Ey0.*(ext) + Ey0.*(~ext))) -Ly2;#+Ly*0.5 ;
#     Ez = iEz + real((-f*E0z.*(ext) + E0z.*(~ext)) +(f+1)* (Ez0.*(ext) + Ez0.*(~ext)))-Lz2;#+1i*0.037*10^16;
#  end
    factor1=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:62
    Ex=(multiply(E0x,(ext)) + multiply(E0x,(logical_not(ext)))) + (multiply(dot(factor1,Ex0),(ext)) + multiply(Ex0,(logical_not(ext)))) + Lx
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:63
    Ey=((multiply(E0y,(ext)) + multiply(E0y,(logical_not(ext)))) + (multiply(dot(factor1,Ey0),(ext)) + multiply(Ey0,(logical_not(ext))))) + Ly
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:64
    
    Ez=((multiply(E0z,(ext)) + multiply(E0z,(logical_not(ext)))) + (multiply(dot(factor1,Ez0),(ext)) + multiply(Ez0,(logical_not(ext))))) + Lz
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/adjustField.m:65
    return Ex,Ey,Ez,Lx,Ly,Lz,E0x,E0y,E0z
    
if __name__ == '__main__':
    pass
    