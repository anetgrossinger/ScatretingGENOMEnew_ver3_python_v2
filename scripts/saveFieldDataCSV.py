# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveFieldDataCSV(sphr=None,Ex=None,Ey=None,Ez=None,name=None,acN=None,acL=None,dValue=None,range_=None,*args,**kwargs):
    varargin = saveFieldDataCSV.varargin
    nargin = saveFieldDataCSV.nargin

    # Must match saveFieldData construction of file names.
    dim=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:3
    if char('GENPS') == name:
        name='scattering_field_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:6
        dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:7
    else:
        if char('GENPW') == name:
            name='scattering_field_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:9
            dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:10
        else:
            if char('GENPSX') == name:
                name='scattering_field_YZ_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:12
            else:
                if char('GENPSY') == name:
                    name='scattering_field_XZ_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:14
                else:
                    if char('GENPSZ') == name:
                        name='scattering_field_XY_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:16
                    else:
                        if char('GENPWX') == name:
                            name='scattering_field_YZ_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:18
                        else:
                            if char('GENPWY') == name:
                                name='scattering_field_XZ_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:20
                            else:
                                if char('GENPWZ') == name:
                                    name='scattering_field_XY_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:22
                                else:
                                    if char('MIEPSX') == name:
                                        name='scattering_field_YZ_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:24
                                    else:
                                        if char('MIEPSY') == name:
                                            name='scattering_field_XZ_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:26
                                        else:
                                            if char('MIEPSZ') == name:
                                                name='scattering_field_XY_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:28
                                            else:
                                                if char('MIEPWX') == name:
                                                    name='scattering_field_YZ_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:30
                                                else:
                                                    if char('MIEPWY') == name:
                                                        name='scattering_field_XZ_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:32
                                                    else:
                                                        if char('MIEPWZ') == name:
                                                            name='scattering_field_XY_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:34
                                                        else:
                                                            if char('FRETX') == name:
                                                                dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:36
                                                                name='scattering_field_YZ_FRET'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:37
                                                            else:
                                                                if char('FRETY') == name:
                                                                    dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:39
                                                                    name='scattering_field_XZ_FRET'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:40
                                                                else:
                                                                    if char('FRETZ') == name:
                                                                        dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:42
                                                                        name='scattering_field_XY_FRET'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:43
    
    if (dim == 2):
        fileNameXReal=sprintf('data/csv/%s_ExReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:47
        fileNameYReal=sprintf('data/csv/%s_EyReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:48
        fileNameZReal=sprintf('data/csv/%s_EzReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:49
        fileNameXImag=sprintf('data/csv/%s_ExImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:51
        fileNameYImag=sprintf('data/csv/%s_EyImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:52
        fileNameZImag=sprintf('data/csv/%s_EzImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,dValue)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:53
        writematrix(real(Ex),fileNameXReal)
        writematrix(real(Ey),fileNameYReal)
        writematrix(real(Ez),fileNameZReal)
        writematrix(imag(Ex),fileNameXImag)
        writematrix(imag(Ey),fileNameYImag)
        writematrix(imag(Ez),fileNameZImag)
    else:
        for d in arange(1,sphr.len).reshape(-1):
            fileNameXReal=sprintf('data/csv/%s_ExReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:64
            fileNameYReal=sprintf('data/csv/%s_EyReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:65
            fileNameZReal=sprintf('data/csv/%s_EzReal_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:66
            fileNameXImag=sprintf('data/csv/%s_ExImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:68
            fileNameYImag=sprintf('data/csv/%s_EyImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:69
            fileNameZImag=sprintf('data/csv/%s_EzImag_n=%d_l=%d_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g_num=%g.csv',name,acN,acL,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_,d)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/saveFieldDataCSV.m:70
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
    