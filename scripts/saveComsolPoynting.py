# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveComsolPoynting(len_=None,len2=None,range_=None,orientation=None,name=None,*args,**kwargs):
    varargin = saveComsolPoynting.varargin
    nargin = saveComsolPoynting.nargin

    addpath(genpath('..'))
    mode='Re'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:3
    ExRe,EyRe,EzRe=ComsolLoad(sprintf('%s_E',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:4
    HxRe,HyRe,HzRe=ComsolLoad(sprintf('%s_H',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:5
    mode='Im'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:6
    ExIm,EyIm,EzIm=ComsolLoad(sprintf('%s_E',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:7
    HxIm,HyIm,HzIm=ComsolLoad(sprintf('%s_H',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:8
    x=linspace(- range_,range_,len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:11
    y=linspace(- range_,range_,len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:12
    z=linspace(- range_,range_,len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:13
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:14
    ErRe,EthRe,EphiRe=myCart2sphr(ExRe,EyRe,EzRe,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:16
    ErIm,EthIm,EphiIm=myCart2sphr(ExIm,EyIm,EzIm,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:17
    HrRe,HthRe,HphiRe=myCart2sphr(HxRe,HyRe,HzRe,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:18
    HrIm,HthIm,HphiIm=myCart2sphr(HxIm,HyIm,HzIm,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:19
    # n=3;
# l=3
# m=1;
# displayFields( ErRe,EthRe,EphiRe ,X,Y,Z, n,l,m,0,0, 10^16,'');
# displayFields( ErIm,EthIm,EphiIm ,X,Y,Z, n,l,m,0,0, 10^16,'');
# displayFields( HrRe,HthRe,HphiRe ,X,Y,Z, n,l,m,0,0, 10^13,'');
# displayFields( HrIm,HthIm,HphiIm ,X,Y,Z, n,l,m,0,0, 10^13,'');
    
    poynting=dot(0.5,(multiply(EthRe,HphiRe) + multiply(EthIm,HphiIm) - multiply(EphiRe,HthRe) - multiply(EphiIm,HthIm)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveComsolPoynting.m:28
    save(sprintf('data/comsol/poynting_len=%d_%s.mat',len2,orientation),'poynting')
    return poynting
    
if __name__ == '__main__':
    pass
    