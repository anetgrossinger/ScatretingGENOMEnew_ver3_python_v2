# Generated with SMOP  0.41
from libsmop import *
# 

    # This function plots a 3D line (x,y,z) encoded with scalar color data (c)
# using the specified colormap (default=jet);
    
    # SYNTAX: h=cline(x,y,z,c,colormap);
    
    # DBE 09/03/02
    
    
@function
def cline(x=None,y=None,z=None,c=None,cmap=None,*args,**kwargs):
    varargin = cline.varargin
    nargin = cline.nargin

    if nargin == 0:
        x=linspace(- 10,10,101)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:11
        y=dot(2,x ** 2) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:12
        z=sin(dot(dot(0.1,pi),x))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:13
        c=exp(z)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:14
        w=z - min(z) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:15
        cmap='jet'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:16
    else:
        if nargin < 3:
            fprintf('Insufficient input arguments\n')
            return h
        else:
            if nargin == 3:
                dim=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:21
                c=copy(z)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:22
                cmap='jet'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:23
            else:
                if nargin == 4:
                    dim=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:25
                    cmap='jet'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:26
    
    cmap=colormap(cmap)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:29
    
    yy=linspace(min(c),max(c),size(cmap,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:30
    
    cm=spline(yy,cmap.T,c)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:31
    
    cm[cm > 1]=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:32
    
    cm[cm < 0]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:33
    # Lot line segment with appropriate color for each data pair...
    if dim == 2:
        for i in arange(1,length(c) - 1).reshape(-1):
            h[i]=line(concat([x(i),x(i + 1)]),concat([y(i),y(i + 1)]),'color',concat([cm(arange(),i)]),'LineWidth',3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:38
    else:
        for i in arange(1,length(c) - 1).reshape(-1):
            h[i]=line(concat([x(i),x(i + 1)]),concat([y(i),y(i + 1)]),concat([z(i),z(i + 1)]),'color',concat([cm(arange(),i)]),'LineWidth',3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/cline.m:42
    
    return h