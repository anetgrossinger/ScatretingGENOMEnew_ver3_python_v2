# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def lMode(xS=None,yS=None,zS=None,xD=None,yD=None,zD=None,xO=None,yO=None,zO=None,a=None,*args,**kwargs):
    varargin = lMode.varargin
    nargin = lMode.nargin

    #lMode Summary of this function goes here
#   xS ,yS zS, xD,yD,zD might be column vectors which discribs and source 
#   dipoles and sensors location (destination) .
#   xO ,yO ,zO The orientation vectors have the same dimentions as xS,
#   yS,zS
#   a is the size of the sphere.
#   G is result tensor.
    sLen=length(xS)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:9
    dLen=length(xD)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:10
    g11=calcG(concat([xS,yS,zS]),concat([xD,yD,zD]),a,concat([1,1]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:11
    g22=calcG(concat([xS,yS,zS]),concat([xD,yD,zD]),a,concat([2,2]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:12
    g33=calcG(concat([xS,yS,zS]),concat([xD,yD,zD]),a,concat([3,3]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:13
    g12=calcG(concat([xS,yS,zS]),concat([xD,yD,zD]),a,concat([1,2]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:14
    g23=calcG(concat([xS,yS,zS]),concat([xD,yD,zD]),a,concat([2,3]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:15
    g13=calcG(concat([xS,yS,zS]),concat([xD,yD,zD]),a,concat([1,3]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:16
    x=sum(multiply(g11,repmat(xO,1,dLen)) + multiply(g12,repmat(yO,1,dLen)) + multiply(g13,repmat(zO,1,dLen)),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:17
    
    y=sum(multiply(g12,repmat(xO,1,dLen)) + multiply(g22,repmat(yO,1,dLen)) + multiply(g23,repmat(zO,1,dLen)),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:18
    
    z=sum(multiply(g13,repmat(xO,1,dLen)) + multiply(g23,repmat(yO,1,dLen)) + multiply(g33,repmat(zO,1,dLen)),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:19
    
    G=concat([[x],[y],[z]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:21
    return x,y,z
    
if __name__ == '__main__':
    pass
    
    
@function
def calcG(xS=None,xD=None,a=None,ax=None,*args,**kwargs):
    varargin = calcG.varargin
    nargin = calcG.nargin

    x1=xS(arange(),ax(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:25
    y1=xS(arange(),ax(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:25
    x2=xD(arange(),ax(1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:26
    y2=xD(arange(),ax(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:26
    xSsq=sum(multiply(xS,xS),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:28
    xDsq=sum(multiply(xD,xD),2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:29
    diffX=bsxfun(minus,xS(arange(),1),xD(arange(),1).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:30
    diffY=bsxfun(minus,xS(arange(),2),xD(arange(),2).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:31
    diffZ=bsxfun(minus,xS(arange(),3),xD(arange(),3).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:32
    rsize=sqrt(diffX ** 2 + diffY ** 2 + diffZ ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:33
    xSxD=bsxfun(times,xS(arange(),1),xD(arange(),1).T) + bsxfun(times,xS(arange(),2),xD(arange(),2).T) + bsxfun(times,xS(arange(),3),xD(arange(),3).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:34
    G0=dot(1.0 / rsize ** 3,(ax(1) == ax(2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:36
    
    G1=multiply(dot(- 3,bsxfun(minus,x1,x2.T)),bsxfun(minus,y1,y2.T)) / rsize ** 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:37
    
    G2=multiply(- bsxfun(times,y1,x2.T),bsxfun(times,xSsq,xDsq.T))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:38
    G3=dot(3,bsxfun(times,xSsq,(multiply(x2,y2)).T)) - multiply(dot(4,bsxfun(times,y1,x2.T)),xSxD) + dot(3,bsxfun(times,multiply(x1,y1),xDsq.T)) - dot(bsxfun(times,xSsq,xDsq.T),(ax(1) == ax(2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:39
    G4=dot(- 3,bsxfun(times,x1,y2.T)) + dot(2,bsxfun(times,y1,x2.T)) + dot(dot(2,xSxD),(ax(1) == ax(2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:40
    G5=- (ax(1) == ax(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:41
    Gij=dot(G2,a) + dot(G3,a ** 3) + dot(G4,a ** 5) + dot(G5,a ** 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:42
    Gij=G0 + G1 + Gij / (sqrt(a ** 4 - dot(dot(2,a ** 2),xSxD) + bsxfun(times,xSsq,xDsq.T)) ** 5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/lMode.m:43
    return Gij
    
if __name__ == '__main__':
    pass
    