# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def adaptfft(m=None,y=None,idxQ=None,*args,**kwargs):
    varargin = adaptfft.varargin
    nargin = adaptfft.nargin

    # evaluates moments using preexisting function evaluations from adaptsimp
    
    # initial values
    Q=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:6
    p=(arange(1,m)).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:6
    # integration interval must be [0 1]: extract spacing
    t=linspace(0,1,length(y[1]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:9
    dx=t(5) - t(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:10
    # initialize interval boundaries and values
    A=t(arange(1,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:13
    yA=y[1](arange(1,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:13
    B=t(arange(5,end(),4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:14
    yB=y[1](arange(5,end(),4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:14
    M=t(arange(3,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:15
    yM=y[1](arange(3,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:15
    L=t(arange(2,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:16
    yL=y[1](arange(2,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:16
    R=t(arange(4,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:17
    yR=y[1](arange(4,end() - 1,4))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:17
    for k in arange(1,length(y)).reshape(-1):
        if logical_not(isempty(idxQ[k])):
            # evaluate exponents
            exptA=bsxfun(power,exp(multiply(multiply(2j,pi),A(idxQ[k]))),p)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:22
            exptB=bsxfun(power,exp(multiply(multiply(2j,pi),B(idxQ[k]))),p)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:23
            exptM=bsxfun(power,exp(multiply(multiply(2j,pi),M(idxQ[k]))),p)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:24
            exptL=bsxfun(power,exp(multiply(multiply(2j,pi),L(idxQ[k]))),p)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:25
            exptR=bsxfun(power,exp(multiply(multiply(2j,pi),R(idxQ[k]))),p)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:26
            Q1=multiply(dx / 6,(bsxfun(times,exptA,yA(idxQ[k])) + dot(4.0,bsxfun(times,exptM,yM(idxQ[k]))) + bsxfun(times,exptB,yB(idxQ[k]))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:29
            Q2=multiply(dx / 12,(bsxfun(times,exptA,yA(idxQ[k])) + bsxfun(times,exptL,dot(4.0,yL(idxQ[k]))) + bsxfun(times,exptM,dot(2.0,yM(idxQ[k]))) + bsxfun(times,exptR,dot(4.0,yR(idxQ[k]))) + bsxfun(times,exptB,yB(idxQ[k]))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:34
            diffQ=Q2 - Q1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:42
            Q=Q + sum(Q2 + diffQ / 15,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:45
        if k == length(y):
            break
        # extract intervals that did not fulfill termination criterion
        idx=setdiff(arange(1,length(A)),idxQ[k])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:51
        tk=zeros(1,dot(2,length(idx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:54
        tk[arange(1,end(),2)]=A(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:55
        tk[arange(2,end(),2)]=M(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:55
        A=copy(tk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:55
        tk[arange(1,end(),2)]=M(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:56
        tk[arange(2,end(),2)]=B(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:56
        B=copy(tk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:56
        tk[arange(1,end(),2)]=L(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:57
        tk[arange(2,end(),2)]=R(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:57
        M=copy(tk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:57
        yk=zeros(1,dot(2,length(idx)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:60
        yk[arange(1,end(),2)]=yA(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:61
        yk[arange(2,end(),2)]=yM(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:61
        yA=copy(yk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:61
        yk[arange(1,end(),2)]=yM(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:62
        yk[arange(2,end(),2)]=yB(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:62
        yB=copy(yk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:62
        yk[arange(1,end(),2)]=yL(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:63
        yk[arange(2,end(),2)]=yR(idx)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:63
        yM=copy(yk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:63
        dx=dx / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:66
        L=(A + dx / 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:69
        R=(A + dot(3 / 4,dx))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:69
        yL=y[k + 1](arange(1,end() / 2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:72
        yR=y[k + 1](arange(end() / 2 + 1,end()))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:72
    
    # row vector output
    Q=Q.T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/adaptfft.m:76