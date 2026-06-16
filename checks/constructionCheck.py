# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def constructionCheck(l=None,m=None,a=None,k=None,mode=None,*args,**kwargs):
    varargin = constructionCheck.varargin
    nargin = constructionCheck.nargin

    Nindx=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:2
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:3
    range_=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:4
    maxN=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:5
    #close all
    sphr,X,Y,Z,r,th,phi=constructSystem(len_,range_,a,k,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:7
    sphr.ordersN = copy(30)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:8
    sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:9
    epiNL_TE,epiNL_TM=calcEpiNL(sphr,10,true,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:10
    if (mode == 'E'):
        funcR,funcTh,funcPhi=TEFieldNew(r,th,phi,sphr,ones(l,1),1,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:12
    else:
        funcR,funcTh,funcPhi=TMFieldNew(r,th,phi,sphr,ones(l,1),1,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:14
    
    resR=zeros(size(r))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:16
    resTh=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:17
    resPhi=zeros(size(phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:18
    for n in arange(1,maxN).reshape(-1):
        if (mode == 'E'):
            R,Th,Phi=TEFieldNew(r,th,phi,sphr,epiNL_TE,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:21
            normCoeff=normalizationCoeffCalc(l,sphr,epiNL_TE(l,n),mode)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:22
            intTETE=dot(integrationTETE(1,l,sphr.a,1,epiNL_TE(l,n) / sphr.a),normalizationCoeffCalc(l,sphr,1,mode))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:23
        else:
            R,Th,Phi=TMFieldNew(r,th,phi,sphr,epiNL_TM,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:25
            normCoeff=normalizationCoeffCalc(l,sphr,epiNL_TM(l,n),mode)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:26
            intTETE=dot(dot(1 / epiNL_TM(l,n),integrationTMTM(1,l,sphr.a,1,epiNL_TM(l,n) / sphr.a)),normalizationCoeffCalc(l,sphr,1,mode))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:27
        resR=resR + dot(dot(normCoeff,intTETE),R)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:30
        resTh=resTh + dot(dot(normCoeff,intTETE),Th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:31
        resPhi=resPhi + dot(dot(normCoeff,intTETE),Phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:32
    
    close_('all')
    ext=r > sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:35
    diffTh=multiply(resTh / funcTh,(logical_not(ext)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:36
    diffPhi=multiply(resPhi / funcPhi,(logical_not(ext)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/constructionCheck.m:37
    displayFields(real(funcR),real(funcTh),real(funcPhi),X,Y,Z,maxN,l,m,0,1,0)
    displayFields(real(resR),real(resTh),real(resPhi),X,Y,Z,maxN,l,m,0,2,0)
    return diffTh,diffPhi
    
if __name__ == '__main__':
    pass
    