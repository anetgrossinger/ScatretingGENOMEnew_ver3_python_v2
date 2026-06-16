# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def checkGreenPurcell(*args,**kwargs):
    varargin = checkGreenPurcell.varargin
    nargin = checkGreenPurcell.nargin

    lambda_=dot(6,10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:2
    k=dot(2,pi) / lambda_
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:4
    a=6 / k
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:5
    range_=copy(a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:6
    len_=50
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:7
    sourceOrientation=concat([1,1,1]) / sqrt(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:8
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:11
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:12
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:13
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:14
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:15
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:16
    G=greentensor(k,0,0,0,ravel(X),ravel(Y),ravel(Z))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:17
    
    N=sqrt(ravel(X) ** 2 + ravel(Y) ** 2 + ravel(Z) ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:19
    G[arange(),1]=multiply(G(arange(),1),concat([[ravel(X) / N],[ravel(Y) / N],[ravel(Z) / N]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:20
    G[arange(),2]=multiply(G(arange(),2),concat([[ravel(X) / N],[ravel(Y) / N],[ravel(Z) / N]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:21
    G[arange(),3]=multiply(G(arange(),3),concat([[ravel(X) / N],[ravel(Y) / N],[ravel(Z) / N]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:22
    vecG=sum(G,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:23
    E0=transpose(reshape(vecG,3,len_ ** 3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:24
    E0x=reshape(E0(arange(),1),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:25
    E0y=reshape(E0(arange(),2),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:26
    E0z=reshape(E0(arange(),3),len_,len_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:27
    #     E0 = transpose(reshape(vecG,3,length(r)));
#     E0sph = zeros(3,length(r));
#     for thIndx = 1:length(r)
#         #for phiIndx = 1:length(tmpPhi)
#             E0sph(:,thIndx) = cart2sphvec(transpose(E0(thIndx,:)),phi*180/pi,(pi/2-th)*180/pi);
#        # end
#     end
#     E0sph = transpose(E0sph);
#     EiPhi1 = E0sph(:,1);
#     EiTh1 = E0sph(:,2);
#     EiR1 = E0sph(:,3);
    Ns=sqrt(X ** 2 + Y ** 2 + Z ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:40
    res=multiply(E0x,X) / Ns + multiply(E0y,Y) / Ns + multiply(E0z,Z) / Ns
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/checks/checkGreenPurcell.m:41
    
    
    