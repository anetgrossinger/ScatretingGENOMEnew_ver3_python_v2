# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def rootscheck(k=None,*args,**kwargs):
    varargin = rootscheck.varargin
    nargin = rootscheck.nargin

    #known problems 
#when ak<0.01 and l>9
#when n is small (just take larger n and use the relevant n values)
    a=2.0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:5
    toSave=copy(true)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:7
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:8
    Nindx=2.1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:9
    n=20
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:10
    l=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:11
    Nindx_bg=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:12
    saveSphr(l,n,a,k,Nindx,Nindx_bg,len_,'GEN')
    sphrG=loadSphr(l,n,a,k,Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:14
    res=(sphrG.Xnl_TM(arange(1,l),arange(1,3)) / a / k) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:15
    # equation ratios
    kperp=dot(dot(a,k),Nindx_bg)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:17
    xnl=sphrG.Xnl_TM(2,arange(1,3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:18
    #TM
    jrat=(1 + multiply(DSphericalBesselJ(l,xnl),xnl) / SphericalBesselJ(l,xnl)) / xnl ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:20
    hrat=(dot(kperp,DSphericalHankelH(l,kperp)) / SphericalHankelH1(l,kperp) + 1) / kperp ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:21
    #TE
#jrat = DSphericalBesselJ(l,xnl).*xnl./SphericalBesselJ(l,xnl);
#hrat = DSphericalHankelH(l,kperp)/SphericalHankelH1(l, kperp)*kperp;
    
    # determinant
    detm=jrat - hrat
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootscheck.m:27