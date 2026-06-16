# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotLMode(maxN=None,accN=None,maxL=None,accL=None,a=None,k=None,bg_Nindx=None,sphr_Nindx=None,len_=None,range_=None,saveMode=None,rD=None,dD=None,*args,**kwargs):
    varargin = plotLMode.varargin
    nargin = plotLMode.nargin

    c=physconst('LightSpeed')
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:2
    mu0=dot(dot(4,pi),10 ** - 7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:3
    epsi0=dot(8.854188,10 ** - 12)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:4
    xD,yD,zD=sph2cart(pi / 2 - rD(2),rD(3),rD(1),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:5
    oD=sph2cartvec(concat([[dD(2)],[dD(3)],[dD(1)]]),dot(rD(3),pi) / 180,dot((pi / 2 - rD(2)) / pi,180))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:6
    pow=17
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:7
    name='GEN'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:8
    sphr=loadSphr(maxL,maxN,a,k,sphr_Nindx,bg_Nindx,len_,name)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:9
    #[sphr,X,Y,Z,r,th,phi] = constructSystem(len,range,a,k);
## Relative Location Coefficients
# Add correction for dipole position
# If one inside - 1/k^2 * sum  E/(epsilon_m - epsilon_i) ->G  -> return
# G*orientation. this is what the loop already calculates.
# If both outside - 1/k^2 * sum  (epsilon_i - epsilon_b)*E/(epsilon_m - epsilon_i)/(epsilon_m - epsilon_b)
# If both inside - like 'both outside' with added mode
    
    # TODO - create structure in sphr that holds the shape and material
# properties in voxel form.
    L=createShape(range_,rD,sphr.a,'SPHERE',sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:20
    #L = isInsideShape(shape, dipoleR); #locationM is the matrix that holds coefficients. they are calculated for if both,neither or only one vector are inside the object (usually sphere).
#  1+L.*( (epsilon_i - epsilon_b)/(epsilon_m - epsilon_i) -1)
    if (sphr.a > rD(1)):
        L=logical_not(L)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:24
    
    x=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:26
    y=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:27
    z=linspace(- range_,range_,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:28
    X,Y,Z=meshgrid(x,y,z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:29
    phi,th,r=cart2sph(X,Y,Z,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:30
    th=pi / 2 - th
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:31
    ## Calc
    
    
    
    #lognitudinal mode
    Lx0,Ly0,Lz0=lMode(xD,yD,zD,ravel(X),ravel(Y),ravel(Z),oD(1),oD(2),oD(3),a,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:39
    ext=r >= a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:40
    factor1=dot(- 1 / 4 / pi / c / epsi0 / sphr.k / sphr.epi / sphr.ep,(sphr.ep - sphr.epi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:41
    Lx=dot(multiply(reshape(Lx0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:42
    Ly=dot(multiply(reshape(Ly0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:43
    Lz=dot(multiply(reshape(Lz0,len_,len_,len_),(logical_not(ext))),factor1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/scripts/plotLMode.m:44
    #       Lx = -1i*conj(Lx);
#       Ly = -1i*conj(Ly);
#       Lz = -1i*conj(Lz);
#        displayFields( real(Lx) , real(Ly) , real(Lz) ,X,Y,Z, accN,accL,1,0,0, 10^pow,'');
#        displayFields( imag(Lx) , imag(Ly) , imag(Lz) ,X,Y,Z, accN,accL,1,0,0, 10^pow,'');
    
    return Lx,Ly,Lz,X,Y,Z
    
if __name__ == '__main__':
    pass
    