# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotFieldsCrossSection(len_=None,len2=None,range_=None,orientation=None,name=None,*args,**kwargs):
    varargin = plotFieldsCrossSection.varargin
    nargin = plotFieldsCrossSection.nargin

    addpath(genpath('..'))
    mode='Re'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:3
    ExRe,EyRe,EzRe=ComsolLoad(sprintf('%s_E',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:4
    HxRe,HyRe,HzRe=ComsolLoad(sprintf('%s_H',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:5
    mode='Im'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:6
    ExIm,EyIm,EzIm=ComsolLoad(sprintf('%s_E',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:7
    HxIm,HyIm,HzIm=ComsolLoad(sprintf('%s_H',name),mode,len_,len2,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:8
    x=linspace(- range_,range_,len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:11
    y=linspace(- range_,range_,len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:12
    z=linspace(- range_,range_,len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:13
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:14
    ErRe,EthRe,EphiRe=myCart2sphr(ExRe,EyRe,EzRe,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:16
    ErIm,EthIm,EphiIm=myCart2sphr(ExIm,EyIm,EzIm,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:17
    HrRe,HthRe,HphiRe=myCart2sphr(HxRe,HyRe,HzRe,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:18
    HrIm,HthIm,HphiIm=myCart2sphr(HxIm,HyIm,HzIm,X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:19
    figure
    fontsize=18
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:22
    st=len2 / 2 + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:23
    tmp1=dot(Y(arange(st,end()),len2 / 2,len2 / 2),10 ** 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:24
    nd=copy(len2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotFieldsCrossSection.m:25
    subplot(1,2,1)
    plot(tmp1,EthRe(arange(st,nd),len2 / 2,len2 / 2),'r',tmp1,EthIm(arange(st,nd),len2 / 2,len2 / 2),'g',concat([20,20]),concat([min(EthIm(arange(st,end()),len2 / 2,len2 / 2)),max(EthIm(arange(st,end()),len2 / 2,len2 / 2))]),'--k')
    title('Electric Field Theta direction','fontsize',fontsize + 4)
    xlabel('r [nm]','fontsize',fontsize)
    ylabel('Poynting vector','fontsize',fontsize)
    legend('Real','Imag')
    set(gca,'fontsize',fontsize)
    grid('on')
    subplot(1,2,2)
    plot(tmp1,HphiRe(arange(st,nd),len2 / 2,len2 / 2),'r',tmp1,HphiIm(arange(st,nd),len2 / 2,len2 / 2),'g',concat([20,20]),concat([min(HphiIm(arange(st,end()),len2 / 2,len2 / 2)),max(HphiIm(arange(st,end()),len2 / 2,len2 / 2))]),'--k')
    title('Magnetic Field Phi direction','fontsize',fontsize + 4)
    xlabel('r [nm]','fontsize',fontsize)
    ylabel('Poynting vector','fontsize',fontsize)
    legend('Real','Imag')
    set(gca,'fontsize',fontsize)
    grid('on')
    return
    
if __name__ == '__main__':
    pass
    