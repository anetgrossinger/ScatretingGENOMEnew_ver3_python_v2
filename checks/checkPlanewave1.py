# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkPlanewave(*args,**kwargs):
    varargin = checkPlanewave.varargin
    nargin = checkPlanewave.nargin

    #planeWaveTE
    maxL=6
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:3
    #l=1;
#m=1;
    n=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:6
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:7
    range_=3.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:8
    close_('all')
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:11
    # background properties
    sphr.ep = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:14
    
    # field properties
    sphr.k = copy(0.3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:17
    
    # sphrinder properties
    sphr.a = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:20
    sphr.ordersN = copy(20)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:21
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:22
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:23
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:24
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:25
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:26
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:27
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:29
    Ex,Ey,Ez=genWave(len_,range_,'x plane polarized',E0,0,sphr.k,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:30
    Jx=real(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:31
    Jy=real(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:32
    Jz=real(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:33
    dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:34
    displayFields(Jx,Jy,Jz,X,Y,Z,n,1,1,dispx,1,0)
    
    #  load('data/TEeigenValues','epiNL');
#  epiNLTE = epiNL;
#  load('data/TMeigenValues','epiNL');
#  epiNLTM = epiNL;
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:42
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:43
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:44
    for l in arange(1,maxL).reshape(-1):
        # normCoeffM =  sqrt(l*(l+1).*4.*pi./(2.*l+1)*factorial(l+1)/factorial(l-1))/2 ;
     # normCoeffN =  sqrt(4.*pi./(2.*l+1)*factorial(l+1)/factorial(l-1))/2 ;
        #coeff = E0*1i^l*(2*l+1)/(l*(l+1))*normCoeffM;
        coeffTot=dot(dot(E0,1j ** l),sqrt(multiply((dot(2,l) + 1),pi)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:50
        for m in arange(- 1,1,2).reshape(-1):
            MOr,MOth,MOphi=TEFieldNewDebug(r,th,phi,sphr,dot(sphr.k,sphr.a),n,l,m,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:52
            NEr,NEth,NEphi=TMFieldNewDebug(r,th,phi,sphr,dot(sphr.k,sphr.a),n,l,m,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:53
            resR=resR + dot(coeffTot,(MOr - dot(NEr,m)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:54
            resTh=resTh + dot(coeffTot,(MOth - dot(NEth,m)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:55
            resPhi=resPhi + dot(coeffTot,(MOphi - dot(NEphi,m)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:56
    
    Ex,Ey,Ez=mySph2cart(resR,resTh,resPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:59
    Jx=real(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:60
    Jy=real(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:61
    Jz=real(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:62
    dispx=concat([x(floor(len_ / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkPlanewave1.m:63
    displayFields(Jx,Jy,Jz,X,Y,Z,n,l,m,dispx,1,0)
    return resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    