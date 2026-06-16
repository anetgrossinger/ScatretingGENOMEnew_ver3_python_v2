# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Purcellrate1(sphr=None,dD=None,rD=None,*args,**kwargs):
    varargin = Purcellrate1.varargin
    nargin = Purcellrate1.nargin

    minL=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:2
    minN=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:3
    acL=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:4
    
    acN=3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:5
    
    #Z = X*0;
    Xnl_TE=sphr.Xnl_TE
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:7
    Xnl_TM=sphr.Xnl_TM
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:8
    res=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:9
    JrD=dD(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:10
    JthD=dD(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:11
    JphiD=dD(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:12
    coeffTE=(sphr.epi - sphr.ep) / ((Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.epi) / ((Xnl_TE / sphr.a / sphr.k) ** 2 - sphr.ep) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:14
    coeffTM=(sphr.epi - sphr.ep) / ((Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.epi) / ((Xnl_TM / sphr.a / sphr.k) ** 2 - sphr.ep) / sphr.k ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:15
    
    #cd('../GENOMEcalc');
    for n in arange(minN,acN).reshape(-1):
        #  l = acL;
        for l in arange(minL,acL).reshape(-1):
            for m in arange(- l,l).reshape(-1):
                #[Radj, Thadj,Phiadj] = TEFieldNewAdj(r,th,phi,sphr,n,l,m);
                Radj,Thadj,Phiadj=TEFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:24
                R,Th,Phi=TEFieldNew(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:26
                #change back to J*A
                intRes=multiply((dot(JrD,Radj) + dot(JthD,Thadj) + dot(JphiD,Phiadj)),(dot(conj(JrD),R) + dot(conj(JthD),Th) + dot(conj(JphiD),Phi)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:30
                #intRes = dot(sph2cartvec(vec,posPhi*180/pi,(pi/2-posTh)*180/pi),sourceOrientation);
                res=res + dot(intRes,coeffTE(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:34
                Radj,Thadj,Phiadj=TMFieldNewAdj(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:36
                R,Th,Phi=TMFieldNew(rD(1),rD(2),rD(3),sphr,n,l,m,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:38
                intRes=multiply((dot(JrD,Radj) + dot(JthD,Thadj) + dot(JphiD,Phiadj)),(dot(conj(JrD),R) + dot(conj(JthD),Th) + dot(conj(JphiD),Phi)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:39
                res=res + dot(intRes,coeffTM(l,n))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:40
    
    res=dot(dot(imag(res) / (dot(sphr.k,sqrt(sphr.ep))),pi),6) / (dot(transpose(dD),dD)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/Purcellrate1.m:44
    
    return res
    
if __name__ == '__main__':
    pass
    