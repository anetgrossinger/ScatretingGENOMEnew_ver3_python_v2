# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadPoynting(indx_bg=None,*args,**kwargs):
    varargin = loadPoynting.varargin
    nargin = loadPoynting.nargin

    a=dot(20,10 ** - 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:2
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:3
    n=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:4
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:6
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:7
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:8
    addpath(genpath('..'))
    Zr=load('../poyntingComsol/Sz_z_dipole.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:12
    Xt=load('../poyntingComsol/Sx_x_dipole.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:14
    Yt=load('../poyntingComsol/Sy_x_dipole.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:15
    Zt=load('../poyntingComsol/Sz_x_dipole.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:16
    name='poyntingT'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:18
    eps=indx_bg ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:19
    fileName=sprintf('data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:20
    load(fileName,'r','poynting')
    figure()
    plot(r,poynting)
    hold('on')
    plot(dot(Zt(arange(1,100),1),10 ** - 6),Zt(arange(1,100),2),'r')
    xlabel('r','fontsize',16)
    ylabel('poynting','fontsize',16)
    set(gca,'fontsize',16)
    title(sprintf('Poynting for tangentially oriented dipole'))
    legend('GENOME','Comsol')
    hold('off')
    figure
    name='poyntingR'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:35
    eps=indx_bg ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:36
    fileName=sprintf('data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPoynting.m:37
    load(fileName,'r','poynting')
    plot(r,poynting)
    set(gca,'fontsize',16)
    title(sprintf('Poynting for radially oriented dipole'))
    hold('on')
    plot(dot(Zr(arange(20,100),1),10 ** - 6),Zr(arange(20,100),2),'r')
    xlabel('r','fontsize',16)
    ylabel('poynting','fontsize',16)
    set(gca,'fontsize',16)
    legend('GENOME','Comsol')
    hold('off')
    #legend('T polarization','R polarization');
#hold off
    
    return
    
if __name__ == '__main__':
    pass
    