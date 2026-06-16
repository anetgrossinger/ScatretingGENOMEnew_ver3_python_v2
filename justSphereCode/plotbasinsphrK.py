# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotbasinsphrK(order=None,r=None,polarization=None,bg_Nindx=None,Nindx=None,*args,**kwargs):
    varargin = plotbasinsphrK.varargin
    nargin = plotbasinsphrK.nargin

    # plots example attraction basins and contour selection
    
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:4
    # background properties
    sphr.ep = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:7
    
    # field properties
    sphr.k = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:10
    sphr.a = copy(r)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:10
    # cylinder properties
#sphr.epi = 1; sphr.mui = 1;
    sphr.orders = copy(order)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:14
    sphr.ep = copy(bg_Nindx ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:15
    sphr.epi = copy(Nindx ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:16
    #sphr.beta = 0.0; sphr.phi = 0;
    
    a=dot(- 0.5,bg_Nindx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:20
    b=dot(20.5,bg_Nindx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:20
    reals=linspace(a,b,50)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:21
    c=- 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:22
    d=4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:22
    imags=linspace(c,d,50)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:23
    re,im=meshgrid(reals,imags,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:25
    k=re + multiply(1j,im)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:27
    if (polarization == 'M'):
        detm=sphrdispTMk(sphr,k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:29
    else:
        detm=sphrdispTEk(sphr,k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:31
    
    # plot attraction basins
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:34
    __,chan=contourf(re,im,log10(abs(detm)),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphrK.m:35
    caxis(concat([- 2,2]))
    # adjust level curves and color map
#title(sprintf('roots T#c l = #d k*a = #g',polarization,order,k*r*bg_Nindx),'fontsize',16)
    xlabel('log(f^{(M)}) real','fontsize',16)
    ylabel('log(f^{(M)}) imaginary','fontsize',16)
    set(chan,'LevelList',arange(- 2.5,6.5,0.2))
    set(gca,'fontsize',16)
    # if(polarization == 'M')
#     saveas(h,sprintf('figures/rootsTM_l#dka#g.jpeg',order,k*r));
# else
#     saveas(h,sprintf('figures/rootsTE_l#dka#g.jpeg',order,k*r));
# end
    return
    
if __name__ == '__main__':
    pass
    