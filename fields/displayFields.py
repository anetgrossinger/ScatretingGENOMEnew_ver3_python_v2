# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFields(F1=None,F2=None,F3=None,X=None,Y=None,Z=None,n=None,l=None,m=None,disp=None,level=None,limit=None,name=None,mode=None,*args,**kwargs):
    varargin = displayFields.varargin
    nargin = displayFields.nargin

    fontSize=18
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields.m:2
    if (length(limit) > 1):
        axval=copy(limit)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields.m:4
    else:
        if limit:
            axval=concat([limit,limit,limit])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields.m:7
    
    h=figure('units','normalized','outerposition',concat([0,0,1,0.5]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields.m:10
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
        slice(X,Y,Z,F1,disp,disp,disp)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval(1),axval(1)]))
        # title(sprintf('ExReal n=#d, l=#d, m=#d',n,l,m),'fontsize',18);
        if (strcmp('Re',mode)):
            title('Ex Real','fontsize',fontSize)
        else:
            title('Ex Imag','fontsize',fontSize)
        xlabel('X','fontsize',fontSize)
        ylabel('Y','fontsize',fontSize)
        zlabel('Z','fontsize',fontSize)
        set(gca,'fontsize',fontSize)
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceExReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    if (max(max(max(abs(F2))))):
        #h=figure;
        subplot(1,3,2)
        grid('on')
        colormap('jet')
        slice(X,Y,Z,F2,disp,disp,disp)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval(2),axval(2)]))
        if (strcmp('Re',mode)):
            title('Ey Real','fontsize',fontSize)
        else:
            title('Ey Imag','fontsize',fontSize)
        #title(sprintf('EyReal n=#d, l=#d, m=#d ',n,l,m),'fontsize',fontSize);
        xlabel('X','fontsize',fontSize)
        ylabel('Y','fontsize',fontSize)
        zlabel('Z','fontsize',fontSize)
        set(gca,'fontsize',fontSize)
        if (length(name) > 0):
            #saveas(h,sprintf('./figures/sliceEyReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceEyReal_#s_n#dl#dm#d.fig',name,n,l,m));
            pass
    
    if (max(max(max(abs(F3))))):
        #h=figure();
        subplot(1,3,3)
        grid('on')
        colormap('jet')
        slice(X,Y,Z,F3,disp,disp,disp)
        colorbar()
        shading('interp')
        if limit:
            caxis(concat([- axval(3),axval(3)]))
        #title(sprintf('EzReal n=#d, l=#d, m=#d',n,l,m),'fontsize',fontSize);
        if (strcmp('Re',mode)):
            title('Ez Real','fontsize',fontSize)
        else:
            title('Ez Imag','fontsize',fontSize)
        xlabel('X','fontsize',fontSize)
        ylabel('Y','fontsize',fontSize)
        zlabel('Z','fontsize',fontSize)
        set(gca,'fontsize',fontSize)
    
    if (length(name) > 0):
        #         saveas(h,sprintf('figures/sliceReal_#s_n#dl#dm#d.jpeg',name,n,l,m));
#         saveas(h,sprintf('figures/sliceReal_#s_n#dl#dm#d.fig',name,n,l,m));
        pass
    
    if exist('name','var') and logical_not(isempty(name)):
        if exist('mode','var') and logical_not(isempty(mode)):
            mainTitle=sprintf('%s (mode: %s)',name,mode)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields.m:103
        else:
            mainTitle=copy(name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFields.m:105
        sgtitle(mainTitle,'FontSize',fontSize + 2)
    
    return
    
if __name__ == '__main__':
    pass
    