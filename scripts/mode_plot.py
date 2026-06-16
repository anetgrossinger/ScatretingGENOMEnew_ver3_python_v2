# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def mode_plot(Nindx_bg=None,*args,**kwargs):
    varargin = mode_plot.varargin
    nargin = mode_plot.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:2
    ordersN=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:3
    # l = 1;
# n =  1;
    mode='M'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:6
    addpath(genpath('..'))
    data=load('palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:9
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:10
    addpath(genpath('..'))
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:14
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:15
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:16
    steps=600
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:17
    #greenIm = zeros(steps,1);
    rD=concat([dot(0.5,a),pi / 4 + 0.1,(pi - 0.9)])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:19
    dD=concat([0,1.4,0.0]) / sqrt(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:20
    range_=dot(2,a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:21
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:23
    #rD = [3*a;pi/4;pi];
    r=linspace(dot(0.02,a),dot(6,a),steps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:25
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:26
    k=dot(2,pi) / lambda_(j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:27
    Nindx=sqrt(permittivity(j))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:28
    #rD = [r(q);pi/4;pi-0.1];
    sphr=loadSphr(maxL,ordersN,a,k,Nindx,Nindx_bg,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:30
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:31
    #tic
# xnl = sphr.Xnl_TM(l,n);
    sphr.len = copy(80)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:34
    #rho = xnl/sphr.a.* r.*(~ext) + sqrt(sphr.ep)*r*sphr.k.*ext;
#coeff = 1/(xnl/sphr.a/sqrt(sphr.ep))*(~ext) + 1/sphr.k*ext;
#cd('../GENOMEcalc');
#greenIm = imag(-Fnl(r,sphr,n,l,'M',ext));
    rIntegration=linspace(1,10,100)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:39
    resPE=zeros(100,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:40
    rIndx=80
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:41
    rIntegration(rIndx)
    resPM=zeros(100,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:43
    #for rIndx = 1:100
   # rIndx =1;
    PrE,PthE,PphiE=Poynting_vector_sum1(sphr,dD,rD,'E',dot(dot(lambda_(j),rIntegration(rIndx)),0.993),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:46
    
    #  rIndx =2;
#     [PrE,PthE,PphiE] = Poynting_vector_sum(sphr,dD,rD,'E',a*1.005);
#     [PrM,PthE,PphiE] = Poynting_vector_sum(sphr,dD,rD,'E',a*0.995);
    
    #   resPE(rIndx) = PrE
#end
#for rIndx = 1:100
    PrM,PthM,PphiM=Poynting_vector_sum1(sphr,dD,rD,'M',dot(lambda_(j),rIntegration(rIndx)),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/mode_plot.m:55
    
    
    #end
#PrE
#PrM
 #figure;
 #plot(rIntegration,resPE);
# figure;
# plot(rIntegration,resPM);
    
    #cd('../purcell')
#toc
#PrE
#PrM
#figure;
#cftool(r(r>sphr.a),real(PrE(r>sphr.a)))
 #plot(r,real(PrE),'r');
#   hold on
#   plot(r(r>sphr.a),1.7*10^-31./r(r>sphr.a).^2,'g');
#   hold off
#figure;
#plot(r,real(PrM));
#   hold on
#   plot(r(r>sphr.a),1.7*10^-25./r(r>sphr.a).^2,'g');
#   hold off
    
    #hold on
#figure;
#plot(r,PrM,'r');
# hold on
# plot(r,imag(PrM),'g');
# hold off
#name = sprintf('GreenImag#s',orientation);
#fileName = sprintf('data/#s_maxN=#g_maxL=#g_a#g_bgEps#g.mat',name,n,l,a,sphrG.ep);
    
    #save(fileName,'r','greenIm');
    
    return PrE,PrM
    
if __name__ == '__main__':
    pass
    