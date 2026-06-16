# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def rootsPrint(a=None,k=None,epsi=None,*args,**kwargs):
    varargin = rootsPrint.varargin
    nargin = rootsPrint.nargin

    #known problems 
#when ak<0.01 and l>9
#when n is small (just take larger n and use the relevant n values)
    if (nargin < 3):
        epsi=2.25
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:6
        lambda_=dot(600,10 ** - 9)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:7
        k=dot(2,pi) / lambda_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:8
        a=6 / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:9
    
    len_=100
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:11
    Nindx=sqrt(epsi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:12
    n=30
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:13
    l=15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:14
    saveSphr(l,n,a,k,Nindx,len_,'GEN')
    sphrG=loadSphr(l,n,a,k,Nindx,len_,'GEN')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/rootsPrint.m:16
    sphrG.Xnl_TE
    sphrG.Xnl_TM