# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFields1D(Fx1=None,Fy1=None,Fz1=None,Fx2=None,Fy2=None,Fz2=None,X1=None,name=None,a=None,p=None,lgnd=None,*args,**kwargs):
    varargin = displayFields1D.varargin
    nargin = displayFields1D.nargin

    fontSize=16
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/displayFields1D.m:2
    h=figure('units','normalized','outerposition',concat([0,0,1,0.5]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/displayFields1D.m:4
    movegui('north')
    
    #set(gca,'fontsize',24);
# if(sphrG.epi == 2.25)
#     suptitle('Dielectric Sphere Imaginary')
# else
#      suptitle('Plasmonic Sphere Imaginary')
# end
    
    subplot(1,3,1)
    plot(X1,imag(diag(Fx1(arange(),arange(),p))),'b',X1,imag(diag(Fx2(arange(),arange(),p))),'r--')
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('X direction')
    legend(lgnd)
    subplot(1,3,2)
    plot(X1,imag(diag(Fy1(arange(),arange(),p))),'b',X1,imag(diag(Fy2(arange(),arange(),p))),'r--')
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Y direction')
    if (logical_not(isempty(lgnd))):
        legend(lgnd)
    
    subplot(1,3,3)
    plot(X1,imag(diag(Fz1(arange(),arange(),p))),'b',X1,imag(diag(Fz2(arange(),arange(),p))),'r--')
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Z direction')
    if (logical_not(isempty(lgnd))):
        legend(lgnd)
    
    movegui('south')
    h=figure('units','normalized','outerposition',concat([0,0,1,0.5]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/displayFields1D.m:43
    #set(gca,'fontsize',24);
# if(sphrG.epi == 2.25)
#     suptitle('Dielectric Sphere Real')
# else
#      suptitle('Plasmonic Sphere Real')
# end
    subplot(1,3,1)
    plot(X1,real(diag(Fx1(arange(),arange(),p))),'b',X1,real(diag(Fx2(arange(),arange(),p))),'r--')
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('X direction')
    if (logical_not(isempty(lgnd))):
        legend(lgnd)
    
    subplot(1,3,2)
    plot(X1,real(diag(Fy1(arange(),arange(),p))),'b',X1,real(diag(Fy2(arange(),arange(),p))),'r--')
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Y direction')
    if (logical_not(isempty(lgnd))):
        legend(lgnd)
    
    subplot(1,3,3)
    plot(X1,real(diag(Fz1(arange(),arange(),p))),'b',X1,real(diag(Fz2(arange(),arange(),p))),'r--')
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Z direction')
    #legend('GENOME','Comsol','Sum', 'Lmode','G0');
    if (logical_not(isempty(lgnd))):
        legend(lgnd)
    
    if (length(name) > 0):
        #saveas(h,sprintf('./figures/sliceFx2Real_#s_n#dl#dm#d.jpeg',name,n,l,m));
    #saveas(h,sprintf('./figures/sliceFx2Real_#s_n#dl#dm#d.fig',name,n,l,m));
        pass
    
    return
    
if __name__ == '__main__':
    pass
    