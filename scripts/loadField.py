# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def loadField(bg_Nindx=None,sphr_Nindx=None,orientation=None,p=None,len_=None,r=None,showMore=None,*args,**kwargs):
    varargin = loadField.varargin
    nargin = loadField.nargin

    # a = 20*10^-9;
# k = 1.152*10^7;
    pow=18
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:4
    #close all;
    accN=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:6
    accL=7
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:7
    maxL=12
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:8
    maxN=35
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:9
    toPlot=copy(false)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:10
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:12
    addpath(genpath('..'))
    range_=concat([dot(- r,10 ** - 9),dot(r,10 ** - 9)])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:15
    #sphr_Nindx = 1.5;#sqrt(-8.2008+1.72626i);
    
    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:19
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:20
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:21
    #Zr = load('../poyntingComsol/Ez_z_dipole.txt');
    
    #  Xt = load('../poyntingComsol/Ex_x_dipole.txt');
#  Yt = load('../poyntingComsol/Ey_x_dipole.txt');
#  Zt = load('../poyntingComsol/Ez_x_dipole.txt');
    s=59
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:27
    if (sphr_Nindx == 1.5):
        if (bg_Nindx == 1):
            if (orientation == 'r'):
                load(sprintf('../poyntingComsol/mat/dielectric_sphere_background_1_point_dipole_a=20_rdp=10_dir=0_0_1_range_-%g_%g_grid=%d_E.mat',r,r,len_),'Ex','Ey','Ez')
                serialNum=1 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:32
            else:
                load(sprintf('../poyntingComsol/mat/dielectric_sphere_background_1_point_dipole_a=20_rdp=10_dir=0_1_0_range_-%g_%g_grid=%d_E.mat',r,r,len_),'Ex','Ey','Ez')
                serialNum=2 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:35
        else:
            if (orientation == 'r'):
                load('../poyntingComsol/mat/dielectric_sphere_point_dipole_a=20_rdp=10_dir=0_0_1_range_-23.2_23.2_grid=100_E.mat','Ex','Ey','Ez')
                serialNum=5 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:40
            else:
                load('../poyntingComsol/mat/dielectric_sphere_point_dipole_a=20_rdp=10_dir=0_1_0_range_-23.2_23.2_grid=100_E.mat','Ex','Ey','Ez')
                serialNum=6 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:43
    else:
        if (bg_Nindx == 1):
            if (orientation == 'r'):
                load('../poyntingComsol/mat/plasmonic_sphere_background_1_point_dipole_a=20_rdp=10_dir=0_0_1_range_-23.2_23.2_grid=100_E.mat','Ex','Ey','Ez')
                serialNum=3 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:50
            else:
                load('../poyntingComsol/mat/plasmonic_sphere_background_1_point_dipole_a=20_rdp=10_dir=0_1_0_range_-23.2_23.2_grid=100_E.mat','Ex','Ey','Ez')
                serialNum=4 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:53
        else:
            if (orientation == 'r'):
                load('../poyntingComsol/mat/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_range_-23.2_23.2_grid=100_E.mat','Ex','Ey','Ez')
                serialNum=7 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:58
            else:
                load('../poyntingComsol/mat/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_range_-23.2_23.2_grid=100_E.mat','Ex','Ey','Ez')
                serialNum=8 + dot(accN,100) + dot(accL,10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:61
    
    # just a dipole (no sphere)
#    Xt = load(sprintf('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100_Ex_#s.txt',mode));
#    Yt = load(sprintf('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100_Ey_#s.txt',mode));
#    Zt = load(sprintf('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_0_1_grid=100_Ez_#s.txt',mode));
# 
# #  Xt = load(sprintf('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100_Ex_#s.txt',mode));
# #  Yt = load(sprintf('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100_Ey_#s.txt',mode));
# #  Zt = load(sprintf('../poyntingComsol/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100/sphere_point_dipole_a=20_rdp=10_dir=0_1_0_grid=100_Ez_#s.txt',mode));
# 
# Ex = reshape(Xt(:,4),len,len,len);
# Ey = reshape(Yt(:,4),len,len,len);
# Ez = reshape(Zt(:,4),len,len,len);
# #  x = reshape(Xt(:,1),len,len,len);
# #  y = reshape(Xt(:,2),len,len,len);
# #  z = reshape(Xt(:,3),len,len,len);
# s = 58;
# Ex =zeros(s,s,s);
# Ey =zeros(s,s,s);
# Ez =zeros(s,s,s);
# for q = 22:79
#     Ex(:,:,q-21) = transpose(Ex(22:79,22:79,q));
#     Ey(:,:,q-21) = transpose(Ey(22:79,22:79,q));
#     Ez(:,:,q-21) = transpose(Ez(22:79,22:79,q));
# end
#  Ex = Ex(11:40,11:40,11:40);
#  Ey = Ey(11:40,11:40,11:40);
#  Ez = Ez(11:40,11:40,11:40);
#the coordinates are transposed
    len_=copy(s)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:94
    x=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:95
    y=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:96
    z=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:97
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:98
    #dispx = [x(floor(sphr.len/2))];
# Ex = Ex/bg_Nindx^2;
# Ey = Ey/bg_Nindx^2;
# Ez = Ez/bg_Nindx^2;
#[Ex,Ey,Ez] = myCart2sphr(Ex,Ey,Ez,X,Y,Z);
    if (toPlot):
        displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,accN,accL,m,0,0,10 ** pow,'')
        displayFields(imag(Ex),imag(Ey),imag(Ez),X,Y,Z,accN,accL,m,0,0,10 ** pow,'')
    
    #figure;
#plot(Y((len/2+3):end,len/2,len/2),Ey((len/2+3):end,len/2,len/2))
    addpath(genpath('..'))
    data=load('Palik_Au.txt')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:111
    data=epsiInterpulation(data(arange(1,30),arange(1,3)),90)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:112
    #[x,y,z] = sphere(20);
 #lambda = 1*10^-7;
    lambda_=data(arange(),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:115
    permittivity=data(arange(),2) + dot(data(arange(),3),1j)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:116
    a=dot(2,10 ** - 8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:117
    j=40
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:119
    #k = 2*pi/lambda(j);
#sphr_Nindx = sqrt(permittivity(j));
    
    k=dot(2,pi) / 563.6 / 10 ** - 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:123
    #bg_Nindx = 2.1;
    
    sphrG=saveSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:127
    #sphrG.len = 58;
    if (orientation == 'r'):
        ExNo,EyNo,EzNo=displayFieldData(sphrG,sprintf('GEN%s','PS'),range_,accN,accL,2,10 ** pow,toPlot,0,serialNum,'',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:130
    else:
        ExNo,EyNo,EzNo=displayFieldData(sphrG,sprintf('GEN%s','PS'),range_,accN,accL,2,10 ** pow,toPlot,0,serialNum,'',nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:132
    
    #[ExNo,EyNo,EzNo] = adjustField(sphrG,ExGEN1,EyGEN1,EzGEN1,range,orientation,false);
    
    ExGEN,EyGEN,EzGEN,Lx,Ly,Lz,G0x,G0y,G0z=adjustField(sphrG,ExNo,EyNo,EzNo,range_,orientation,true,nargout=9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:137
    tmp=linspace(range_(1),range_(2),len_).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:139
    tmp2=dot(sqrt(2),tmp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:140
    tmpC=linspace(range_(1),range_(2),len_).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:141
    tmp2C=dot(sqrt(2),tmpC)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:142
    figure
    
    if (sphrG.epi == 2.25):
        suptitle('Dielectric Sphere Imaginary')
    else:
        suptitle('Plasmonic Sphere Imaginary')
    
    
    subplot(1,3,1)
    if (showMore):
        plot(tmp2,imag(diag(ExGEN(arange(),arange(),p))),'b',tmp2C,imag(diag(Ex(arange(),arange(),p))),'r--',tmp2,imag(diag(ExNo(arange(),arange(),p))),'c-.',tmp2,imag(diag(Lx(arange(),arange(),p))),'g-.',tmp2,imag(diag(G0x(arange(),arange(),p))),'m-.','LineWidth',2)
    else:
        vg=imag(diag(ExGEN(arange(),arange(),p)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:156
        plot(tmp2,vg,'b',tmp2C,imag(diag(Ex(arange(),arange(),p))),'r--')
    
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('X direction')
    if (showMore):
        legend('GENOME','Comsol','Sum','Lmode','G0')
    else:
        legend('GENOME','Comsol')
    
    subplot(1,3,2)
    if (showMore):
        plot(tmp2,imag(diag(EyGEN(arange(),arange(),p))),'b',tmp2C,imag(diag(Ey(arange(),arange(),p))),'r--',tmp2,imag(diag(EyNo(arange(),arange(),p))),'c-.',tmp2,imag(diag(Ly(arange(),arange(),p))),'g-.',tmp2,imag(diag(G0y(arange(),arange(),p))),'m-.','LineWidth',2)
        legend('GENOME','Comsol','Sum','Lmode','G0')
    else:
        vg=imag(diag(EyGEN(arange(),arange(),p)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:176
        #vg(30) = mean(vg);
        plot(tmp2,vg,'b',tmp2C,imag(diag(Ey(arange(),arange(),p))),'r--')
        legend('GENOME','Comsol')
    
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    #title('Y direction');
    
    subplot(1,3,3)
    if (showMore):
        plot(tmp2,imag(diag(EzGEN(arange(),arange(),p))),'b',tmp2C,imag(diag(Ez(arange(),arange(),p))),'r--',tmp2,imag(diag(EzNo(arange(),arange(),p))),'c-.',tmp2,imag(diag(Lz(arange(),arange(),p))),'g-.',tmp2,imag(diag(G0z(arange(),arange(),p))),'m-.','LineWidth',2)
        legend('GENOME','Comsol','Sum','Lmode','G0')
    else:
        vg=imag(diag(EzGEN(arange(),arange(),p)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:194
        #vg(30) = sqrt(mean(vg));
        plot(tmp2,vg,'b',tmp2C,imag(diag(Ez(arange(),arange(),p))),'r--')
        legend('GENOME','Comsol')
    
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Z direction')
    figure
    #set(gca,'fontsize',24);
    if (sphrG.epi == 2.25):
        suptitle('Dielectric Sphere Real')
    else:
        suptitle('Plasmonic Sphere Real')
    
    subplot(1,3,1)
    pp=- 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:213
    if (showMore):
        plot(tmp2,real(diag(ExGEN(arange(),arange(),p))),'b',tmp2C,real(diag(Ex(arange(),arange(),p))),'r--',tmp2,real(diag(ExNo(arange(),arange(),p))),'c-.',tmp2,real(diag(Lx(arange(),arange(),p))),'g-.',tmp2,real(diag(G0x(arange(),arange(),p))),'m-.','LineWidth',2)
        legend('GENOME','Comsol','Sum','Lmode','G0')
    else:
        plot(tmp2,real(diag(ExGEN(arange(),arange(),p + pp))),'b',tmp2C,real(diag(Ex(arange(),arange(),p))),'r--')
        legend('GENOME','Comsol')
    
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('X direction')
    subplot(1,3,2)
    if (showMore):
        plot(tmp2,real(diag(EyGEN(arange(),arange(),p))),'b',tmp2C,real(diag(Ey(arange(),arange(),p))),'r--',tmp2,real(diag(EyNo(arange(),arange(),p))),'c-.',tmp2,real(diag(Ly(arange(),arange(),p))),'g-.',tmp2,real(diag(G0y(arange(),arange(),p))),'m-.','LineWidth',2)
        legend('GENOME','Comsol','Sum','Lmode','G0')
    else:
        plot(tmp2,real(diag(EyGEN(arange(),arange(),p + pp))),'b',tmp2C,real(diag(Ey(arange(),arange(),p))),'r--')
        legend('GENOME','Comsol')
    
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Y direction')
    subplot(1,3,3)
    if (showMore):
        plot(tmp2,real(diag(EzGEN(arange(),arange(),p))),'b',tmp2C,real(diag(Ez(arange(),arange(),p))),'r--',tmp2,real(diag(EzNo(arange(),arange(),p))),'c-.',tmp2,real(diag(Lz(arange(),arange(),p))),'g-.',tmp2,real(diag(G0z(arange(),arange(),p))),'m-.','LineWidth',2)
        legend('GENOME','Comsol','Sum','Lmode','G0')
    else:
        plot(tmp2,real(diag(EzGEN(arange(),arange(),p + pp))),'b',tmp2C,real(diag(Ez(arange(),arange(),p))),'r--')
        legend('GENOME','Comsol')
    
    xlabel('x(nm)','fontsize',16)
    ylabel('field','fontsize',16)
    set(gca,'fontsize',16)
    title('Z direction')
    ExGEN[isnan(Ex)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:259
    EyGEN[isnan(Ey)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:260
    EzGEN[isnan(Ez)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:261
    Ex[isnan(Ex)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:262
    Ey[isnan(Ey)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:263
    Ez[isnan(Ez)]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:264
    #  ExGEN = -real(ExGEN) + 1i*imag(ExGEN);
#   EyGEN = -real(EyGEN) + 1i*imag(EyGEN);
#    EzGEN = -real(EzGEN) + 1i*imag(EzGEN);
    
    diffX=(Ex - ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:270
    diffY=(Ey - EyGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:271
    diffZ=(Ez - EzGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:272
    x=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:274
    y=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:275
    z=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:276
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:277
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:278
    
    ext=r < dot(a,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:280
    
    ins=r >= dot(a,1.05)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:281
    sum(sum(sum(logical_not(ins))))
    errX=abs(diffX) / abs(ExGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:283
    errY=abs(diffY) / abs(EyGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:284
    errZ=abs(diffZ) / abs(EzGEN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:285
    #        errX = sqrt(diffX.^2 ./ ExGEN.^2);
#      errY = sqrt(diffY.^2 ./ EyGEN.^2);
#      errZ = sqrt(diffZ.^2 ./ EzGEN.^2);
 #   displayFields( errX , errY , errZ ,X,Y,Z, accN,accL,m,0,0, 1,'');
 #   displayFields( abs(diffX) , abs(diffY) , abs(diffZ) ,X,Y,Z, accN,accL,m,0,0, 10^pow,'');
    
    #insd = r<1-h;
    pointsNumX=sum(sum(sum(abs(multiply(multiply(ExGEN,(ext)),ins)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:293
    pointsNumY=sum(sum(sum(abs(multiply(multiply(EyGEN,(ext)),ins)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:294
    pointsNumZ=sum(sum(sum(abs(multiply(multiply(EzGEN,(ext)),ins)) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/loadField.m:295
    sprintf('relative error')
    sqrt(sum(sum(sum(abs(multiply(multiply(diffX,(ext)),ins)) ** 2))) / pointsNumX)
    sqrt(sum(sum(sum(abs(multiply(multiply(diffY,(ext)),ins)) ** 2))) / pointsNumY)
    sqrt(sum(sum(sum(abs(multiply(multiply(diffZ,(ext)),ins)) ** 2))) / pointsNumZ)
    return errX,errY,errZ
    
if __name__ == '__main__':
    pass
    