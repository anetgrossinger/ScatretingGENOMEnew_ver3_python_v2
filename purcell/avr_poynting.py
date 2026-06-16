# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def avr_poynting(Nindx_bg=None,*args,**kwargs):
    varargin = avr_poynting.varargin
    nargin = avr_poynting.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:2
    ordersN=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:3
    data=load('data/palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:4
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:5
    addpath(genpath('..'))
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:9
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:10
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:11
    steps=300
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:12
    rD=concat([dot(0.5,a),pi / 4 + 0.1,(pi - 0.9)])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:13
    dD=concat([0,1.4,0]) / sqrt(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:14
    #greenIm = zeros(steps,1);
    
    range_=dot(2,a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:17
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:18
    #rD = [3*a;pi/4;pi];
    
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:22
    k=dot(2,pi) / lambda_(j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:23
    Nindx=sqrt(permittivity(j))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:24
    #rD = [r(q);pi/4;pi-0.1];
    sphr=loadSphr(maxL,ordersN,a,k,Nindx,Nindx_bg,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:26
    #cd('../GENOMEcalc');
    PrE=poyntingIntegrationOut(sphr,rD,dD,'E')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:28
    PrM=poyntingIntegrationOut(sphr,rD,dD,'M')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/avr_poynting.m:29
    #cd('../purcell')
    return PrE,PrM
    
if __name__ == '__main__':
    pass
    