# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def ComsolLoad(filename=None,mode=None,len_=None,s=None,*args,**kwargs):
    varargin = ComsolLoad.varargin
    nargin = ComsolLoad.nargin

    Fx1=load(sprintf('%sx_%s.txt',filename,mode))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:2
    Fy1=load(sprintf('%sy_%s.txt',filename,mode))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:3
    Fz1=load(sprintf('%sz_%s.txt',filename,mode))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:4
    Fx2=reshape(Fx1(arange(),4),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:6
    Fy2=reshape(Fy1(arange(),4),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:7
    Fz2=reshape(Fz1(arange(),4),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:8
    brdr=(len_ - s) / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:10
    Fx=zeros(s,s,s)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:11
    Fy=zeros(s,s,s)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:12
    Fz=zeros(s,s,s)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:13
    for q in arange((brdr + 1),(brdr + s)).reshape(-1):
        Fx[arange(),arange(),q - brdr]=transpose(Fx2(arange((brdr + 1),(brdr + s)),arange((brdr + 1),(brdr + s)),q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:15
        Fy[arange(),arange(),q - brdr]=transpose(Fy2(arange((brdr + 1),(brdr + s)),arange((brdr + 1),(brdr + s)),q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:16
        Fz[arange(),arange(),q - brdr]=transpose(Fz2(arange((brdr + 1),(brdr + s)),arange((brdr + 1),(brdr + s)),q))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/ComsolLoad.m:17
    
    #     Fx = Fx2(22:79,22:79,22:79);
#      Fy = Fy2(22:79,22:79,22:79);
#       Fz = Fz2(22:79,22:79,22:79);
    return Fx,Fy,Fz
    
if __name__ == '__main__':
    pass
    