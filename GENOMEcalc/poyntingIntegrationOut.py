# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def poyntingIntegrationOut(sphr=None,dD=None,rD=None,mode=None,*args,**kwargs):
    varargin = poyntingIntegrationOut.varargin
    nargin = poyntingIntegrationOut.nargin

    #bg_ep = bg_Nindx*bg_Nindx;
    maxL=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:3
    maxN=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:4
    # Bnl = normalizationCoeffCalcB(sphr,mode);
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:6
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:7
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:8
    res=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:9
    if (mode == 'E'):
        coeffTE=1.0 / ((sphr.Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:12
        coeff=1 / sphr.mu / mu0 / c
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:13
    else:
        coeffTM=1.0 / ((sphr.Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:15
        coeff=dot(dot(epsi0,c),sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:16
    
    for n in arange(1,maxN).reshape(-1):
        for n1 in arange(1,maxN).reshape(-1):
            for l in arange(1,maxL).reshape(-1):
                sumDipole=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:22
                sumDipole1=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:23
                if (mode == 'E'):
                    for m in arange(- l,l).reshape(-1):
                        Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:26
                        sumDipole=sumDipole + dot(Radj,dD(1)) + dot(Thadj,dD(2)) + dot(Phiadj,dD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:27
                        Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n1,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:28
                        sumDipole1=sumDipole1 + dot(Radj,dD(1)) + dot(Thadj,dD(2)) + dot(Phiadj,dD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:29
                    rPart=dot(dot(dot(dot(dot(dot(1 / sphr.k ** 2 / sphr.ep,sphr.BmE(l,n)),conj(sphr.BmE(l,n1))),coeffTE(l,n)),conj(coeffTE(l,n1))),sumDipole),conj(sumDipole1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:31
                else:
                    for m in arange(- l,l).reshape(-1):
                        Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:34
                        sumDipole=sumDipole + dot(Radj,dD(1)) + dot(Thadj,dD(2)) + dot(Phiadj,dD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:35
                        Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n1,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:36
                        sumDipole1=sumDipole1 + dot(Radj,dD(1)) + dot(Thadj,dD(2)) + dot(Phiadj,dD(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:37
                    rPart=dot(dot(dot(dot(dot(dot(1 / sphr.k ** 2 / sphr.ep,sphr.BmH(l,n)),conj(sphr.BmH(l,n1))),coeffTM(l,n)),conj(coeffTM(l,n1))),sumDipole),conj(sumDipole1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:39
                angPart=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:41
                #for m = -maxL:maxL
            #   angPart = 1;
            #end
                res=res + dot(0.5,real(dot(dot(rPart,angPart),coeff)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/poyntingIntegrationOut.m:45
    
    #  mu0^2/4/pi/3/c^3*sqrt(sphr.ep)/epsi0
    return res
    
if __name__ == '__main__':
    pass
    