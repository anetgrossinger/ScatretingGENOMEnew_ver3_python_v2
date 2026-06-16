# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def ploting(xdata=None,ydata=None,style=None,title1=None,xlabel1=None,ylabel1=None,fontsize=None,mode=None,*args,**kwargs):
    varargin = ploting.varargin
    nargin = ploting.nargin

    #h = figure;
#hold off
    if 1 == (mode):
        plot(xdata,ydata,style,'LineWidth',2)
    else:
        if 2 == (mode):
            semilogy(xdata,ydata,style,'LineWidth',2)
        else:
            if 3 == (mode):
                loglog(xdata,ydata,style,'LineWidth',2)
    
    title(title1,'fontsize',fontsize + 4)
    xlabel(xlabel1,'fontsize',fontsize)
    #ylabel('$\mathbf{\frac{\Sigma_x \Sigma_y \Sigma_z (Mie -  GENOME)^2}{\Sigma_x \Sigma_y \Sigma_z Mie^2}}$','Interpreter','latex','fontsize',fontsize+4);
    ylabel(ylabel1,'fontsize',fontsize)
    #yticks([min(ydata), (min(ydata)+max(ydata))/2, max(ydata)]);
    set(gca,'fontsize',fontsize)
    text(30,30,'here')
    #hold on
    return h
    
if __name__ == '__main__':
    pass
    