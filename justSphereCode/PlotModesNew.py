# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def PlotModesNew(Nindx_bg=None,radius=None,*args,**kwargs):
    varargin = PlotModesNew.varargin
    nargin = PlotModesNew.nargin

    maxL=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:2
    maxN=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:3
    # close all
# 
# data = load('../data/palik_Au.txt');
# data = epsiInterpulation(data(1:30,1:3),90);
    
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=0.633
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:11
    # permittivity = data(:,2) + data(:,3)*1i;
# a = 2*10^-8;
#rD = [3*a;pi/4;pi];
    len_=100
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:15
    # q = 0.633;
    k=dot(2,pi) / lambda_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:17
    sphr_Nindx=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:18
    sphrs=cell(length(Nindx_bg),length(radius))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:19
    ka=multiply(k,radius)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:20
    interp_level=16
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:21
    ka_intrp=interp(ka,interp_level)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:22
    ordersL=arange(1,maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:23
    ordersN=arange(1,maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:24
    valuesTE=zeros(length(radius),maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:25
    valuesTM=zeros(length(radius),maxN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:26
    valuesTEl=zeros(length(radius),maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:27
    valuesTMl=zeros(length(radius),maxL)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:28
    l=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:29
    n=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:30
    p=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:31
    for q in arange(1,15).reshape(-1):
        for aindx in arange(1,length(radius)).reshape(-1):
            a=radius(aindx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:34
            sphrs[p,aindx]=loadSphr(maxL,maxN,a,k,sphr_Nindx,Nindx_bg(p),len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:35
            __,order=sort(real(sphrs[Nindx_bg(p),aindx].Xnl_TM(q,arange())),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:36
            sphrs[Nindx_bg(p),aindx].Xnl_TM[q,arange()]=sphrs[Nindx_bg(p),aindx].Xnl_TM(q,order)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:37
            __,order=sort(real(sphrs[Nindx_bg(p),aindx].Xnl_TE(q,arange())),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:38
            sphrs[Nindx_bg(p),aindx].Xnl_TE[q,arange()]=sphrs[Nindx_bg(p),aindx].Xnl_TE(q,order)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:39
    
    for aindx in arange(1,length(radius)).reshape(-1):
        for p in arange(1,length(Nindx_bg)).reshape(-1):
            valuesTE[aindx,arange()]=sphrs[p,aindx].Xnl_TE(l,arange())
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:44
            valuesTM[aindx,arange()]=sphrs[p,aindx].Xnl_TM(l,arange())
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:45
            valuesTEl[aindx,arange()]=sphrs[p,aindx].Xnl_TE(arange(),n).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:46
            valuesTMl[aindx,arange()]=sphrs[p,aindx].Xnl_TM(arange(),n).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:48
    
    # Swap valuesTM(37:end,1) and valuesTM(37:end,2)
    tmp=valuesTM(arange(37,end()),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:53
    valuesTM[arange(37,end()),1]=valuesTM(arange(37,end()),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:54
    valuesTM[arange(37,end()),2]=tmp
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:55
    # Swap valuesTM(68:end,2) and valuesTM(68:end,3)
    tmp=valuesTM(arange(68,end()),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:58
    valuesTM[arange(68,end()),2]=valuesTM(arange(68,end()),3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:59
    valuesTM[arange(68,end()),3]=tmp
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:60
    # [Rl, KA] = meshgrid(ordersL, ka);
    minY=- 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:63
    maxY=10.1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:64
    figure('Position',concat([100,100,1000,400]))
    subplot(1,2,2)
    for indx_l in arange(l,l + 2).reshape(-1):
        # [~, order] = sort(real(valuesTMl(:,indx_l)));
    # valuesTMl(:,indx_l) = valuesTMl(order,indx_l);
        epsi=(valuesTMl(arange(),indx_l) / ka.T) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:70
        # Im_eps = interp(abs(imag(epsi)),interp_level);
        x=copy(ka)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:73
        xq=copy(ka_intrp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:74
        Re_eps=interp1(x,real(epsi),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:75
        Im_eps=interp1(x,abs(imag(epsi)),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:76
        scatter(ka_intrp,Re_eps,15,Im_eps,'filled')
        hold('on')
    
    colormap('jet')
    colorbar
    ylabel('real (\epsilon^{(TM)}_{nl})','fontsize',16)
    xlabel('k a','fontsize',16)
    set(gca,'fontsize',16)
    title('(b)','FontWeight','bold')
    box('on')
    axis(concat([0,max(ka),minY,maxY]))
    hold('off')
    subplot(1,2,1)
    for indx_l in arange(l,l + 2).reshape(-1):
        # [~, order] = sort(real(valuesTEl(:,indx_l)));
    # valuesTEl(:,indx_l) = valuesTE(order,indx_l);
        epsi=(valuesTEl(arange(),indx_l) / ka.T) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:96
        x=copy(ka)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:98
        xq=copy(ka_intrp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:99
        Re_eps=interp1(x,real(epsi),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:100
        Im_eps=interp1(x,abs(imag(epsi)),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:101
        scatter(ka_intrp,Re_eps,15,Im_eps,'filled')
        hold('on')
    
    colormap('jet')
    colorbar
    ylabel('real (\epsilon^{(TE)}_{nl})','fontsize',16)
    xlabel('k a','fontsize',16)
    set(gca,'fontsize',16)
    title('(a)','FontWeight','bold')
    box('on')
    axis(concat([0,max(ka),minY,maxY]))
    # sgtitle(sprintf('fixed n = #d',n), 'FontWeight', 'bold');
    figure('Position',concat([100,100,1000,400]))
    subplot(1,2,2)
    for indx_n in arange(n,n + 2).reshape(-1):
        # [~, order] = sort(real(valuesTMl(:,indx_l)));
    # valuesTMl(:,indx_l) = valuesTMl(order,indx_l);
        epsi=(valuesTM(arange(),indx_n) / ka.T) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:122
        # Im_eps = interp(abs(imag(epsi)),interp_level);
        x=copy(ka)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:125
        xq=copy(ka_intrp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:126
        Re_eps=interp1(x,real(epsi),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:127
        Im_eps=interp1(x,abs(imag(epsi)),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:128
        scatter(ka_intrp,Re_eps,15,Im_eps,'filled')
        hold('on')
    
    colormap('jet')
    colorbar
    caxis(concat([min(Im_eps),max(Im_eps)]))
    ylabel('real (\epsilon^{(TM)}_{nl})','fontsize',16)
    xlabel('k a','fontsize',16)
    set(gca,'fontsize',16)
    title('(b)','FontWeight','bold')
    box('on')
    axis(concat([0,max(ka),minY,maxY]))
    subplot(1,2,1)
    for indx_n in arange(n,n + 2).reshape(-1):
        # [~, order] = sort(real(valuesTEl(:,indx_l)));
    # valuesTEl(:,indx_l) = valuesTE(order,indx_l);
        epsi=(valuesTE(arange(),indx_n) / ka.T) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:147
        x=copy(ka)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:148
        xq=copy(ka_intrp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:149
        Re_eps=interp1(x,real(epsi),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:150
        Im_eps=interp1(x,abs(imag(epsi)),xq,'linear')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/PlotModesNew.m:151
        scatter(ka_intrp,Re_eps,15,Im_eps,'filled')
        hold('on')
    
    colormap('jet')
    colorbar
    caxis(concat([min(Im_eps),max(Im_eps)]))
    ylabel('real (\epsilon^{(TE)}_{nl})','fontsize',16)
    xlabel('k a','fontsize',16)
    set(gca,'fontsize',16)
    title('(a)','FontWeight','bold')
    box('on')
    axis(concat([0,max(ka),minY,maxY]))
    # sgtitle(sprintf('fixed l = #d',l), 'FontWeight', 'bold')