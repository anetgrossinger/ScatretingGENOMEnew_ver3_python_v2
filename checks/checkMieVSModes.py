# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkMieVSModes(*args,**kwargs):
    varargin = checkMieVSModes.varargin
    nargin = checkMieVSModes.nargin

    sphr,X,Y,Z,r,th,phi=constructSystem(50,3,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:2
    l=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:3
    resRM=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:4
    resThM=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:5
    resPhiM=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:6
    resRN=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:8
    resThN=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:9
    resPhiN=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:10
    normCoeffM=- sqrt(dot(multiply(dot(l,(l + 1)),pi) / (dot(2.0,l) + 1),factorial(l + 1)) / factorial(l - 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:12
    normCoeffN=dot(1j,sqrt(dot(multiply(dot(l,(l + 1)),pi) / (dot(2.0,l) + 1),factorial(l + 1)) / factorial(l - 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:13
    for m in arange(- 1,1,2).reshape(-1):
        MOr,MOth,MOphi=TEFieldNewDebug(r,th,phi,sphr,dot(sphr.k,sphr.a),1,l,m,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:16
        NEr,NEth,NEphi=TMFieldNewDebug(r,th,phi,sphr,dot(sphr.k,sphr.a),1,l,m,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:17
        # if(m>0)
        resRM=(resRM + MOr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:21
        resThM=(resThM + MOth)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:22
        resPhiM=(resPhiM + MOphi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:23
        #   resRM =   resRM - MOr*sqrt(factorial(l-m)/factorial(l+m))  ;
         #   resThM =  resThM - MOth*sqrt(factorial(l-m)/factorial(l+m)) ;
         #   resPhiM = resPhiM - MOphi*sqrt(factorial(l-m)/factorial(l+m)) ;
        #end
        #        if(m>0)
        resRN=(resRN + dot(m,NEr))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:32
        resThN=(resThN + dot(m,NEth))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:33
        resPhiN=(resPhiN + dot(m,NEphi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:34
        #         else
#             resRN =   resRN + 1i*NEr*factorial(l-m)/factorial(l+m)  ;
#             resThN =  resThN + NEth*factorial(l-m)/factorial(l+m) ;
#             resPhiN = resPhiN + NEphi*factorial(l-m)/factorial(l+m) ;
#   
#         end
    
    
    resRM=multiply(resRM,normCoeffM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:43
    resThM=multiply(resThM,normCoeffM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:44
    resPhiM=multiply(resPhiM,normCoeffM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:45
    resRN=multiply(resRN,normCoeffN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:46
    resThN=multiply(resThN,normCoeffN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:47
    resPhiN=multiply(resPhiN,normCoeffN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:48
    
    Ex,Ey,Ez=mySph2cart(resRN,resThN,resPhiN,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:51
    Jx=real(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:52
    Jy=real(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:53
    Jz=real(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:54
    dispx=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:55
    displayFields(Jx,Jy,Jz,X,Y,Z,1,l,1,dispx,1,1)
    Mr,Mth,Mphi=MOField(r,th,phi,sphr.k,l,1,1,dot(sphr.k,sphr.a),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:58
    Nr,Nth,Nphi=NEField(r,th,phi,sphr.k,l,1,1,dot(sphr.k,sphr.a),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:59
    
    resR=(Nr) / resRN
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:61
    resTh=(Nth) / resThN
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:62
    resPhi=(Nphi) / resPhiN
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:63
    
    Ex,Ey,Ez=mySph2cart(Nr,Nth,Nphi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:65
    Jx=real(Ex)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:66
    Jy=real(Ey)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:67
    Jz=real(Ez)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:68
    dispx=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkMieVSModes.m:69
    displayFields(Jx,Jy,Jz,X,Y,Z,1,l,1,dispx,1,1)
    max(max(max(resTh)))
    max(max(max(resPhi)))
    max(max(max(resR)))
    return
    
if __name__ == '__main__':
    pass
    