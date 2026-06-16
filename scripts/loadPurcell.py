# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadPurcell(indx_bg=None,*args,**kwargs):
    varargin = loadPurcell.varargin
    nargin = loadPurcell.nargin

    a=dot(20,10 ** - 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:2
    name='Purcell'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:3
    n=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:4
    l=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:5
    addpath(genpath('..'))
    eps=indx_bg ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:7
    fileName=sprintf('purcell/data/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:8
    load(fileName,'lambda','averagePurcell')
    figure
    plot(lambda_(arange(1,90)),averagePurcell(arange(1,90)) / max(averagePurcell(arange(1,90))),'r')
    hold('on')
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:14
    fileName=sprintf('data/new/purcell/%s_maxN=%g_maxL=%g_a%g_bgEps%g.mat',name,n,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:15
    load(fileName,'lambda','averagePurcell')
    plot(lambda_(arange(1,90)),averagePurcell(arange(1,90)) / max(averagePurcell(arange(1,90))))
    l=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:19
    name='CrossSectionMie'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:20
    fileName=sprintf('data/new/purcell/%s_minL=%g_maxL=%g_a%g_bgEps%g.mat',name,1,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:21
    load(fileName,'lambda','crossSection')
    plot(lambda_(arange(1,180)),crossSection(arange(1,180)) / max(crossSection(arange(1,180))),'g')
    l=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:25
    fileName=sprintf('data/new/purcell/%s_minL=%g_maxL=%g_a%g_bgEps%g.mat',name,2,l,a,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadPurcell.m:26
    load(fileName,'lambda','crossSection')
    plot(lambda_(arange(1,180)),crossSection(arange(1,180)) / max(crossSection(arange(1,180))),'c')
    title(sprintf('Purcell, BG permittivity = %g',eps))
    legend('maxL=1 GEN','maxL=10 GEN','maxL=1 MIE','maxL=10 MIE')
    hold('off')
    return
    
if __name__ == '__main__':
    pass
    