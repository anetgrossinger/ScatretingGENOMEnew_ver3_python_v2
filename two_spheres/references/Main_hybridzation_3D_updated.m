close all
% %Matlab R2016a
% %Comsol 5.4
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%      This script computes Purcell enhancement      %%%%%%%%%%
% %%%%%%%%%%%%% and FRET rate of an ellipse monomer and an ellipse %%%%%%%%%%
% %%%%%%%%%%%%%                 dimer with GENOME                  %%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% 
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%% Elements to compute %%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

% %%%%% GENERAL: MODES CALCULATION AND EXTRACTION %%%%%%%%%
% %If needs to compute the modes: 1, if already in workspace: 0
% NeedToCompute =0;
% %If needs to extract the modes field profile: 1, if already in workspace: 0
% %Extract each modes within a meshgrid defined below
% NeedToExtract = 0;
% 
% %%%% MONOMER? %%%%
% %If want to compute the monomer Green's function and plot the field and
% %field comparison with COMSOL direct simulation: 1. 
% ComputeMonomer = 0; %plottig for particule 1 (rot1)
% 
% %%%% DIMER? %%%%%
% %If needs to comput the new mode basis of the dimer: 1
% HybridzationMethod = 0;
% %If needs to plot the dimer modes after reconstruction (norm of Hz). If 0: 
% %none. If an integer range, plot the modes number specified in the range.
% plotDimerModes=0;
% %If want to compute the dimer's Green's function and plot the field and
% %field comparison with COMSOL direct simulation: 1. 
% ComputeDimer = 1;
% %If want to compute FRET and Purcell Enhancement: 1.
% CalcFRET = 0;
% %If want to compare to COMSOL direct simulations (takes hours): 1.
% COMSOLcalc = 0;
% 
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%% Parameters of the structures %%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %Number of modes needed for comparison
% N_phot=20; %Number of photonic modes
% epsmguess_phot = 5+2j; %Permittivity guess of the fundamental photonic mode
% N_plasm=40; %Number of plasmonic modes
% epsmguess_plasm = -3.25+4j; %Permittivity guess of the fund. plasm. mode
% %Ellipse parameters
% lda0=670e-9; %Wavelength
% epsi= -20.8+0.435j; %Permittivity of the ellipses
% epsb=1; %Background peromittivity
% a_over_b=0.5; %ratio between the semi-axes legnth of the ellipse
% Rsph=lda0/4; %radius of the ellipse (max radius is a_over_b<1)
% dgap=lda0/8; %Gap distance between the two ellipses
% rot = [90,45]; %Rotation of each ellipse
% pospart=[-1,1]; %Designed such as the gap is constant while rotating particles. 
% %Gap along x-axis and centered in (0;0)
% Npart=length(rot);
% %Dipole properties
% dipX=0; dipY=0; %Position of the dipole
% r0=[dipX;dipY;0];
% pdip=[0;1;0]; %Orientation of the dipole
% np = pdip/norm(pdip);
% 
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%% Size and precision of the grid %%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %The square grid defines the finess of the Green's function spatial
% %variation and field maps.
% finessGrid=5e-9; %pixel size
% xlimdef=400e-9; %min and max limit of the x-axis of the map
% ylimdef=300e-9; %min and max limit of the y-axis of the map
% deltaX=finessGrid;
% deltaY=finessGrid;
% X=-xlimdef:deltaX:xlimdef;
% Y=-ylimdef:deltaY:ylimdef; 
% Xl=length(X); Yl=length(Y);
% [Xmes,Ymes]=meshgrid(X,Y);
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%% Constants %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% c_const=3e8;
% mu0=4*pi*1e-7;
% eps0=8.854e-12;
% mur=1;
% k0=2*pi/lda0;
% omega=2*pi*c_const/lda0;
% hbar = 6.626e-34/2/pi;
% %%%%%%%%%%%%%%%%% Defining coord system trasnformation %%%%%%%%%%%%%%%%%%%%
% %The monomer modes are computed for an ellipse in (0;0).
% R1 = [cosd(rot(1)), -sind(rot(1)); sind(rot(1)), cosd(rot(1))];
% R2 = [cosd(rot(2)), -sind(rot(2)); sind(rot(2)), cosd(rot(2))];
% cdip1 = sqrt(1/(cosd(rot(1))^2+sind(rot(1))^2/a_over_b^2))*Rsph;
% cdip2 = sqrt(1/(cosd(rot(2))^2+sind(rot(2))^2/a_over_b^2))*Rsph;
% Rrot = [R1;R2];
% T = pospart.*[cdip1+dgap/2,cdip2+dgap/2];
% 
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%% Computes the Nphot and Nplasm modes %%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% if NeedToCompute==1
%     tic;
%     %Computing the modes in COMSOL for the monomer ellipse
%     model_modes = Monomer(lda0,epsb,N_phot,N_plasm,a_over_b,Rsph,...
%         epsmguess_phot,epsmguess_plasm,100,15,'model_modes'); 
%     %Cutting unwanted modes (and separating plasmonic and photonic modes)
%     [epsm_phot,epsm_plasm,indexCor_phot,indexCor_plasm] = cut_modes(model_modes,0.01);
%     nsol = length(indexCor_phot)+length(indexCor_plasm);   
%     temps = toc;
%     disp(['COMSOL mode calculation ',num2str(temps),' s'])
% end
% 
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%%Function exporting the field of Comsol%%%%%%%%%%%%%%%%%%%
% %%%%Ecomsol, 4D-complex array with x-coord,y-coord,E component, n° mode%%%%
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% 
% if NeedToExtract ==1
%     EComodes = zeros(Yl,Xl,3,nsol,Npart);
%     HComodes = zeros(Yl,Xl,3,nsol,Npart);
%     theta_step = zeros(Yl,Xl);
%     for i = 1:Npart
%         %Rotating the system
%         R = Rrot((2*i-1):(2*i),1:2)^-1; %turning the mesh and not the particle
%         XY = R*[Xmes(:).'-ones(1,Xl*Yl)*T(i);Ymes(:).']; 
%         XR = reshape(XY(1,:),size(Xmes));
%         YR = reshape(XY(2,:),size(Ymes));
% 
%         tic;
%         %Export the field of the saved modes along the transformed coord.
 %        [ECo,HCo,epsm]=export_field(model_modes,XR,YR,indexCor_phot,indexCor_plasm);
%         %Transform the field coord.
%         %Note: if suppose only TM, Hx and Hy rotation not needed
%         EComodes(:,:,1,:,i)=cosd(rot(i))*ECo(:,:,1,:) - sind(rot(i))*ECo(:,:,2,:);
%         EComodes(:,:,2,:,i)=sind(rot(i))*ECo(:,:,1,:) + cosd(rot(i))*ECo(:,:,2,:);
%         EComodes(:,:,3,:,i)=ECo(:,:,3,:); clear ECo;
%         HComodes(:,:,1,:,i)=cosd(rot(i))*HCo(:,:,1,:) - sind(rot(i))*HCo(:,:,2,:);
%         HComodes(:,:,2,:,i)=sind(rot(i))*HCo(:,:,1,:) + cosd(rot(i))*HCo(:,:,2,:);
%         HComodes(:,:,:,:,i)=HCo; clear HCo;
%         %Step function for the position of the ellipse
%         theta_temp=mphinterp(model_modes,'1','coord',[XR(:),YR(:)]','solnum',i,'Complexout','on','edim','domain','selection',6);
%         theta_temp(isnan(theta_temp))=0;
%         theta_step(:,:)=theta_step(:,:)+reshape(theta_temp,[Yl,Xl]);
%         temps = toc;
%         disp(['Mode export of ellipse ',num2str(i), ': ',num2str(temps),'s'])
%     end
%     sm = 1./(epsm-ones(nsol,1)*epsb);
% end
% 
% %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%  Computing the mode basis of the dimer  %%%%%%%%%%%%%%%%%%
% %%%%%%%%%%%%%%%%%(

%  Enorm15(:,:,:) = reshape(Eabs(15,:),[xl,yl,zl]);
% Exmodes(:,:,:,:)=reshape(Ex(:,:,:,:),[15,xl,yl,zl]);
% Eymodes(:,:,:,:)=reshape(Ey(:,:,:,:),[15,xl,yl,zl]);
% Ezmodes(:,:,:,:)=reshape(Ez(:,:,:,:),[15,xl,yl,zl]);
% 
% smu=zeros(15);
% s=1/(1+1.9);
% sam(13:15)=1/(1+2.0362); 
% smu(13:15)=1/(s-sam);
% V=4/3*pi*(11.5e9)^3;
% for m = 13:15
%         Emodestot(:,:,:,1)=Emodestot(:,:,:,1)+sam(m)*V*Exmodes(m,:,:,i)/smu(m);
%         Emodestot(:,:,:,2)=Emodestot(:,:,:,2)+sam(m)*V*Eymodes(m,:,:,i)/smu(m);
%         Emodestot(:,:,:,3)=Emodestot(:,:,:,3)+sam(m)*V*Ezmodes(m,:,:,i)/smu(m);
% end
HybridzationMethod=1;

if HybridzationMethod==1 % load saved data (no extraction from COMSOL)
    load('Ep_g_h.mat') % COMSOL mesh?
    load('Epx_g_h.mat')
    load('Epy_g_h.mat')
    load('Epz_g_h.mat')
    load('Ex_g_h.mat') % MATLAB grids
    load('Ey_g_h.mat') % MATLAB grids
    load('Ez_g_h.mat') % MATLAB grids
    load('Ext_g_h.mat') % MATLAB grids
    load('Eyt_g_h.mat') % MATLAB grids
    load('Ezt_g_h.mat') % MATLAB grids
    Ep=Eplasm;
    tic;
    %Evaluate the modes field inside the inclusion, at the mesh points for
    %a better integration accuracy
    % Eplasm = mpheval(model_modes,{'conj(emw.Ex)/sqrt(normField)','conj(emw.Ey)/sqrt(normField)','conj(emw.Ez)/sqrt(normField)'},'dataset','dset1','selection',6,'Complexout','on');
    %Ephot=mpheval(model_modes,{'conj(emw.Ex)/sqrt(normField)','conj(emw.Ey)/sqrt(normField)'},'dataset','dset2','solnum',indexCor_phot,'selection',6,'Complexout','on');
    %Store the are of mesh elements and coordinate of the triangles centers
    [E_volume,center_coord] = extract_coord_3D(Ep);
    %Eplasm=mpheval(model_modes,{'conj(emw.Ex)/sqrt(normField)','conj(emw.Ey)/sqrt(normField)','conj(emw.Ez)/sqrt(normField)'},'dataset','dset1','selection',6,'Complexout','on');

    %Calculation of the Overlap matrix for the hybridization method
    % epsm = mphglobal(model_modes,'(epsm)','dataset','dset1','Complexout','on');

    % index of mode
    epsm(13:15) = -2.035-0.0035683*1i; % dipole
    epsm(8:12) = -1.5053; % quad.
    epsm(1:7) = -1.3354; % oct.
    epsb = 1;
    % sm = 1./(epsm-ones(length(epsm),1)*epsb);
    % sm = 1./(1-ones(length(epsm),1)*epsm);
    sm = 1./(1-epsm);

    % sm*(eps-1)=1;
    % eps=(sm+1)/sm
    tcentera = 46e-9*5/4; % spatial shift of 2nd NP
    
    Tcenter=[tcentera 0 0]
    [V,sam] = Hybridization_Mat_3D(Ep,sm,E_volume,2,Tcenter);
    figure
    imagesc(log10(abs(V)))
    colorbar
    figure
    imagesc((abs(V)))
    colorbar
    temps = toc;
    disp(['Computing Hybridization matrix ',num2str(temps),' s'])
    
    %Solving the eigenvalue problem and normalizing
    tic;
    [cvec,smu]=eig(V); %cvec columns are the eigenvectors
    smu=diag(smu);

    % s=1/(1-e1)
    % s-s*e1=1
    % s-1=s*e1
    % 1-1/s=e1
    epsu=1-1./smu;
    eam=1-1./sam;  

    normc = sqrt(sum(cvec.^2,1));
    for i = 1:length(cvec(:,1))
        cvec(i,:)=cvec(i,:)./normc;
    end

    temps = toc;
    disp(['Solving eigenvalue problem ',num2str(temps),' s'])
    
    figure
    imagesc((abs(cvec)))
    colorbar

    figure
    imagesc((real(cvec)))
    colorbar

    finessGrid=0.4e-9; %pixel size
    xlimdef=20e-9; %min and max limit of the x-axis of the map
    ylimdef=20e-9; %min and max limit of the y-axis of the map
    zlimdef=20e-9;
    deltaX=finessGrid;
    deltaY=finessGrid;
    deltaZ=finessGrid;
    x = -xlimdef:deltaX:xlimdef;
    y = -ylimdef:deltaY:ylimdef; 
    z = -zlimdef:deltaZ:zlimdef;
    xl = length(x); yl=length(y); zl= length(z);
    [Y,X,Z]=meshgrid(x,y,z);
    [Y2,X2] = meshgrid(x,y);
    Z2 = zeros(size(Y2));
    
    % [Ex,Ey,Ez]=mphinterp(model_modes{'conj(emw.Ex)/sqrt(normField)','conj(emw.Ey)/sqrt(normField)','conj(emw.Ez)/sqrt(normField)'},'coord',[Xm(:),Ym(:),Zm(:)]','Complexout','on');
    nsol=15;
    Npart=2;
    
    % Reconstructing the mode basis of the whole system
    tic;
    Emodestot=zeros(3,xl,yl,zl,Npart*nsol);
  %  Hmodestot=zeros(Yl,Xl,3,Npart*nsol);
     Ex2=reshape(Ex,[15,xl,yl,zl]);
     Ey2=reshape(Ey,[15,xl,yl,zl]);
     Ez2=reshape(Ez,[15,xl,yl,zl]);
     Ext2=reshape(Ext,[15,xl,yl,zl]);
     Eyt2=reshape(Eyt,[15,xl,yl,zl]);
     Ezt2=reshape(Ezt,[15,xl,yl,zl]);
     EComodes1=reshape([Ex2 ;Ey2; Ez2],[15,3,xl,yl,zl]);
     %EComodes1=cat(5,Ex2 ,Ey2, Ez2);
     %EComodes2=cat(5,Ext2 ,Eyt2, Ezt2);
     EComodes2=reshape([Ext2 ;Eyt2; Ezt2],[15,3,xl,yl,zl]); % each component has 15 modes, 3 components, 3 coordinates
     EComodesg=cat(6,EComodes1,EComodes2); % 6 dim is the particle index
  % EComodes2=EComodes(:,:,1:xl-round(tcentera/deltaX)+1,:,:);
  % EComodes=EComodes(:,:,round(tcentera/deltaX):xl,:,:);

   for i=1:(Npart*nsol) % need to invert loop order to save time
        for n=1:Npart
            for m=1:nsol
                posc = (n-1)*nsol+m;
                Emodestot(:,:,:,:,i)=Emodestot(:,:,:,:,i) + cvec(posc,i)*sam(posc)*squeeze(EComodesg(m,:,:,:,:,n))/smu(i);
            end
        end
    end
    temps = toc;
    disp(['Reconstructing the mode basis of the whole system ',num2str(temps),' s'])
end


%%%% expansion for scattering problem  %%%
Emodestot2 = zeros(xl,yl,zl,3);
[Xe Ye Ze] = meshgrid(x,y,z);
lambda     = 600e-9;
s          = 1/(1+1.43);

% total field
Emodestot2(:,:,:,3) = Emodestot2(:,:,:,3) + exp(1i*2*pi/lambda*Ye);

%-1i*sin(2*pi/lambda*20e-9)

for m = 1:30 % 15 each NP * 2 NPs
        Emodestot2(:,:,:,1)=Emodestot2(:,:,:,1) + smu(m)./(s-smu(m))*squeeze(Emodestot(1,:,:,:,m)); % Ex
        Emodestot2(:,:,:,2)=Emodestot2(:,:,:,2) + smu(m)./(s-smu(m))*squeeze(Emodestot(2,:,:,:,m)); % Ey
        Emodestot2(:,:,:,3)=Emodestot2(:,:,:,3) + smu(m)./(s-smu(m))*squeeze(Emodestot(3,:,:,:,m)); % Ez
        
        % L2x=(squeeze(Emodestot(:,(sizem+1)/2,:,1))'-squeeze((Exd3(:, (sizem+1)/2, :)))');
        % L2y=(squeeze(Emodestot(:,(sizem+1)/2,:,2))'-squeeze((Eyd3(:, (sizem+1)/2, :)))');
        % L2z=(squeeze(Emodestot(:,(sizem+1)/2,:,3))'-squeeze((Ezd3(:, (sizem+1)/2, :)))');
        % 
        % % 3D
        % L2x=(squeeze(Emodestot(:,:,:,1))-squeeze((Exd3(:,:, :))));
        % L2y=(squeeze(Emodestot(:,:,:,2))-squeeze((Eyd3(:, :, :))));
        % L2z=(squeeze(Emodestot(:,:,:,3))-squeeze((Ezd3(:, :, :))));
        % 
        % L2ax=abs(squeeze(abs(Emodestot(:,:,:,1)))).^2;
        % L2ay=abs( squeeze(abs(Emodestot(:,:,:,2)))).^2;
        % L2az=abs( squeeze(abs(Emodestot(:,:,:,3)))).^2;
        % 
        % L2a=(abs( squeeze(abs(Emodestot(:,:,:,1)))).^2+abs( squeeze(abs(Emodestot(:,:,:,2)))).^2+abs( squeeze(abs(Emodestot(:,:,:,3)))).^2);
        % L2=sqrt((abs(L2x).^2+abs(L2y).^2+abs(L2z).^2)./L2a);
        % L22=sum(sum(sum(sqrt((abs(L2x).^2+abs(L2y).^2+abs(L2z).^2)))))/sum(sum(sum(sqrt(L2a))));
        % L2x2=sqrt((abs(L2x).^2)./L2ax);
        % L2y2=sqrt((abs(L2y).^2)./L2ay);
        % L2z2=sqrt((abs(L2z).^2)./L2az);
        % smode(m)=sum(sum(sum(L2)))/101^3;
        % smode2(m)=L22;
end


%%%% end expansion %%%%

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%  Plot the recontructed Dimer modes (in 1 NP) %%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
plotDimerModes=30;
if plotDimerModes ~= 0
    widthF=155; %Size of the screen
    heightF=200;
    tlBarHeight=100;
    nfigx=10; %Number of Figure in x
    nfigy=3; %Number of Figure in y
    for i=1:plotDimerModes 
        posx=mod(i-1,nfigx)*widthF;
        posy=900-(1+mod(floor((i-1)/nfigx),nfigy))*(heightF+tlBarHeight);
        figure('position',[posx,posy,widthF,heightF],...
            'Name',['Hybridized mode ', num2str(i),'|E|'])
        %pcolor(X(:,:,51),Y(:,:,51),abs(squeeze(Emodestot(1,:,:,51,i)))+abs(squeeze(Emodestot(2,:,:,51,i)))+abs(squeeze(Emodestot(3,:,:,51,i))));
        pcolor(squeeze(X(:,51,:)),squeeze(Z(:,51,:)),sqrt(abs(squeeze(Emodestot(1,:,51,:,i))).^2+abs(squeeze(Emodestot(2,:,51,:,i))).^2+abs(squeeze(Emodestot(3,:,51,:,i)).^2)));
        % text(0.1, 0.95, num2str(epsu(i)));
        annotation('textbox', [0.001 0.92 0.1 0.05], 'String', num2str(epsu(i)), ...
           'EdgeColor', 'none', 'FontSize', 12);
        shading flat
        xlabel('x (m)')
        ylabel('z (m)')
        colormap hot
        colorbar()
        daspect([1 1 1])
    end
end

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%  Plot the recontructed Dimer modes  %%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% plotDimerModes=16;
% if plotDimerModes ~= 0
%     widthF=200; %Size of the screen
%     heightF=200;
%     tlBarHeight=100;
%     nfigx=8; %Number of Figure in x
%     nfigy=2; %Number of Figure in y
%     for i=1:plotDimerModes 
%         posx=mod(i-1,nfigx)*widthF;
%         posy=720-(1+mod(floor((i-1)/nfigx),nfigy))*(heightF+tlBarHeight);
%         figure('position',[posx,posy,widthF,heightF],...
%             'Name',['Hybridized mode ', num2str(i),' |E|^2 '])
%         %pcolor(X(:,:,51),Y(:,:,51),abs(squeeze(Emodestot(1,:,:,51,i)))+abs(squeeze(Emodestot(2,:,:,51,i)))+abs(squeeze(Emodestot(3,:,:,51,i))));
%         pcolor(squeeze(X(:,51,:)),squeeze(Z(:,51,:)),abs(squeeze(Emodestot(1,:,51,:,i)))+abs(squeeze(Emodestot(2,:,51,:,i)))+abs(squeeze(Emodestot(3,:,51,:,i))));
% 
%         shading flat
%         xlabel('x (m)')
%         ylabel('y (m)')
%         colormap hot
%         colorbar()
%         daspect([1 1 1])
%     end
% end

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%  Computes FRET rates and Purcell Enhancement  %%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
CalcFRET=0;
if CalcFRET == 1
    %we suppose the donnor at r0 and compute the FRET rate for an acceptor
    %all around the map.
    tic;
    %%% Finding the position of the grid closest to the dipole position
    [~,Xind] = min(abs(dipX-X));
    [~,Yind] = min(abs(dipY-Y));
    Edip=zeros(Npart*nsol,3);
    Edip(:,1)=Emodestot(Yind,Xind,1,:);
    Edip(:,2)=Emodestot(Yind,Xind,2,:);
    Edip(:,3)=Emodestot(Yind,Xind,3,:);
    %%% Compute Background Field
    [Green0,~,~,~] = Green2D(lda0,epsb,r0,Xmes,Ymes,0);
    epsmtot = 1./smu+epsb*ones(Npart*nsol,1);
    cstesp=(epsi-epsb)./(epsmtot-epsi)./(epsmtot-epsb);
    %Compute the Green's function of the system for Purc Enh and GFRET
    Gstar = zeros(Yl,Xl,9); %(Gstar(r,r) = Gtot-Green0)
    GFRET = Green0;
    for m = 1:(Npart*nsol)
        for l=1:9
            Gstar(:,:,l)=Gstar(:,:,l)+...
                cstesp(m)*Emodestot(:,:,ceil(l/3),m).*Emodestot(:,:,1+mod(l-1,3),m)/k0^2;
            GFRET(:,:,l)=GFRET(:,:,l)+...
                cstesp(m)*Edip(m,ceil(l/3))*Emodestot(:,:,1+mod(l-1,3),m);
        end
    end

    PurcEn = zeros(Yl,Xl);
    wFRET = zeros(Yl,Xl);
    wFRET0 = zeros(Yl,Xl);
    for i=1:Yl
        Ytemp=Y(i);
        Gstar_temp = reshape(Gstar(i,:,:),Xl,3,3);
        GFRET_temp = reshape(GFRET(i,:,:),Xl,3,3);
        Green0_temp = reshape(Green0(i,:,:),Xl,3,3);
        jindex = find(theta_step(i,:)==0);
        for j=jindex
            PurcEn(i,j) = 1+8*np.'*imag(squeeze(Gstar_temp(j,:,:)))*np;
            wFRET(i,j) = abs(npa'*squeeze(GFRET_temp(j,:,:))*np)^2;
            wFRET0(i,j) = abs(npa'*squeeze(Green0_temp(j,:,:))*np)^2;
        end
    end
    temps = toc;
    disp(['Computing FRET and Purc Enhancement ',num2str(temps),' s'])
    FGE = wFRET./wFRET0;
    
    figure(); pcolor(X,Y,log10(FGE)); shading flat;
    xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
    title('FRET rate'); daspect([1 1 1]); %caxis(axrange);

    figure(); pcolor(X,Y,PurcEn); shading flat;
    xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
    title('Purcell Enhancement'); daspect([1 1 1]); %caxis(axrange);
    
    %%% COMSOL calculations of FRET and Purcell Enhancement
    if COMSOLcalc ==1
        tic;
        PurcEn_COMSOL = zeros(Yl,Xl);
        wFRET_COMSOL = zeros(Yl,Xl);
        wFRET0_COMSOL = wFRET0/k0^4;
        for i=1:Yl
            Ytemp=Y(i);
            jindex = find(theta_step(i,:)==0);
            for j=jindex
                r0_a=[X(j);Ytemp;0];
                try
                    [model_dip] = dimer_dipole_fun(conj(epsi),lda0,pdip,r0_a,Rsph,a_over_b,dgap,rot(1),rot(2),15,1);
                    PurcEn_COMSOL(i,j) = mphglobal(model_dip,'raddip(emw.nPoav)/Gamma0');
                    Ey_ra2 = abs(mphinterp(model_dip,'conj(emw.Ey)','coord',[0,0]','Complexout','on'))^2;
                    wFRET_COMSOL(i,j) = Ey_ra2/omega^4/mu0^2; 
                catch
                    PurcEn_COMSOL(i,j) = NaN;
                    wFRET_COMSOL(i,j) = NaN;
                end
            end
        end
        temps = toc;
        disp(['Computing FRET and Purc Enhancement (COMSOL)',num2str(temps),' s'])
        FRETC = wFRET_COMSOL./wFRET0_COMSOL;
        FCO0 = FRETC;
        FCO0(~isfinite(FCO0))=0;
        rel_error_FRET = abs(FRETC-FGE)/max(max(FCO0));
        rel_error_PurcEn = abs(PurcEn_COMSOL-PurcEn)/max(max(PurcEn_COMSOL));
        
        figure(); pcolor(X,Y,log10(FRETC)); shading flat;
        xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
        title('FRET rate'); daspect([1 1 1]); %caxis(axrange);

        figure(); pcolor(X,Y,PurcEn_COMSOL); shading flat;
        xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
        title('Purcell Enhancement'); daspect([1 1 1]); %caxis(axrange);
        
        figure(); pcolor(X,Y,10*log10(rel_error_FRET)); shading flat;
        xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
        title('FRET rate error'); daspect([1 1 1]); %caxis(axrange);
        
        figure(); pcolor(X,Y,10*log10(rel_error_PurcEn)); shading flat;
        xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
        title('Purc_en rateerror'); daspect([1 1 1]); %caxis(axrange);
    end

end

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%  Computes Field maps of Monomer and Dimers  %%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
ComputeDimer=0;
ComputeMonomer=0;
if (ComputeDimer==1) || (ComputeMonomer==1)
    if ComputeMonomer == 1
        tic
        % Finding the position of the grid closest to the dipole position
        [~,Xind] = min(abs(dipX-X));
        [~,Yind] = min(abs(dipY-Y));
        r0 = [dipX;dipY;0];
        Edip=zeros(nsol,3);
        Edip(:,1)=EComodes(Yind,Xind,1,:,1); 
        Edip(:,2)=EComodes(Yind,Xind,2,:,1);
        Edip(:,3)=EComodes(Yind,Xind,3,:,1);
        % Compute Background Field 
        [Green0,rotGreen0,~,~] = Green2D(lda0,epsb,r0,Xmes,Ymes,0);
        %Computing Green function on the grid
        Gtot=Green0;
        rotGtot=rotGreen0;
        %Extract the reference Comsol field
        pos = [-(cdip1+dgap/2.);0;0];
        [model_dip] = monomer_dipole_fun(conj(epsi),lda0,pdip,r0,Rsph,pos,a_over_b,rot(1));
        [E_COMSOL,H_COMSOL,~]=export_field(model_dip,Xmes,Ymes,[],[]);
        A=4*xlimdef*ylimdef; %Area to integrate
        dA=deltaX*deltaY;
        NImMoE = max(max(max(imag(E_COMSOL(:,:,1:2)).^2)));

        cstesp=(epsi-epsb)./(epsm-epsi)./(epsm-epsb);
        [~,nsolcheck]=sort(-abs(cstesp.*Edip(:,2)));
        dE = [];
        for i=nsolcheck'
            Htot=zeros(Yl,Xl,3);
            Etot=zeros(Yl,Xl,3);
            for j=1:9
                Gtot(:,:,j)=Gtot(:,:,j)+...
                    cstesp(i)*EComodes(:,:,ceil(j/3),i,1)*Edip(i,1+mod(j-1,3));
                rotGtot(:,:,j)=rotGtot(:,:,j)+...
                    1j*cstesp(i)*HComodes(:,:,ceil(j/3),i,1)*Edip(i,1+mod(j-1,3));
                %Evaluating field for i modes
                Etot(:,:,ceil(j/3))=Etot(:,:,ceil(j/3))+Gtot(:,:,j)*pdip(1+mod(j-1,3))/eps0;
                Htot(:,:,ceil(j/3))=Htot(:,:,ceil(j/3))+rotGtot(:,:,j)*pdip(1+mod(j-1,3))*(-1j/eps0);
            end
            dEx=Etot(:,:,1)-E_COMSOL(:,:,1);
            dEy=Etot(:,:,2)-E_COMSOL(:,:,2);
            dImE=10*log10(sqrt(dA*sum(sum(imag(dEx).^2+imag(dEy).^2))/A/NImMoE));
            dE = [dE,dImE];
        end
        Gtot=Gtot/k0^2;
        rotGtot=rotGtot/omega/eps0;
        toc
        %%%%%%%%%%%%%%%%%%%%%%%%%% Plot pseudo-L2-norm %%%%%%%%%%%%%%%%%%%%%%%%%%%%
        figure('Name','Real pseudo-L2-norm for Efield')
        plot(dE)
        xlabel('Number of modes')
        ylabel('Relative difference (dB)')
    else
        % Finding the position of the grid closest to the dipole position
        [~,Xind] = min(abs(dipX-X));
        [~,Yind] = min(abs(dipY-Y));
        Edip=zeros(Npart*nsol,3);
        Edip(:,1)=Emodestot(Yind,Xind,1,:);
        Edip(:,2)=Emodestot(Yind,Xind,2,:);
        Edip(:,3)=Emodestot(Yind,Xind,3,:);
        EmJ_plot=pdip(1)*Edip(:,1)+pdip(2)*Edip(:,2)+pdip(3)*Edip(:,3);
        tic;
        %%%%%%%%%%%%%%%%%%%%%% Compute Background Field %%%%%%%%%%%%%%%%%%%%%%%%%%%
        [Green0,rotGreen0,E0,H0] = Green2D(lda0,epsb,r0,Xmes,Ymes,pdip);
        %Computing Green function
        Gtot=Green0;
        rotGtot=rotGreen0;
        epsmtot = 1./smu+epsb*ones(Npart*nsol,1);
        %Compute COMSOL reference field
        [model_dip] = dimer_dipole_fun(conj(epsi),lda0,pdip,r0,Rsph,a_over_b,dgap,rot(1),rot(2),15,1);
        [E_COMSOL,H_COMSOL]=export_field(model_dip,Xmes,Ymes,[],[]);
        A=4*xlimdef*ylimdef; %Area to integrate
        dA=deltaX*deltaY;
        NImMoE = max(max(max(imag(E_COMSOL).^2)));
        
        cstesp=(epsi-epsb)./(epsmtot-epsi)./(epsmtot-epsb);
        [~,nsolcheck]=sort(-abs(cstesp.*EmJ_plot)); %sort(imag(cstesp)); %real(cstesp)
        Etot = E0;
        Htot = H0;
        dE = [];
        for i=nsolcheck'
            for j=1:9
                Gtot(:,:,j)=Gtot(:,:,j)+...
                    cstesp(i)*Emodestot(:,:,ceil(j/3),i)*Edip(i,1+mod(j-1,3));
                rotGtot(:,:,j)=rotGtot(:,:,j)+...
                    1j*cstesp(i)*Hmodestot(:,:,ceil(j/3),i)*Edip(i,1+mod(j-1,3));
            end
            Etot = Etot + cstesp(i)*Emodestot(:,:,:,i)*EmJ_plot(i)/eps0;
            Htot = Htot + cstesp(i)*Hmodestot(:,:,:,i)*EmJ_plot(i)/eps0;
            dEx=Etot(:,:,1)-E_COMSOL(:,:,1);
            dEy=Etot(:,:,2)-E_COMSOL(:,:,2);
            dImE=10*log10(sqrt(dA*sum(sum(imag(dEx).^2+imag(dEy).^2))/A/NImMoE));
            dE=[dE,dImE];
        end
        Gtot=Gtot/k0^2;
        rotGtot=rotGtot/omega/eps0;
        temps = toc;
        disp(['Computing Green of the whole system ',num2str(temps),' s'])
        %%%%%%%%%%%%%%%%%%%%%%%%%% Plot pseudo-L2-norm %%%%%%%%%%%%%%%%%%%%%%%%%%%%
        figure('Name','Real pseudo-L2-norm for Efield')
        plot(dE)
        xlabel('Number of modes')
        ylabel('Relative difference (dB)')
    end

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    %%%%%%%%%%%%%%%%%%%%%%% Plot relative difference maps %%%%%%%%%%%%%%%%%%%%%
    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%     %Ellipse coordinates
%     t = 0:0.01:2*pi;
%     Xe=Rsph*cos(t);
%     Ye= a_over_b*Rsph*sin(t);
%     Ecoord1=R1*[Xe;Ye]+[T(1)*ones(1,length(t));zeros(1,length(t))];
%     Ecoord2=R2*[Xe;Ye]+[T(2)*ones(1,length(t));zeros(1,length(t))];
%     %Plot the fields and comparing
%     fig=figure('name','Showing relative difference between COMSOL and GENOME, Ex');
%     set(fig,'units','centimeters','Position',[5 5 30 20])
% 
%     axrange = [-1e24 1e24];
%     subplot(2,2,1); imagesc(X,Y,real(E_COMSOL(:,:,1))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Comsol'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,2); imagesc(X,Y,imag(E_COMSOL(:,:,1))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Comsol'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,3); imagesc(X,Y,real(Etot(:,:,1))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Genome'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,4); imagesc(X,Y,imag(Etot(:,:,1))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Genome'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     fig=figure('name','Showing relative difference between COMSOL and GENOME, Ey');
%     set(fig,'units','centimeters','Position',[5 5 30 20])
% 
%     subplot(2,2,1); imagesc(X,Y,real(E_COMSOL(:,:,2))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Comsol'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,2); imagesc(X,Y,imag(E_COMSOL(:,:,2))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Comsol'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,3); imagesc(X,Y,real(Etot(:,:,2))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Genome'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,4); imagesc(X,Y,imag(Etot(:,:,2))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Genome'); caxis(axrange); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     fig=figure('name','Showing relative difference between COMSOL and GENOME, Hz');
%     set(fig,'units','centimeters','Position',[5 5 30 20])
% 
%     subplot(2,2,1); imagesc(X,Y,real(H_COMSOL(:,:,3))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Comsol');  caxis([-5e21 5e21]); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,2); imagesc(X,Y,imag(H_COMSOL(:,:,3))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Comsol'); caxis([-5e21 5e21]); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,3); imagesc(X,Y,real(Htot(:,:,3))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Genome'); caxis([-5e21 5e21]); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     subplot(2,2,4); imagesc(X,Y,imag(Htot(:,:,3))); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Genome'); caxis([-5e21 5e21]); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     fig=figure('name','dB difference between COMSOL and GENOME, Ex and Ey');
%     set(fig,'units','centimeters','Position',[5 5 30 20])
% 
%     tempmap=abs(real(Etot(:,:,1)-E_COMSOL(:,:,1)))/max(max(abs(real(E_COMSOL(:,:,1)))));
%     subplot(2,2,1); imagesc(X,Y,10*log10(tempmap)); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Real Ex');  daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     tempmap=abs(imag(Etot(:,:,1)-E_COMSOL(:,:,1)))/max(max(abs(imag(E_COMSOL(:,:,1)))));
%     subplot(2,2,2); imagesc(X,Y,10*log10(tempmap)); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Imag Ex'); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     tempmap=abs(real(Etot(:,:,2)-E_COMSOL(:,:,2)))/max(max(abs(real(E_COMSOL(:,:,2)))));
%     subplot(2,2,3); imagesc(X,Y,10*log10(tempmap)); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Real Ey'); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
% 
%     tempmap=abs(imag(Etot(:,:,2)-E_COMSOL(:,:,2)))/max(max(abs(imag(E_COMSOL(:,:,2)))));
%     subplot(2,2,4); imagesc(X,Y,10*log10(tempmap)); shading flat;
%     xlabel('x (m)'); ylabel('y (m)'); colormap hot; colorbar(); 
%     title('Imag Ey'); daspect([1 1 1]); set(gca,'YDir','normal')
%     hold on; plot(Ecoord1(1,:),Ecoord1(2,:),'k-'); 
%     if ComputeDimer ==1
%         plot(Ecoord2(1,:),Ecoord2(2,:),'k-');
%     end
 end