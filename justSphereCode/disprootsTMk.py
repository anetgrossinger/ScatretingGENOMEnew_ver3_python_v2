# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def disprootsTMk(sphr=None,nroots=None,*args,**kwargs):
    varargin = disprootsTMk.varargin
    nargin = disprootsTMk.nargin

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
    
    ncntrs=ceil(nroots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:21
    #sphr.orders =9;
# get zero of J, corresponds to kperpi*a
    jzero=besselzero(sphr.orders + 0.5,max(4,ncntrs + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:24
    # calculate corresponding epsilon
#epis = ((jzero./sphr.a).^2 + sphr.beta.^2)./sphr.k.^2./sphr.mui;
    epis=copy(jzero)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:27
    # find plasmonic root
    trustr=copy(realmax)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:29
    #kperp = sqrt(sphr.k.^2.*sphr.ep.*sphr.mu - sphr.beta.^2); #alpha c
    kperp=dot(sphr.k,sqrt(sphr.ep))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:31
    proot=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:32
    #roots = apm(@sphrdispepinewtTM, 0, pi/2, 1, 0, 2, proot, 1e-5, sphr);
#roots = sort(roots);
    
    # return two roots
#if(length(roots)>0)
# if(sphr.orders ==4)
#     alpha = pi/4*exp(-sphr.k*sphr.a/2);
# else
#l  = sphr.orders;
    ak=dot(sphr.a,kperp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:44
    # alpha = exp(-atan2(l+1,ak)*1i);
# # end
# if(l>ak)
#     coeff = (1.5^(l+1)-(l+1))*exp(-(ak-l)^2*(l+1))+l+1;
# else
#     coeff = (1.5^(l+1))*exp(-(ak-l)^2/2/ak^2);
# end
# if(ak<=1)
#     proot(1:2) = newton(@sphrdispepinewtTM, [(alpha-1)*ak,alpha*ak], trustr, sphr); #roots(1:2)
# else
#     proot(1:2) = newton(@sphrdispepinewtTM, [(alpha-1)*coeff,alpha*coeff], trustr, sphr); #roots(1:2)
# end
    #roots(2) = newton(@sphrdispepinewtTM, , trustr, sphr);
#end
    
    # integration contours: avoid plasmonic root if necessary
    rad,cen=contours(epis,proot,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:64
    # recalculate number of contours necessary
    ncntrs=copy(nroots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:67
    
    droots=zeros(concat([1,ncntrs]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:68
    #droots(1) = proot(2);
    delta=10 ** - 8
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:70
    # root search by contours centered on singularities
#l  = sphr.orders
    for k in arange(2,ncntrs).reshape(-1):
        res=search(sphr,epis,droots(arange(2,k - 1)),cen(k - 1),rad(k - 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:75
        droots[k]=min(res)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:76
        if (length(res) > 1):
            droots[1]=max(res)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:78
    
    res=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:81
    if (sum(abs(droots - droots(1)) < delta) > 1 or droots(1) == 0):
        #double root
        if (ak > 0.5):
            res=searchPlasmonic(sphr,epis,droots(arange(2,end())),dot((ak - dot(1j,ak)),1.01),dot(ak,sqrt(2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:86
        else:
            #when ak<0.1 there is a problem when l>9;
            res=searchPlasmonic(sphr,epis,droots(arange(2,end())),dot(- (dot(1j,ak)),1.01),ak)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:89
    
    #no need to sort if using more than one radial mode
    if (logical_not(isempty(res))):
        droots[1]=res(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:95
        roots=copy(droots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:96
        __,order=sort(real(roots(arange(2,end()))),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:98
        roots[arange(2,end())]=roots(order + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:99
        roots[arange(2,end())]=roots(arange(2,nroots))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:102
    else:
        roots=copy(droots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:104
        __,order=sort(real(roots),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:106
        roots[arange(1,end())]=roots(arange(1,nroots))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:109
    
    #[proot droots];
# if all(abs(imag(roots)./real(roots)) < eps)
#   roots = real(roots);
# end
    
    
@function
def contours(sings=None,proot=None,*args,**kwargs):
    varargin = contours.varargin
    nargin = contours.nargin

    # lower boundary is 3/4 distance to next lower singularity
    dz=diff(concat([sings(1) / 2,abs(sings)]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:120
    cen=sings - 1j
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:122
    rad=dz / 2 + 0.1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:123
    
@function
def search(sphr=None,sing=None,proot=None,cen=None,rad=None,*args,**kwargs):
    varargin = search.varargin
    nargin = search.nargin

    # course contour parameters
    crstol=1e-05
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:127
    conbuffer=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:128
    # fine contour parameters
    fintol=1e-10
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:131
    sdistlim=dot(1000.0,crstol)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:132
    fconsize=1.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:133
    # newton-raphson parameters
    trustr=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:136
    
    # use only after first contour
# if length(proot) > 1
#   nearc = abs(abs(cen-proot)-rad) < conbuffer;
# 
#   # adjust contour
#   if any(nearc)
#     # existing contour
#     llim = cen-rad; ulim = cen+rad;
# 
#     # new contour bisects root and next lowest contour
#     buffroot = min(proot(nearc));
#     lroot = max(sing(sing < buffroot));
#     llim = (buffroot+lroot)/2;
#     cen = (ulim+llim)/2; rad = (ulim-llim)/2;
#   end
# end
    
    # detect singularities in contour
    incs=abs(cen - sing) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:157
    sings=sing(incs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:159
    #detect previous roots in large contour
    incp=abs(cen - proot) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:162
    proots=proot(incp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:163
    # large course contour to include at least two roots
    phi=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:166
    obl=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:166
    roots=apm(sphrdispepinewtTMk,cen,rad,obl,phi,sings,proots,crstol,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:168
    while (isempty(roots)):

        rad=dot(rad,1.1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:170
        incp=abs(cen - proot) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:171
        proots=proot(incp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:172
        roots=apm(sphrdispepinewtTMk,cen,rad,obl,phi,sings,proots,crstol,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:173

    
    #if(~isempty(roots))
    res=copy(roots)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:176
    for indx in arange(1,length(roots)).reshape(-1):
        res[indx]=newton(sphrdispepinewtTM,roots(indx),trustr,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:178
    
    #else
 #   roots = sort(roots);
 #   if(abs(proots(end)-roots(1))<0.01)
 #       res = newton(@sphrdispepinewtTM, roots(2), trustr, sphr); #roots(1:2); 
 #   else
 #       res = newton(@sphrdispepinewtTM, roots(1), trustr, sphr); #roots(1:2);
 #   end    # return two roots
#end
    
    
@function
def searchPlasmonic(sphr=None,sing=None,proot=None,cen=None,rad=None,*args,**kwargs):
    varargin = searchPlasmonic.varargin
    nargin = searchPlasmonic.nargin

    # course contour parameters
    crstol=1e-05
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:191
    # newton-raphson parameters
    trustr=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:195
    # detect singularities in contour
    incs=abs(cen - sing) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:198
    sings=sing(incs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:200
    #detect previous roots in large contour
    incp=abs(cen - proot) < rad
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:203
    proots=proot(incp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:204
    res=apm(sphrdispepinewtTMk,cen,rad,1,0,sings,proots,crstol,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:206
    if (logical_not(isempty(res))):
        res=newton(sphrdispepinewtTMk,res,trustr,sphr)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/disprootsTMk.m:208
    