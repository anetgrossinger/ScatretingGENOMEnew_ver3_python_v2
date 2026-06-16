# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def epsiInterpulation(data=None,len_=None,*args,**kwargs):
    varargin = epsiInterpulation.varargin
    nargin = epsiInterpulation.nargin

    newData=zeros(len_,size(data,2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:2
    x=dot(linspace(data(1,1),data(end(),1),len_).T,10 ** 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:3
    d=350
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:5
    e=- 81.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:6
    a=3045
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:7
    b=12842
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:8
    c=1428
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:9
    newData[arange(),2]=e + (dot(b ** 2.0,(c ** 2 - (x - d) ** 2)) / ((c ** 2 - (x - d) ** 2) ** 2 + dot(a ** 2.0,(x - d) ** 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:10
    d=510
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:12
    e=3.47
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:13
    a=725
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:14
    b=638.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:15
    c=315
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:16
    newData[arange(),3]=e - multiply(multiply((x - d),a),b ** 2.0) / ((c ** 2 - (x - d) ** 2) ** 2 + dot(a ** 2.0,(x - d) ** 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:17
    newData[arange(),1]=x / 10 ** 9
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/epsiInterpulation.m:18
    return newData
    
if __name__ == '__main__':
    pass
    