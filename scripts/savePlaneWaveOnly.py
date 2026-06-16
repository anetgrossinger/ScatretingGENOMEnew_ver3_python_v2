# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def savePlaneWaveOnly(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,firstIndx=None,*args,**kwargs):
    varargin = savePlaneWaveOnly.varargin
    nargin = savePlaneWaveOnly.nargin

    #saveMode: 1 csv, 2 mat,3 both
    
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:4
    x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:5
    y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:6
    z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:7
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:8
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:9
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:10
    #ext = r>a;
    EiR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:13
    EiTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:14
    EiPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:15
    
    #    HiR = zeros(size(r));
#   HiTh = zeros(size(r));
#   HiPhi = zeros(size(r));
    
    ELR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:21
    ELTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:22
    ELPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:23
    #    HLR = zeros(size(r));
#    HLTh = zeros(size(th));
#    HLPhi = zeros(size(phi));
    
    ESR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:29
    ESTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:30
    ESPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:31
    #    HSR = zeros(size(r));
#    HSTh = zeros(size(th));
#    HSPhi = zeros(size(phi));
    
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:37
    E0th=ones(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:38
    E0phi=ones(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:39
    #    H0r = ones(size(r));
#    H0th = ones(size(th));
#    H0phi = ones(size(phi));
    
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:46
    indx=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:47
    #for l = maxL:-1:1
    
    for l in arange(1,max(accL)).reshape(-1):
        #   l = maxL;
        #     [MrJ,MthJ,MphiJ,MrH,MthH,MphiH] = MOField(r,th,phi,sphr,l,m,sphr.epi);
#     [NrJ,NthJ,NphiJ,NrH,NthH,NphiH] = NEField(r,th,phi,sphr,l,m,sphr.epi);
#
        MrJi,MthJi,MphiJi,MrH,MthH,MphiH=MOField(r,th,phi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:56
        NrJi,NthJi,NphiJi,NrH,NthH,NphiH=NEField(r,th,phi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:57
        EiR,EiTh,EiPhi=EiField(l,EiR,EiTh,EiPhi,E0r,E0th,E0phi,ones(1,l),ones(1,l),MrJi,MthJi,MphiJi,NrJi,NthJi,NphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:59
        #        [NrJ,NthJ,NphiJ,NrH,NthH,NphiH] = NOField(r,th,phi,sphr,l,m,sphr.epi);
        #        [HiR,HiTh,HiPhi] = HiField(sphr,1,1,l,HiR,HiTh,HiPhi,H0r,H0th,H0phi,ones(1,l),ones(1,l),MrJ.*ext,MthJ.*ext,MphiJ.*ext,NrJ.*ext,NthJ.*ext,NphiJ.*ext);
    #        [HLR,HLTh,HLPhi] = HiField(sphr,sphr.epi,1,l,HLR,HLTh,HLPhi,H0r,H0th,H0phi,d,c,MrJ.*(~ext),MthJ.*(~ext),MphiJ.*(~ext),NrJ.*(~ext),NthJ.*(~ext),NphiJ.*(~ext));
    #        [HSR,HSTh,HSPhi] = HiField(sphr,1,1,l,HSR,HSTh,HSPhi,H0r,H0th,H0phi,-a,-b,MrH,MthH,MphiH,NrH,NthH,NphiH);
    
    Ex,Ey,Ez=mySph2cart(EiR,EiTh,EiPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/savePlaneWaveOnly.m:72
    #          Ex = ELR.*(~ext) + (ESR + EiR).*ext;
#          Ey = ELTh.*(~ext) + (ESTh + EiTh).*ext;
#          Ez = ELPhi.*(~ext) + (ESPhi + EiPhi).*ext;
# #
    if (saveMode > 0):
        saveFieldData(sphr,Ex,Ey,Ez,'PLN',maxN,accL,range_,0,concat([0,0,0]),concat([1,0,0]),firstIndx)
    
    return EiR,EiTh,EiPhi
    
if __name__ == '__main__':
    pass
    