# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def MiePlanewaveSolution2D(maxL=None,maxN=None,a=None,k=None,toSave=None,len_=None,Nindx=None,saveEachL=None,normal2plane=None,dValue=None,*args,**kwargs):
    varargin = MiePlanewaveSolution2D.varargin
    nargin = MiePlanewaveSolution2D.nargin

    if (nargin < 2):
        a=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:3
        k=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:4
    
    #maxL =5;
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:8
    n=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:9
    
    value=pi / 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:10
    sphr=loadSphr(maxL,maxN,a,k,Nindx,len_,'MIEPW')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:11
    # [ Ex, Ey ,Ez ] = loadFieldData(sphr,strcat('MIEPS',normal2plane),len);
# if numel(Ex) > 1 || numel(Ey) > 1|| numel(Ez) > 1
#     return;
# end
    
    range_=1.25
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:17
    #close all
    
    X,Y,r,th,phi=constructSystem2D(sphr,range_,normal2plane,dValue,nargout=5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:20
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:22
    #  EiR = E0*exp(1i*cos(th).*(r)*k).*sin(th).*cos(phi);
#  EiTh = E0*exp(1i*cos(th).*(r)*k).*cos(th).*cos(phi);
#  EiPhi = -E0*exp(1i*cos(th).*(r)*k).*sin(phi);
    
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:27
    EiR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:28
    EiTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:29
    EiPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:30
    #
    HiR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:32
    HiTh=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:33
    HiPhi=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:34
    ELR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:36
    ELTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:37
    ELPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:38
    HLR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:40
    HLTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:41
    HLPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:42
    ESR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:44
    ESTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:45
    ESPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:46
    HSR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:48
    HSTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:49
    HSPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:50
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:52
    E0th=ones(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:53
    E0phi=ones(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:54
    H0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:56
    H0th=ones(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:57
    H0phi=ones(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:58
    a,b,c,d=calcCoeff(sphr,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:60
    
    for l in arange(1,maxL).reshape(-1):
        #   l = maxL;
#         EiR = zeros(size(r));
#     EiTh = zeros(size(th));
#     EiPhi = zeros(size(phi));
#    
#    ELR = zeros(size(r));
#    ELTh = zeros(size(th));
#    ELPhi = zeros(size(phi));
#  
#    ESR = zeros(size(r));
#    ESTh = zeros(size(th));
#    ESPhi = zeros(size(phi));
   # for n = 1:indx2
        MrJ,MthJ,MphiJ,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:77
        NrJ,NthJ,NphiJ,NrH,NthH,NphiH=NEField(r,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:78
        MrJi,MthJi,MphiJi,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:80
        NrJi,NthJi,NphiJi,NrH,NthH,NphiH=NEField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:81
        EiR,EiTh,EiPhi=EiField(l,EiR,EiTh,EiPhi,E0r,E0th,E0phi,ones(1,l),ones(1,l),MrJi,MthJi,MphiJi,NrJi,NthJi,NphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:83
        ELR,ELTh,ELPhi=EiField(l,ELR,ELTh,ELPhi,E0r,E0th,E0phi,c,d,multiply(MrJ,(logical_not(ext))),multiply(MthJ,(logical_not(ext))),multiply(MphiJ,(logical_not(ext))),multiply(NrJ,(logical_not(ext))),multiply(NthJ,(logical_not(ext))),multiply(NphiJ,(logical_not(ext))),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:84
        ESR,ESTh,ESPhi=EiField(l,ESR,ESTh,ESPhi,E0r,E0th,E0phi,- b,- a,MrH,MthH,MphiH,NrH,NthH,NphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:85
        #        [MrJ,MthJ,MphiJ,MrH,MthH,MphiH] = MEField(r,th,phi,sphr,l,m,sphr.epi);
#        [NrJ,NthJ,NphiJ,NrH,NthH,NphiH] = NOField(r,th,phi,sphr,l,m,sphr.epi);
#         
#        [HiR,HiTh,HiPhi] = HiField(sphr,1,1,l,HiR,HiTh,HiPhi,H0r,H0th,H0phi,ones(1,l),ones(1,l),MrJ.*ext,MthJ.*ext,MphiJ.*ext,NrJ.*ext,NthJ.*ext,NphiJ.*ext);
#        [HLR,HLTh,HLPhi] = HiField(sphr,sphr.epi,1,l,HLR,HLTh,HLPhi,H0r,H0th,H0phi,d,c,MrJ.*(~ext),MthJ.*(~ext),MphiJ.*(~ext),NrJ.*(~ext),NthJ.*(~ext),NphiJ.*(~ext));
#        [HSR,HSTh,HSPhi] = HiField(sphr,1,1,l,HSR,HSTh,HSPhi,H0r,H0th,H0phi,-a,-b,MrH,MthH,MphiH,NrH,NthH,NphiH);
        if (saveEachL):
            Ex,Ey,Ez=mySph2cart(multiply(EiR,ext) + ESR + ELR,multiply(EiTh,ext) + ESTh + ELTh,multiply(EiPhi,ext) + ESPhi + ELPhi,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:94
            saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_PW_l=%d_m=1',l),len_)
    
    Ex,Ey,Ez=mySph2cart(ESR + multiply(ELR,(logical_not(ext))) - multiply(EiR,(logical_not(ext))),ESTh + multiply(ELTh,(logical_not(ext))) - multiply(EiTh,(logical_not(ext))),ESPhi + multiply(ELPhi,(logical_not(ext))) - multiply(EiPhi,(logical_not(ext))),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/MiePlanewaveSolution2D.m:98
    
    # [Ex,Ey,Ez] = mySph2cart( EiR  , EiTh , EiPhi ,th,phi);
    
    #Ex =  resR;
     #Ey =  resTh;
     #Ez =  resPhi;
    if (toSave):
        saveFieldData(sphr,Ex,Ey,Ez,strcat('MIEPW',normal2plane),1,dValue)
    else:
        displayFields2D(real(Ex),real(Ey),real(Ez),X,Y,maxN,maxL,0,2,0.0,'',normal2plane)
        #  displayFields( real(E0x) , real(E0y) , real(E0z) ,X,Y,Z, maxN,maxL,1,1,2,0.1,'');
    
    return sphr,Ex,Ey,Ez
    
if __name__ == '__main__':
    pass
    