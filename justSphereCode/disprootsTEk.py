# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def disprootsTEk(sphr=None,nroots=None,*args,**kwargs):
    varargin = disprootsTEk.varargin
    nargin = disprootsTEk.nargin

    # Finds roots of the sphrinder dispersion relation using argument principle method
    
    # Usage
# roots = disprootsepi(sphr, nroots)
# [roots, sings, cen, rad] = disprootsepi(sphr, nroots)
    
    # Inputs
# sphr - structure containing sphrinder parameters
# nroots - number of roots desired, beginning from fundamental
    
    # Outputs
# roots - locations of roots
# sings - (optional) locations of singularities of dispersion relation
# cen - (optional) centers of contours
# rad - (optianal) radii of contours
    
    # number of contours
# each singularity known to have 2 roots nearby
    ncntrs=ceil(nroots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:21
    # get zero of J, corresponds to kperpi*a
    jzero=besselzero(sphr.orders + 0.5,max(4,ncntrs + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:24
    # calculate corresponding epsilon
#epis = ((jzero./sphr.a).^2 + sphr.beta.^2)./sphr.k.^2./sphr.mui;
    epis=copy(jzero)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:27
    
    # find plasmonic root
    trustr=copy(realmax)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:29
    #kperp = sqrt(sphr.k.^2.*sphr.ep.*sphr.mu - sphr.beta.^2); #alpha c
    kperp=dot(sphr.k,sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:31
    proot=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:33
    # integration contours: avoid plasmonic root if necessary
    rad,cen=contours(epis,proot,sphr.orders,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:36
    # recalculate number of contours necessary
    ncntrs=copy(nroots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:39
    
    droots=zeros(concat([1,ncntrs]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:40
    # root search by contours centered on singularities
    for k in arange(1,ncntrs).reshape(-1):
        droots[concat([k,k + 1])]=search(sphr,epis,concat([proot,droots(arange(1,k - 1))]),cen(k),rad(k))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:44
    
    # check for reality
    roots=copy(droots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:48
    
    if all(abs(imag(roots) / real(roots)) < eps):
        roots=real(roots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:50
    
    # sort roots
    __,order=sort(real(roots),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:54
    roots=roots(order)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:55
    # exclude unwanted roots
    roots=roots(arange(1,nroots))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:58
    
@function
def contours(sings=None,proot=None,l=None,*args,**kwargs):
    varargin = contours.varargin
    nargin = contours.nargin

    # lower boundary is 3/4 distance to next lower singularity
    dz=diff(concat([0,abs(sings),abs(sings(end()))]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:62
    temp=dz(arange(1,end() - 1)) + dz(arange(2,end()))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:63
    cen=concat([0,sings(arange(1,end() - 1))]) + temp / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:65
    rad=dot(temp / 2,3) / 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:66
    
@function
def search(sphr=None,sing=None,proot=None,cen=None,rad=None,*args,**kwargs):
    varargin = search.varargin
    nargin = search.nargin

    # course contour parameters
    crstol=1e-05
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:70
    conbuffer=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:71
    # fine contour parameters
    fintol=1e-10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:74
    sdistlim=dot(1000.0,crstol)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:75
    fconsize=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:76
    # newton-raphson parameters
    trustr=10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:79
    # detect if known roots are close to contour
# use only after first contour
    if length(proot) > 1:
        nearc=abs(abs(cen - proot) - rad) < conbuffer
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:84
        if any(nearc):
            # existing contour
            llim=cen - rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:89
            ulim=cen + rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:89
            buffroot=min(proot(nearc))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:92
            lroot=max(sing(sing < buffroot))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:93
            llim=(buffroot + lroot) / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:94
            cen=(ulim + llim) / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:95
            rad=(ulim - llim) / 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:95
    
    # detect singularities in contour
    incs=abs(cen - sing) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:100
    sings=sing(incs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:102
    #detect previous roots in large contour
    incp=abs(cen - proot) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:106
    proots=proot(incp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:107
    # large course contour to include at least two roots
    phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:110
    obl=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:110
    roots=apm(sphrdispepinewtTEk,cen,rad,obl,phi,sings,proots,crstol,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:111
    roots=sort(roots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:112
    # test if roots are close to central singularity
#sdist = abs(sings(end)-roots)/abs(sings(end));
#csing = sdist < sdistlim;
    
    # return two roots
    if (length(roots) > 0):
        roots[1]=newton(sphrdispepinewtTEk,roots(1),trustr,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTEk.m:121
    else:
        roots
    