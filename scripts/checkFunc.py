# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkFunc(name=None,Ex=None,Ey=None,Ez=None,sphr=None,range_=None,to1Dplot=None,hindx=None,serialNum=None,*args,**kwargs):
    varargin = checkFunc.varargin
    nargin = checkFunc.nargin

    len_=sphr.len
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:2
    x=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:3
    y=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:4
    z=linspace(range_(1),range_(2),len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:5
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:6
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:7
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:8
    pwR=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:10
    pwTh=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:11
    pwPhi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:12
    # 
#spherical coordinates
    
    h=(range_(2) - range_(1)) / (len_ - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:17
    Exx,Exy,Exz=gradient(Ex,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:18
    Exyx,Exyy,Exyz=gradient(Exy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:19
    Exzx,Exyz,Exzz=gradient(Exz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:20
    Exxx,Exxy,Exxz=gradient(Exx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:21
    Eyx,Eyy,Eyz=gradient(Ey,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:23
    Eyxx,Eyyx,Eyxz=gradient(Eyx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:24
    Eyxz,Eyyz,Eyzz=gradient(Eyz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:25
    Eyyx,Eyyy,Eyyz=gradient(Eyy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:26
    Ezx,Ezy,Ezz=gradient(Ez,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:28
    Ezxx,Ezxy,Ezzx=gradient(Ezx,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:29
    Ezxy,Ezyy,Ezzy=gradient(Ezy,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:30
    Ezzx,Ezzy,Ezzz=gradient(Ezz,h,h,h,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:31
    ext=r > (sphr.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:33
    
    if (or_(strcmp(name,'GENPS'),strcmp(name,'GENPW'))):
        epsiNL=sphr.epi
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:36
    else:
        if (mod(serialNum,2)):
            epsiNL=(sphr.Xnl_TE(1,1) / sphr.k / sphr.a) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:39
        else:
            epsiNL=(sphr.Xnl_TM(1,1) / sphr.k / sphr.a) ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:41
    
    #         resX = (Eyyx - Exyy - Exzz + Ezzx)./(epsiNL.*(~ext) + ext)./sphr.k^2;
#         resY = (Ezzy - Eyzz - Eyxx + Exyx)./(epsiNL.*(~ext) + ext)./sphr.k^2;
#         resZ = (Exzx - Ezxx - Ezyy + Eyyz)./(epsiNL.*(~ext) + ext)./sphr.k^2;
    
    resX=- (Exxx + Exyy + Exzz) / (multiply(epsiNL,(logical_not(ext))) + ext) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:48
    resY=- (Eyxx + Eyyy + Eyzz) / (multiply(epsiNL,(logical_not(ext))) + ext) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:49
    resZ=- (Ezxx + Ezyy + Ezzz) / (multiply(epsiNL,(logical_not(ext))) + ext) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:50
    # else
#        resX = (Eyyx - Exyy - Exzz + Ezzx).*r.^2/l/(l+1);
#        resY = (Ezzy - Eyzz - Eyxx + Exyx).*r.^2/l/(l+1);
#        resZ = (Exzx - Ezxx - Ezyy + Eyyz).*r.^2/l/(l+1);
#        resX = -(Exxx + Exyy + Exzz ).*r.^2/l/(l+1);
#        resY = -(Eyxx + Eyyy + Eyzz ).*r.^2/l/(l+1);
#        resZ = -(Ezxx  + Ezyy + Ezzz).*r.^2/l/(l+1);
   # end
#    [Fxx,Fxy,Fxz] = gradient(Fx,h,h,h);
#    [Fyx,Fyy,Fyz] = gradient(Fy,h,h,h);
#    [Fzx,Fzy,Fzz] = gradient(Fz,h,h,h);
#    
#    diffE = Exx + Eyy + Ezz;
#    diffF = Fxx + Fyy + Fzz;
# diffF = divergence(X,Y,Z,Fx,Fy,Fz);
    diffX=multiply((resX - Ex) / resX,(r > (sphr.a + dot(2,h)) + r < (sphr.a - dot(2,h))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:67
    diffY=multiply((resY - Ey) / resY,(r > (sphr.a + dot(2,h)) + r < (sphr.a - dot(2,h))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:68
    diffZ=multiply((resZ - Ez) / resZ,(r > (sphr.a + dot(2,h)) + r < (sphr.a - dot(2,h))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:69
    #     mean(mean(mean(diffX)));
#     mean(mean(mean(diffY)));
#     mean(mean(mean(diffZ)));
#   displayFields( real(Ex) , real(Ey) , real(Ez) ,X,Y,Z, accN,accL,1,0,2,range);
# if(toPlot)   
#     dispx = [x(floor(len/2))];
#     displayFields( real(Ex) , real(Ey) , real(Ez) ,X,Y,Z, accN,accL,1,dispx,3,10,'');
#     displayFields( real(resX) , real(resY) , real(resZ) ,X ,Y ,Z , accN,accL,1,dispx,3, 10,'');
# end
    tmp2=dot(sqrt(2),x)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:79
    borderX=dot(max(max(max(abs(multiply(Ex(arange(),arange(),hindx),(logical_not(isnan(Ex(arange(),arange(),hindx))))))))),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:80
    
    borderY=dot(max(max(max(abs(multiply(Ey(arange(),arange(),hindx),(logical_not(isnan(Ey(arange(),arange(),hindx))))))))),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:81
    
    borderZ=dot(max(max(max(abs(multiply(Ez(arange(),arange(),hindx),(logical_not(isnan(Ez(arange(),arange(),hindx))))))))),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:82
    
    if (to1Dplot):
        displayFields1D(multiply(resX,(abs(resX) < borderX)),multiply(resY,(abs(resY) < borderY)),multiply(resZ,(abs(resZ) < borderZ)),Ex,Ey,Ez,tmp2,'',sphr.a,h,cellarray(['diff','field']))
    
    saveFieldData(sphr,resX,resY,resZ,sprintf('NUM%s',name),10,10,range_,x(hindx),concat([1,0,0]),concat([1,0,0]),serialNum)
    #displayFields1D(Exxx.*(abs(resX)<border)./sphrG.k^2,Exyy.*(abs(resY)<border)./sphrG.k^2,Exzz.*(abs(resZ)<border)./sphrG.k^2,Eyxx.*(abs(resY)<border)./sphrG.k^2,Eyyy.*(abs(resY)<border)./sphrG.k^2,Eyzz.*(abs(resY)<border)./sphrG.k^2,tmp2,'',sphrG.a,30,{'Ex diff','Ey diff'});
    errX=(diag(real(multiply(resX(arange(),arange(),hindx),(abs(resX(arange(),arange(),hindx)) < borderX)))) - diag(real(multiply(Ex(arange(),arange(),hindx),(abs(resX(arange(),arange(),hindx)) < borderX))))) / real(diag(Ex(arange(),arange(),hindx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:89
    errY=(diag(real(multiply(resY(arange(),arange(),hindx),(abs(resY(arange(),arange(),hindx)) < borderY)))) - diag(real(multiply(Ey(arange(),arange(),hindx),(abs(resY(arange(),arange(),hindx)) < borderY))))) / real(diag(Ey(arange(),arange(),hindx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:90
    errZ=(diag(real(multiply(resZ(arange(),arange(),hindx),(abs(resZ(arange(),arange(),hindx)) < borderZ)))) - diag(real(multiply(Ez(arange(),arange(),hindx),(abs(resZ(arange(),arange(),hindx)) < borderZ))))) / real(diag(Ez(arange(),arange(),hindx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/checkFunc.m:91
    return errX,errY,errZ
    
if __name__ == '__main__':
    pass
    