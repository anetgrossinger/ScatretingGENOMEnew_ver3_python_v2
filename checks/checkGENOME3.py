# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkGENOME3(l=None,m=None,a=None,k=None,mode=None,toSave=None,len_=None,maxN=None,Nindx=None,*args,**kwargs):
    varargin = checkGENOME3.varargin
    nargin = checkGENOME3.nargin

    #planeWaveTE 
#l=1;
#m=1;
#len = 50;
    range_=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:6
    #Nindx = 1.5;
#close all
    sphr,X,Y,Z,r,th,phi=constructSystem(len_,range_,a,k,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:9
    epiNL_TE,epiNL_TM=calcEpiNL(sphr,10,true,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:10
    E0=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:11
    sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:12
    #Er = E0*exp(1i*cos(th).*(r)*k).*sin(th).*cos(phi);
#Eth = E0*exp(1i*cos(th).*(r)*k).*cos(th).*cos(phi);
#Ephi = -E0*exp(1i*cos(th).*(r)*k).*sin(phi);
    
    if ('MO') == (mode):
        MrJ,MthJ,MphiJ,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:20
    else:
        if ('NE') == (mode):
            MrJ,MthJ,MphiJ,MrH,MthH,MphiH=NEField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:22
        else:
            if ('ME') == (mode):
                MrJ,MthJ,MphiJ,MrH,MthH,MphiH=MEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:24
            else:
                if ('NO') == (mode):
                    MrJ,MthJ,MphiJ,MrH,MthH,MphiH=NOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:26
    
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:30
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:31
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:32
    
    coeffAngular=sqrt(dot(multiply(dot(l,(l + 1)),pi) / (dot(2.0,l) + 1),factorial(l + m)) / factorial(l - m))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:34
    coeffTE=(sphr.epi - 1) / ((epiNL_TE / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:36
    coeffTM=(sphr.epi - 1) / ((epiNL_TM / sphr.a / sphr.k) ** 2 - sphr.epi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:37
    for n in arange(1,maxN).reshape(-1):
        # normalizationCoeffCalc(l,sphr,epiNL_TE(l,n),'E')
       # normalizationCoeffCalc(l,sphr,epiNL_TM(l,n),'M')
       # integrationTMTM(E0,l,sphr.a,sphr.k,epiNL_TM(l,n)/sphr.a)
       # intTMTMnumerically(E0,l,sphr.a,sphr.k,epiNL_TM(l,n)/sphr.a)
        if (mode(1) == 'M'):
            intTETE=dot(integrationTETE(E0,l,sphr.a,sphr.k,epiNL_TE(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,epiNL_TE(l,n),'E'))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:45
            intTMTM=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:47
        else:
            intTMTM=dot(dot(dot(integrationTMTM(E0,l,sphr.a,sphr.k,epiNL_TM(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,epiNL_TM(l,n),'M')) / epiNL_TM(l,n) ** 2,sphr.k),sphr.a ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:49
            intTETE=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:52
        if (strcmp(mode,'MO') or strcmp(mode,'NE')):
            parity=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:55
        else:
            parity=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:57
        if (m > 0):
            for m1 in arange(- m,m,(dot(2,m))).reshape(-1):
                if (mode(1) == 'M'):
                    TEr,TEth,TEphi=TEFieldNew(r,th,phi,sphr,epiNL_TE,n,l,m1,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:62
                    TMr=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:63
                    TMth=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:64
                    TMphi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:65
                else:
                    TMr,TMth,TMphi=TMFieldNew(r,th,phi,sphr,epiNL_TM,n,l,m1,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:67
                    TEr=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:68
                    TEth=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:69
                    TEphi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:70
                tmp=m1 / m
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:74
                if (mod(m,2) == parity):
                    resR=resR + dot(coeffAngular,(dot(dot(TEr,intTETE),coeffTE(l,n)) - dot(dot(dot(tmp,TMr),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:76
                    resTh=resTh + dot(coeffAngular,(dot(dot(TEth,intTETE),coeffTE(l,n)) - dot(dot(dot(tmp,TMth),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:78
                    resPhi=resPhi + dot(coeffAngular,(dot(dot(TEphi,intTETE),coeffTE(l,n)) - dot(dot(dot(tmp,TMphi),intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:80
                else:
                    resR=resR + dot(coeffAngular,(dot(dot(dot(tmp,TEr),intTETE),coeffTE(l,n)) - dot(dot(TMr,intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:83
                    resTh=resTh + dot(coeffAngular,(dot(dot(dot(tmp,TEth),intTETE),coeffTE(l,n)) - dot(dot(TMth,intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:85
                    resPhi=resPhi + dot(coeffAngular,(dot(dot(dot(tmp,TEphi),intTETE),coeffTE(l,n)) - dot(dot(TMphi,intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:87
        else:
            if (mode(1) == 'M'):
                TEr,TEth,TEphi=TEFieldNew(r,th,phi,sphr,epiNL_TE,n,l,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:93
                TMr=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:94
                TMth=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:95
                TMphi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:96
            else:
                TMr,TMth,TMphi=TMFieldNew(r,th,phi,sphr,epiNL_TM,n,l,0,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:98
                TEr=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:99
                TEth=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:100
                TEphi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:101
            resR=resR + dot(dot(2,coeffAngular),(dot(dot(TEr,intTETE),coeffTE(l,n)) - dot(dot(TMr,intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:103
            resTh=resTh + dot(dot(2,coeffAngular),(dot(dot(TEth,intTETE),coeffTE(l,n)) - dot(dot(TMth,intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:105
            resPhi=resPhi + dot(dot(2,coeffAngular),(dot(dot(TEphi,intTETE),coeffTE(l,n)) - dot(dot(TMphi,intTMTM),coeffTM(l,n))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:107
        #  end
 #end
        if 'ME' == (mode):
            resRf=MrJ - dot(1j,resR)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:114
            resThf=MthJ - dot(1j,resTh)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:115
            resPhif=MphiJ - dot(1j,resPhi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:116
        else:
            if 'MO' == (mode):
                resRf=MrJ - resR
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:118
                resThf=MthJ - resTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:119
                resPhif=MphiJ - resPhi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:120
            else:
                if 'NE' == (mode):
                    #   ext  = r>=sphr.a;
                    resRf=(MrJ + resR)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:123
                    resThf=MthJ + resTh
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:124
                    resPhif=MphiJ + resPhi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:125
                else:
                    if 'NO' == (mode):
                        #  ext  = r>=sphr.a;
                        resRf=(MrJ - dot(1j,resR))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:128
                        resThf=MthJ - dot(1j,resTh)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:129
                        resPhif=MphiJ - dot(1j,resPhi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:130
        #ext  = r>=sphr.a;
 #[Ex,Ey,Ez] = mySph2cart((MrJ+resR).*(~ext),(MthJ+resTh).*(~ext),(MphiJ+resPhi).*(~ext),th,phi);
        Ex,Ey,Ez=mySph2cart(resRf,resThf,resPhif,th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGENOME3.m:135
        # Ey = resThf; 
 #Ez = resPhif;
        if (toSave):
            saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_MieMode_%s_GENOME_n=%d_l=%d_m=%d',mode,n,l,m),len_)
        else:
            if (n == maxN):
                displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,maxN,l,m,0,2,0,mode)
        display(sprintf('Finish n=%d',n))
    
    return resR,resTh,resPhi
    
if __name__ == '__main__':
    pass
    