# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFields2D1(F1=None,X1=None,X2=None,n=None,l=None,m=None,level=None,limit=None,name=None,normal2plane=None,a=None,k=None,rD=None,*args,**kwargs):
    varargin = displayFields2D1.varargin
    nargin = displayFields2D1.nargin

    fontSize=16
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:2
    #if limit
#    axval = limit;
#end
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:6
    if 1 == level:
        movegui('north')
    else:
        if 2 == level:
            movegui('center')
        else:
            if 3 == level:
                movegui('south')
    
    if (max(max(max(abs(F1))))):
        grid('on')
        cmap=jet(64)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:20
        cmap[64,arange()]=concat([1,1,1])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:21
        colormap(cmap)
        pcolor(X1,X2,F1)
        colorbar()
        axis('equal')
        pbaspect(concat([1,1,1]))
        shading('interp')
        if length(limit) > 1:
            caxis(limit)
        title(sprintf('Purcell n=1-%d, l=1-%d,  a*k = %g',n,l,dot(a,k)),'fontsize',18)
        if (normal2plane == 'Z'):
            xlabel('X','fontsize',fontSize)
            ylabel('Y','fontsize',fontSize)
        else:
            if (normal2plane == 'Y'):
                xlabel('Z','fontsize',fontSize)
                ylabel('X','fontsize',fontSize)
            else:
                xlabel('Y','fontsize',fontSize)
                ylabel('Z','fontsize',fontSize)
        set(gca,'fontsize',fontSize)
        t=linspace(0,dot(2,pi),100)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:46
        x,y,z=sph2cart(rD(3),pi / 2 - rD(2),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:48
        hold('on')
        plot(dot(a,cos(t)),dot(a,sin(t)),'k','LineWidth',3)
        hold('off')
        h2=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D1.m:52
        plot(X1(length(X1) / 2,arange()),F1(length(F1) / 2,arange()))
        if (length(name) > 0):
            if (normal2plane == 'Z'):
                saveas(h2,sprintf('./figures/crossXY_%s_n%dl%dm%d.fig',name,n,l,m))
                saveas(h,sprintf('./figures/sliceXY_%s_n%dl%dm%d.fig',name,n,l,m))
            else:
                if (normal2plane == 'Y'):
                    saveas(h2,sprintf('./figures/crossXZ_%s_n%dl%dm%d.fig',name,n,l,m))
                    saveas(h,sprintf('./figures/sliceXZ_%s_n%dl%dm%d.fig',name,n,l,m))
                else:
                    saveas(h2,sprintf('./figures/crossYZ_%s_n%dl%dm%d.fig',name,n,l,m))
                    saveas(h,sprintf('./figures/sliceYZ_%s_n%dl%dm%d.fig',name,n,l,m))
    
    return
    
if __name__ == '__main__':
    pass
    