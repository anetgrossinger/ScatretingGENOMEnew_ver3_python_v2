# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def displayFieldData2D(sphr=None,name=None,range_=None,n=None,l=None,level=None,axisVal=None,toPlot=None,dValue=None,serialNum=None,mode=None,*args,**kwargs):
    varargin = displayFieldData2D.varargin
    nargin = displayFieldData2D.nargin

    dim=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:2
    m=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:3
    if char('GENMD') == name:
        name='scattering_field_MD_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:6
        dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:7
    else:
        if char('GENGRN') == name:
            name='scattering_field_GRN_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:9
            dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:10
        else:
            if char('GREEN') == name:
                name='scattering_field_GRN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:12
                dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:13
            else:
                if char('GENPSH') == name:
                    name='scattering_magnetic_field_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:15
                    dim=- 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:16
                else:
                    if char('GENPS') == name:
                        name='scattering_field_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:18
                        dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:19
                    else:
                        if char('GENPW') == name:
                            name='scattering_field_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:21
                            dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:22
                        else:
                            if char('MIEPS') == name:
                                name='scattering_field_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:24
                                dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:25
                            else:
                                if char('MIEPW') == name:
                                    name='scattering_field_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:27
                                    dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:28
                                else:
                                    if char('GENPSX') == name:
                                        name='scattering_field_YZ_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:30
                                    else:
                                        if char('GENPSY') == name:
                                            name='scattering_field_XZ_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:32
                                        else:
                                            if char('GENPSZ') == name:
                                                name='scattering_field_XY_PS_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:34
                                            else:
                                                if char('GENPWX') == name:
                                                    name='scattering_field_YZ_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:36
                                                else:
                                                    if char('GENPWY') == name:
                                                        name='scattering_field_XZ_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:38
                                                    else:
                                                        if char('GENPWZ') == name:
                                                            name='scattering_field_XY_PW_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:40
                                                        else:
                                                            if char('MIEPSX') == name:
                                                                name='scattering_field_YZ_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:42
                                                            else:
                                                                if char('MIEPSY') == name:
                                                                    name='scattering_field_XZ_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:44
                                                                else:
                                                                    if char('MIEPSZ') == name:
                                                                        name='scattering_field_XY_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:46
                                                                    else:
                                                                        if char('MIEPWX') == name:
                                                                            name='scattering_field_YZ_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:48
                                                                        else:
                                                                            if char('MIEPWY') == name:
                                                                                name='scattering_field_XZ_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:50
                                                                            else:
                                                                                if char('MIEPWZ') == name:
                                                                                    name='scattering_field_XY_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:52
                                                                                else:
                                                                                    if char('FRETX') == name:
                                                                                        dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:54
                                                                                        name='scattering_field_YZ_FRET'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:55
                                                                                    else:
                                                                                        if char('FRETY') == name:
                                                                                            dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:57
                                                                                            name='scattering_field_XZ_FRET'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:58
                                                                                        else:
                                                                                            if char('FRETZ') == name:
                                                                                                dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:60
                                                                                                name='scattering_field_XY_FRET'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:61
                                                                                            else:
                                                                                                if char('POYNT') == name:
                                                                                                    dim=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:63
                                                                                                    name='poynting'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:64
    
    if (dim > 1):
        nameForPlot=sprintf('%s_n=%g_l=%g_m=1_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g.mat',name,n,l,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:67
        if (strcmp('Re',mode)):
            fileName=sprintf('../scripts/data/mat/%s_%dsphrs_Real%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:69
            load(fileName,'details','ExRe','EyRe','EzRe')
            Ex=copy(ExRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:71
            Ey=copy(EyRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:72
            Ez=copy(EzRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:73
        else:
            if (strcmp('Im',mode)):
                fileName=sprintf('../scripts/data/mat/%s_%dsphrs_Imag%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:76
                load(fileName,'details','ExIm','EyIm','EzIm')
                Ex=copy(ExIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:78
                Ey=copy(EyIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:79
                Ez=copy(EzIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:80
            else:
                fileName=sprintf('../scripts/data/mat/%s_%dsphrs_Real%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:82
                load(fileName,'details','ExRe','EyRe','EzRe')
                fileName=sprintf('../scripts/data/mat/%s_%dsphrs_Imag%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:84
                load(fileName,'details','ExIm','EyIm','EzIm')
                Ex=ExRe + dot(1j,ExIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:87
                Ey=EyRe + dot(1j,EyIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:88
                Ez=EzRe + dot(1j,EzIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:89
        if (toPlot):
            x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:95
            y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:96
            z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:97
            X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:98
            dispx=concat([x(floor(sphr.len / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:101
            if (strcmp('Im',mode) or strcmp('Re',mode)):
                displayFields(Ex,Ey,Ez,X,Y,Z,n,l,m,dispx,level,axisVal,nameForPlot)
            else:
                displayFields2D(real(Ex),real(Ey),real(Ez),X,Y,Z,n,l,m,dispx,level,axisVal,nameForPlot)
                displayFields2D(imag(Ex),imag(Ey),imag(Ez),X,Y,Z,n,l,m,dispx,level,axisVal,nameForPlot)
    else:
        if (dim < 0):
            nameForPlot=sprintf('%s_n=%g_l=%g_m=1_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g.mat',name,n,l,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:113
            if (strcmp('Re',mode)):
                fileName=sprintf('../scripts/data/mat/%s_%dsphrs_RealH%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:115
                load(fileName,'details','HxRe','HyRe','HzRe')
                Ex=real(HxRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:117
                Ey=real(HyRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:118
                Ez=real(HzRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:119
            else:
                fileName=sprintf('../scripts/data/mat/%s_%dsphrs_ImagH%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:122
                load(fileName,'details','HxIm','HyIm','HzIm')
                Ex=real(HxIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:124
                Ey=real(HyIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:125
                Ez=real(HzIm)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:126
            #  ext = (X.^2+Y.^2+Z.^2)>1;
            if (toPlot):
                x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:132
                y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:133
                z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:134
                X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:135
                dispx=concat([x(floor(sphr.len / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:138
                displayFields2D(Ex,Ey,Ez,X,Y,Z,n,l,m,dispx,level,axisVal,nameForPlot)
        else:
            fileName=sprintf('../scripts/data/mat/%s_%dsphrs_Real%d.mat',name,1,serialNum)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:144
            load(fileName,'details','ExRe')
            Ex=copy(ExRe)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:146
            Ey=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:147
            Ez=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:148
            if (toPlot):
                nameForPlot=sprintf('%s_n=%g_l=%g_m=1_r%g_k%g_bg_eps%g_sphr_eps%g+i%g_grid%d_range%g.mat',name,n,l,sphr.a,sphr.k,sphr.ep,real(sphr.epi),imag(sphr.epi),sphr.len,range_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:152
                x=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:154
                y=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:155
                z=linspace(range_(1),range_(2),sphr.len)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:156
                X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:157
                dispx=concat([x(floor(sphr.len / 2))])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/displayFieldData2D.m:160
                displayFields2D(ExRe,0,0,X,Y,Z,n,l,m,dispx,level,axisVal,nameForPlot)
    