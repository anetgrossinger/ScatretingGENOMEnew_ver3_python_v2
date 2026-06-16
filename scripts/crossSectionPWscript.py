# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def crossSectionPWscript(Nindx_bg=None,lmin=None,lmax=None,*args,**kwargs):
    varargin = crossSectionPWscript.varargin
    nargin = crossSectionPWscript.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:2
    ordersN=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:3
    addpath(genpath('..'))
    data=load('data/palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:5
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:6
    res=zeros(length(data),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:7
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:10
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:11
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:12
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:14
    #Nindx_bg = 2.1;
    
    for j in arange(1,length(data)).reshape(-1):
        k=dot(2,pi) / lambda_(j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:19
        Nindx=sqrt(permittivity(j))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:20
        sphr=saveSphr(maxL,ordersN,a,k,Nindx,Nindx_bg,len_,'MIEPW')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:21
        res[j]=crossSectionPW(sphr,lmin,lmax)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:23
    
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:26
    plot(lambda_(arange(1,90)),res(arange(1,90)) / 10 ** - 15 / 8.4)
    set(gca,'fontsize',18)
    name='CrossSectionMie'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:30
    fileName=sprintf('purcell/data/%s_minL=%g_maxL=%g_a%g_bgEps%g.mat',name,lmin,lmax,a,sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/crossSectionPWscript.m:31
    #crossSection = res(1:90);
#save(fileName,'lambda','crossSection');
#title('Mie Cross section','fontsize',18);
#title('Mie Cross section','fontsize',18);
    return res
    
if __name__ == '__main__':
    pass
    
    #[sphr1, Ex, Ey,Ez] = MiePlanewaveSolution2D(maxLMie,ordersN,a,k,true,len,1.5,false,normal2plane,dValue);
#[sphr2, resR, resTh,resPhi ] = checkGENOME2D(maxLGenome,n,ordersN,a,k,true,len,1.5,false,false,normal2plane,dValue);