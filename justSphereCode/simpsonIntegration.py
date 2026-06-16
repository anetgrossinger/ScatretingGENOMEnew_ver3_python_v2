# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def simpsonIntegration(fn=None,a=None,b=None,iny=None,tol=None,varargin=None,*args,**kwargs):
    varargin = simpsonIntegration.varargin
    nargin = simpsonIntegration.nargin

    #simpson numerical integration
# default values
    dtol=1e-08
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:4
    initparts=8
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:4
    maxloops=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:4
    # test input args
    if nargin < 5 or isempty(tol):
        tol=copy(dtol)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:8
    
    # initial values, termination constant (incl. quadr factor 15)
    Q=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:12
    tol=dot(15,tol)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:13
    poleWarning=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:14
    # initial evaluation points or use supplied values
    if nargin >= 4 and logical_not(isempty(iny)):
        t=linspace(a,b,length(iny))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:18
        y[1]=iny
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:19
    else:
        t=linspace(a,b,dot(4,initparts) + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:21
        y[1]=fn(t,varargin[arange()])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:22
    
    # initial interval
    dx=t(5) - t(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:26
    # poles at initial points
    if logical_not(isempty(find(logical_not(isfinite(max(abs(y[1]))))))):
        poleWarning=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:29
    
    # initialize interval boundaries and values
    A=t(arange(1,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:32
    yA=y[1](arange(1,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:32
    B=t(arange(5,end(),4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:33
    yB=y[1](arange(5,end(),4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:33
    M=t(arange(3,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:34
    yM=y[1](arange(3,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:34
    L=t(arange(2,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:35
    yL=y[1](arange(2,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:35
    R=t(arange(4,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:36
    yR=y[1](arange(4,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:36
    for k in arange(1,maxloops).reshape(-1):
        # Simpson formulas (on course and fine grid)
        Q1=multiply(dx / 6,(yA + dot(4.0,yM) + yB))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:40
        Q2=multiply(dx / 12,(yA + dot(4.0,yL) + dot(2.0,yM) + dot(4.0,yR) + yB))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:41
        diffQ=Q2 - Q1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:44
        diffQ[find(isnan(diffQ))]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:44
        idx=find(abs(diffQ) > tol)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:47
        idxQ[k]=setdiff(arange(1,length(A)),idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:50
        if isempty(idx):
            Q=Q + sum(Q2 + diffQ / 15)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:54
            break
        else:
            if k == maxloops:
                Q=Q + sum(Q2 + diffQ / 15)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:57
                warning('Matlab:adaptsimp:MaxResolution',concat(['Maximum number of iterations, ',num2str(maxloops),', reached.']))
                break
        # update quadrature value
        Q=Q + sum(Q2(idxQ[k]) + diffQ(idxQ[k]) / 15)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:64
        tk=zeros(1,dot(2,length(idx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:67
        tk[arange(1,end(),2)]=A(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:68
        tk[arange(2,end(),2)]=M(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:68
        A=copy(tk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:68
        tk[arange(1,end(),2)]=M(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:69
        tk[arange(2,end(),2)]=B(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:69
        B=copy(tk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:69
        tk[arange(1,end(),2)]=L(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:70
        tk[arange(2,end(),2)]=R(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:70
        M=copy(tk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:70
        yk=zeros(1,dot(2,length(idx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:73
        yk[arange(1,end(),2)]=yA(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:74
        yk[arange(2,end(),2)]=yM(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:74
        yA=copy(yk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:74
        yk[arange(1,end(),2)]=yM(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:75
        yk[arange(2,end(),2)]=yB(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:75
        yB=copy(yk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:75
        yk[arange(1,end(),2)]=yL(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:76
        yk[arange(2,end(),2)]=yR(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:76
        yM=copy(yk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:76
        dx=dx / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:79
        L=(A + dx / 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:82
        R=(A + dot(3 / 4,dx))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:82
        t=concat([L,R])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:85
        y[k + 1]=fn(t)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:86
        if logical_not(isempty(find(logical_not(isfinite(max(abs(y[k + 1]))))))):
            poleWarning=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:89
        # assign new values to yD and yE
        yL=y[k + 1](arange(1,end() / 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:92
        yR=y[k + 1](arange(end() / 2 + 1,end()))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/simpsonIntegration.m:92
    
    #evals = length([y{:}])
    
    if poleWarning:
        warning('Matlab:adaptsimp:PoleDetection','A detection of a pole; singularity likely.')
    