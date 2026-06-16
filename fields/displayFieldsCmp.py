# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFieldsCmp(F1=None,F2=None,F3=None,F4=None,F5=None,F6=None,X=None,Y=None,Z=None,n=None,l=None,m=None,disp=None,level=None,limit=None,name=None,*args,**kwargs):
    varargin = displayFieldsCmp.varargin
    nargin = displayFieldsCmp.nargin

    fontSize=14
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldsCmp.m:2
    if limit:
        axval=copy(limit)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldsCmp.m:4
    
    h=figure('units','normalized','outerposition',concat([0,0,1,0.5]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldsCmp.m:6
    if 1 == level:
        movegui('north')
    else:
        if 2 == level:
            movegui('center')
        else:
            if 3 == level:
                movegui('south')
    
    if (max(max(max(abs(F1))))):
        subplot(2,3,1)
        grid('on')
        colormap('jet')
        slice(X,Y,Z,F1,disp,disp,disp)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval,axval]))
        title('Ex','fontsize',18)
        xlabel('X','fontsize',fontSize)
        ylabel('Y','fontsize',fontSize)
        zlabel('Z','fontsize',fontSize)
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    if (max(max(max(abs(F2))))):
        #h=figure;
        subplot(2,3,2)
        grid('on')
        colormap('jet')
        slice(X,Y,Z,F2,disp,disp,disp)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval,axval]))
        title('Ey','fontsize',fontSize)
        xlabel('X','fontsize',fontSize)
        ylabel('Y','fontsize',fontSize)
        zlabel('Z','fontsize',fontSize)
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceEyReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceEyReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    if (max(max(max(abs(F3))))):
        #h=figure();
        subplot(2,3,3)
        grid('on')
        colormap('jet')
        slice(X,Y,Z,F3,disp,disp,disp)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval,axval]))
        title('Ez','fontsize',fontSize)
        xlabel('X','fontsize',fontSize)
        ylabel('Y','fontsize',fontSize)
        zlabel('Z','fontsize',fontSize)
        if (max(max(max(abs(F4))))):
            subplot(2,3,4)
            grid('on')
            colormap('jet')
            slice(X,Y,Z,F4,disp,disp,disp)
            colorbar()
            shading('interp')
            if limit:
                caxis(concat([- axval,axval]))
            #    title('Ex','fontsize',18);
            xlabel('X','fontsize',fontSize)
            ylabel('Y','fontsize',fontSize)
            zlabel('Z','fontsize',fontSize)
            if (length(name) > 0):
                #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.fig',name,n,l,m));
                pass
        if (max(max(max(abs(F5))))):
            #h=figure;
            subplot(2,3,5)
            grid('on')
            colormap('jet')
            slice(X,Y,Z,F5,disp,disp,disp)
            colorbar()
            shading('interp')
            if limit:
                caxis(concat([- axval,axval]))
            #   title('Ey','fontsize',fontSize);
            xlabel('X','fontsize',fontSize)
            ylabel('Y','fontsize',fontSize)
            zlabel('Z','fontsize',fontSize)
            if (length(name) > 0):
                #saveas(h,sprintf('./figures/sliceEyReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceEyReal_#s_n#dl#dm#d.fig',name,n,l,m));
                pass
        if (max(max(max(abs(F6))))):
            #h=figure();
            subplot(2,3,6)
            grid('on')
            colormap('jet')
            slice(X,Y,Z,F6,disp,disp,disp)
            colorbar()
            shading('interp')
            if limit:
                caxis(concat([- axval,axval]))
            #title('Ez','fontsize',fontSize);
            xlabel('X','fontsize',fontSize)
            ylabel('Y','fontsize',fontSize)
            zlabel('Z','fontsize',fontSize)
        if (length(name) > 0):
            saveas(h,sprintf('./figures/sliceReal_%s_n%dl%dm%d.jpeg',name,n,l,m))
            saveas(h,sprintf('./figures/sliceReal_%s_n%dl%dm%d.fig',name,n,l,m))
    