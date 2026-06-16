# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def greentensor(k=None,xs=None,ys=None,zs=None,xp=None,yp=None,zp=None,*args,**kwargs):
    varargin = greentensor.varargin
    nargin = greentensor.nargin

    # Evaluates Green's tensor among collection of point-like scatterers
# or between one point and a collection of point-like scatterers
    
    # Provide 4 inputs in the first case or 7 inputs in the second
    
    # input coordinates are converted to column vectors
# units of k are inverse distance
    
    # convert inputs into column vectors
    xs=ravel(xs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:12
    ys=ravel(ys)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:12
    zs=ravel(zs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:12
    if nargin == 4:
        # evaluate separations between scatterers
        dist=squareform(pdist(concat([xs,ys,zs])))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:16
        sep[1]=xs - xs.T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:17
        sep[2]=ys - ys.T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:18
        sep[3]=zs - zs.T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:19
        dgl=logical(eye(length(xs)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:22
    else:
        if nargin == 7:
            # evaluate separations between point and scatterers
            dist=sqrt((xp - xs) ** 2 + (yp - ys) ** 2 + (zp - zs) ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:25
            sep[1]=xp - xs
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:26
            sep[2]=yp - ys
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:27
            sep[3]=zp - zs
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:28
            dgl=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:31
    
    # separation unit vectors
    for it in arange(1,3).reshape(-1):
        uvec[it]=sep[it] / dist
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:36
        uvec[it][dgl]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:37
    
    # construct Greens scalar matrix
    Gscal=exp(multiply(multiply(1j,k),dist)) / 4.0 / pi / dist
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:41
    Gscal[dgl]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:42
    # Greens tensor polynomial terms
    inv=1.0 / k / dist
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:45
    inv[dgl]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:46
    idfac=ones(size(inv)) + multiply(1j,inv) - inv ** 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:47
    dirfac=- ones(size(inv)) - multiply(3j,inv) + dot(3.0,inv ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:48
    # expand scalar components into tensor form
    Gscal=kron(Gscal,ones(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:51
    idfac=kron(idfac,eye(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:52
    dirfac=kron(dirfac,ones(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:53
    # expand vector components into tensor form
    dirten=zeros(size(Gscal))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:56
    for row in arange(1,3).reshape(-1):
        for col in arange(1,3).reshape(-1):
            pos=zeros(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:59
            pos[row,col]=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:60
            dirten=dirten + kron(multiply(uvec[row],uvec[col]),pos)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:61
    
    # assemble Green's tensor
    Gten=multiply(Gscal,(idfac + multiply(dirfac,dirten)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/greentensor.m:66