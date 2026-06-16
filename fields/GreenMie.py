# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def GreenMie(maxL=None,a=None,k=None,sourcePosition=None,sourceOrientation=None,r=None,th=None,phi=None,addition=None,EiR=None,EiTh=None,EiPhi=None,*args,**kwargs):
    varargin = GreenMie.varargin
    nargin = GreenMie.nargin

    #planeWaveTE 
#maxL = 5;
#l=1;
#m=1;
#maxN = 7; 
#range = 4;
#close all
#sourcePosition = [2;2;1];
#sourceOrientation = [1;0;-1]/sqrt(2);
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:11
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:13
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:14
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:15
    # background properties
    sphr.ep = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:18
    
    # field properties
    sphr.k = copy(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:21
    
    # sphrinder properties
    sphr.a = copy(a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:24
    #sphr.epi = Nindx^2/sphr.ep;
    
    #here we can put E0 value
#  resR = zeros(size(r));
#  resTh = zeros(size(th));
#  resPhi = zeros(size(phi));
#[posPhi,posTh,posR] = cart2sph(sourcePosition(1),sourcePosition(2),sourcePosition(3));
    posR=sourcePosition(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:33
    posTh=sourcePosition(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:34
    posPhi=sourcePosition(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:35
    #J = cart2sphvec(sourceOrientation,posPhi*180/pi,posTh*180/pi);
    
    #posTh =  pi/2 - posTh;
# Jr = J(3);
# Jth =  -J(2);
# Jphi = J(1);
    
    Jr=sourceOrientation(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:43
    Jth=sourceOrientation(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:44
    Jphi=sourceOrientation(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:45
    EiRIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:47
    EiThIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:48
    EiPhiIn=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:49
    EiROut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:51
    EiThOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:52
    EiPhiOut=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:53
    E0r=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:55
    E0th=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:56
    E0phi=ones(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:57
    coeff=zeros(maxL,maxL + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:59
    for l in arange(1,maxL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            coeff[l,m + 1]=dot(dot(min(m + 1,2),(dot(2.0,l) + 1)) / l / (l + 1) / 4.0,factorial(l - m)) / factorial(l + m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:62
    
    #ext = r>sphr.a;
    if (addition):
        s=copy(maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:68
    else:
        s=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:70
    
    for l in arange(s,maxL).reshape(-1):
        for m in arange(0,l).reshape(-1):
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:76
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:77
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:78
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(posR,posTh,posPhi,sphr,l,m,sphr.ep,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:79
            factor=dot(1j,sphr.k ** 3) / pi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:81
            SvO=dot(dot(factor,(dot(MOrJi,Jr) + dot(MOthJi,Jth) + dot(MOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:83
            TvO=dot(dot(factor,(dot(NOrJi,Jr) + dot(NOthJi,Jth) + dot(NOphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:84
            PvO=dot(dot(factor,(dot(MOrH,Jr) + dot(MOthH,Jth) + dot(MOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:85
            QvO=dot(dot(factor,(dot(NOrH,Jr) + dot(NOthH,Jth) + dot(NOphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:86
            SvE=dot(dot(factor,(dot(MErJi,Jr) + dot(MEthJi,Jth) + dot(MEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:88
            TvE=dot(dot(factor,(dot(NErJi,Jr) + dot(NEthJi,Jth) + dot(NEphiJi,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:89
            PvE=dot(dot(factor,(dot(MErH,Jr) + dot(MEthH,Jth) + dot(MEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:90
            QvE=dot(dot(factor,(dot(NErH,Jr) + dot(NEthH,Jth) + dot(NEphiH,Jphi))),coeff(l,m + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:91
            MOrJi,MOthJi,MOphiJi,MOrH,MOthH,MOphiH=MOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:93
            NErJi,NEthJi,NEphiJi,NErH,NEthH,NEphiH=NEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:94
            MErJi,MEthJi,MEphiJi,MErH,MEthH,MEphiH=MEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:96
            NOrJi,NOthJi,NOphiJi,NOrH,NOthH,NOphiH=NOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:97
            EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvO,TvO,MOrH,MOthH,MOphiH,NOrH,NOthH,NOphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:102
            EiROut,EiThOut,EiPhiOut=EiField2(l,m,EiROut,EiThOut,EiPhiOut,E0r,E0th,E0phi,SvE,TvE,MErH,MEthH,MEphiH,NErH,NEthH,NEphiH,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:103
            EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvO,QvO,MOrJi,MOthJi,MOphiJi,NOrJi,NOthJi,NOphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:105
            EiRIn,EiThIn,EiPhiIn=EiField2(l,m,EiRIn,EiThIn,EiPhiIn,E0r,E0th,E0phi,PvE,QvE,MErJi,MEthJi,MEphiJi,NErJi,NEthJi,NEphiJi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:106
    
    ext1=r > posR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:111
    EiR=EiR + (multiply(EiRIn,(logical_not(ext1))) + multiply(EiROut,ext1)) / epsi0 / c / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:112
    EiTh=EiTh + (multiply(EiThIn,(logical_not(ext1))) + multiply(EiThOut,ext1)) / epsi0 / c / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:113
    EiPhi=EiPhi + (multiply(EiPhiIn,(logical_not(ext1))) + multiply(EiPhiOut,ext1)) / epsi0 / c / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/GreenMie.m:114
    return EiR,EiTh,EiPhi
    
if __name__ == '__main__':
    pass
    