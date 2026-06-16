# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def savePW(sphr=None,dim=None,*args,**kwargs):
    varargin = savePW.varargin
    nargin = savePW.nargin

    # Must match saveFieldData construction of file names.
    
    if (dim == 2):
        y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:5
        z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:6
        Y,Z=meshgrid(y,z,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:7
        Ex=dot(E0,exp(dot(dot(dot(1j,sphr.k),sqrt(sphr.ep)),Z)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:8
        Ey=zeros(len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:9
        Ez=zeros(len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:10
        fileNameXReal=sprintf('data/%s_ExReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:11
        fileNameYReal=sprintf('data/%s_EyReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:12
        fileNameZReal=sprintf('data/%s_EzReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:13
        fileNameXImag=sprintf('data/%s_ExImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:15
        fileNameYImag=sprintf('data/%s_EyImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:16
        fileNameZImag=sprintf('data/%s_EzImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:17
        writematrix(real(Ex),fileNameXReal)
        writematrix(real(Ey),fileNameYReal)
        writematrix(real(Ez),fileNameZReal)
        writematrix(imag(Ex),fileNameXImag)
        writematrix(imag(Ey),fileNameYImag)
        writematrix(imag(Ez),fileNameZImag)
    else:
        x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:27
        y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:28
        z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:29
        X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:30
        Ex=dot(E0,exp(dot(dot(dot(1j,sphr.k),sqrt(sphr.ep)),Z)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:31
        Ey=zeros(len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:32
        Ez=zeros(len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:33
        for d in arange(1,sphr.len).reshape(-1):
            fileNameXReal=sprintf('data/%s_ExReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:35
            fileNameYReal=sprintf('data/%s_EyReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:36
            fileNameZReal=sprintf('data/%s_EzReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:37
            fileNameXImag=sprintf('data/%s_ExImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:39
            fileNameYImag=sprintf('data/%s_EyImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:40
            fileNameZImag=sprintf('data/%s_EzImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g_grid%d_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,sphr.epi,sphr.len,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/savePW.m:41
            #         writematrix(real(Ex(d,:,:)),fileNameXReal);
#         writematrix(real(Ey(d,:,:)),fileNameYReal);
#         writematrix(real(Ez(d,:,:)),fileNameZReal);
#         
#         writematrix(imag(Ex(d,:,:)),fileNameXImag);
#         writematrix(imag(Ey(d,:,:)),fileNameYImag);
#         writematrix(imag(Ez(d,:,:)),fileNameZImag);
            dlmwrite(fileNameXReal,real(Ex(d,arange(),arange())))
            dlmwrite(fileNameYReal,real(Ey(d,arange(),arange())))
            dlmwrite(fileNameZReal,real(Ez(d,arange(),arange())))
            dlmwrite(fileNameXImag,imag(Ex(d,arange(),arange())))
            dlmwrite(fileNameYImag,imag(Ey(d,arange(),arange())))
            dlmwrite(fileNameZImag,imag(Ez(d,arange(),arange())))
    
    return
    
if __name__ == '__main__':
    pass
    