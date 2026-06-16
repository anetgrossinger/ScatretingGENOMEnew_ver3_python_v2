# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFields2D(F1=None,F2=None,F3=None,X1=None,X2=None,n=None,l=None,m=None,level=None,limit=None,name=None,normal2plane=None,a=None,*args,**kwargs):
    varargin = displayFields2D.varargin
    nargin = displayFields2D.nargin

    fontSize=16
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D.m:2
    if limit:
        axval=copy(limit)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D.m:4
    
    h=figure('units','normalized','outerposition',concat([0,0,1,0.5]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D.m:6
    if 1 == level:
        movegui('north')
    else:
        if 2 == level:
            movegui('center')
        else:
            if 3 == level:
                movegui('south')
    
    if (max(max(max(abs(F1))))):
        subplot(1,3,1)
        grid('on')
        colormap('jet')
        pcolor(X1,X2,F1)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval,axval]))
        title(sprintf('ExReal n=%d, l=%d',n,l),'fontsize',18)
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
        hold('on')
        t=linspace(0,dot(2,pi),100)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D.m:41
        plot(dot(a,cos(t)),dot(a,sin(t)),'k','LineWidth',2)
        hold('off')
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    if (max(max(max(abs(F2))))):
        subplot(1,3,2)
        grid('on')
        colormap('jet')
        pcolor(X1,X2,F2)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval,axval]))
        title(sprintf('EyReal n=%d, l=%d',n,l),'fontsize',18)
        if (normal2plane == 'Z'):
            xlabel('X','fontsize',fontSize)
            ylabel('Y','fontsize',fontSize)
        else:
            if (normal2plane == 'Y'):
                xlabel('X','fontsize',fontSize)
                ylabel('Z','fontsize',fontSize)
            else:
                xlabel('Y','fontsize',fontSize)
                ylabel('Z','fontsize',fontSize)
        set(gca,'fontsize',fontSize)
        hold('on')
        t=linspace(0,dot(2,pi),100)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D.m:75
        plot(dot(a,cos(t)),dot(a,sin(t)),'k','LineWidth',2)
        hold('off')
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    if (max(max(max(abs(F3))))):
        subplot(1,3,3)
        grid('on')
        colormap('jet')
        pcolor(X1,X2,F3)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval,axval]))
        title(sprintf('EzReal n=%d, l=%d',n,l),'fontsize',18)
        if (normal2plane == 'Z'):
            xlabel('X','fontsize',fontSize)
            ylabel('Y','fontsize',fontSize)
        else:
            if (normal2plane == 'Y'):
                xlabel('X','fontsize',fontSize)
                ylabel('Z','fontsize',fontSize)
            else:
                xlabel('Y','fontsize',fontSize)
                ylabel('Z','fontsize',fontSize)
        set(gca,'fontsize',fontSize)
        hold('on')
        t=linspace(0,dot(2,pi),100)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields2D.m:111
        plot(dot(a,cos(t)),dot(a,sin(t)),'k','LineWidth',2)
        hold('off')
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    return
    
if __name__ == '__main__':
    pass
    