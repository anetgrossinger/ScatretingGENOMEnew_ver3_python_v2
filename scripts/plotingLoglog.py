# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotingLoglog(xdata=None,ydata=None,style=None,title1=None,xlabel1=None,ylabel1=None,fontsize=None,*args,**kwargs):
    varargin = plotingLoglog.varargin
    nargin = plotingLoglog.nargin

    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotingLoglog.m:2
    loglog(xdata,ydata,style)
    title(title1,'fontsize',fontsize + 4)
    xlabel(xlabel1,'fontsize',fontsize)
    ylabel(ylabel1,'fontsize',fontsize)
    set(gca,'fontsize',fontsize)
    return h
    
if __name__ == '__main__':
    pass
    