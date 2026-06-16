# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadGreenIm(indx_bg=None,*args,**kwargs):
    varargin = loadGreenIm.varargin
    nargin = loadGreenIm.nargin

    a=dot(20,10 ** - 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:2
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:3
    n=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:4
    addpath(genpath('..'))
    name='GreenImagT'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:6
    eps=indx_bg ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:7
    fileName=sprintf('purcell/data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:8
    load(fileName,'r','greenIm')
    figure()
    plot(r,greenIm)
    xlabel(a,'fontsize',16)
    ylabel('purcell','fontsize',16)
    set(gca,'fontsize',16)
    title(sprintf('Normalized green imaginary BG permettivity = %d',eps))
    hold('on')
    name='GreenImagR'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:20
    eps=indx_bg ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:21
    fileName=sprintf('data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadGreenIm.m:22
    load(fileName,'r','greenIm')
    plot(r,greenIm,'r')
    legend('T polarization','R polarization')
    hold('off')
    return
    
if __name__ == '__main__':
    pass
    