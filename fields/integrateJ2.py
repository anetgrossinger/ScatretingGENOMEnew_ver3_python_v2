# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integrateJ2(l=None,a=None,coeff1=None,coeff2=None,*args,**kwargs):
    varargin = integrateJ2.varargin
    nargin = integrateJ2.nargin

    res=(multiply(multiply(coeff1,psi(l,multiply(coeff1,a))),psitag(l,multiply(coeff2,a))) - multiply(multiply(coeff2,psi(l,multiply(coeff2,a))),psitag(l,multiply(coeff1,a)))) / coeff1 / coeff2 / (coeff1 ** 2 - coeff2 ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrateJ2.m:2
    #x=linspace(a/h,a,h);
    #res = zeros(maxL,1);
    #for l = 1:maxL
    #    res = trapz(x,SphericalBesselJ(l,x*coeff1).^2);
    #end
        #I2 = fac.*(coeff1.*besselj(-(1/2) + l, a.*coeff2).* besselj(1/2 + l, a.*coeff1) - ...
    #        coeff2.*besselj(-(1/2) + l, a.*coeff1).* besselj(1/2 + l, a.*coeff2) + ...
    #        (coeff1.^2-coeff2.^2)/coeff1/coeff2/a.*besselj((1/2) + l, a.*coeff1).* besselj(1/2 + l, a.*coeff2)) +...
    #        coeff2.*besselj((3/2) + l, a.*coeff1).* besselj(1/2 + l, a.*coeff2) - ...
    #        coeff1.*besselj((1/2) + l, a.*coeff1).* besselj(3/2 + l, a.*coeff2)
    
    return res
    
if __name__ == '__main__':
    pass
    
    # if l1 == l2
# else
#     res = 2.^(-3 - l1 - l2).* a.^(3 + l1 + l2).*pi.* gamma(2 + l1 + l2).*...
#         gamma(1/2 *(3 + l1 + l2)) .* hypergeom([1/2 *(2 + l1 + l2),1/2 *(3 + l1 + l2), 1/2 *(3 + l1 + l2)],...
#             [3/2 + l1, 1/2 *(5 + l1 + l2), 3/2 + l2, 2 + l1 + l2],-a.^2);
# end
    
    
@function
def psi(n=None,p=None,*args,**kwargs):
    varargin = psi.varargin
    nargin = psi.nargin

    res=multiply(p,SphericalBesselJ(n,p))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrateJ2.m:24
    return res
    
if __name__ == '__main__':
    pass
    
    
@function
def psitag(n=None,p=None,*args,**kwargs):
    varargin = psitag.varargin
    nargin = psitag.nargin

    res=SphericalBesselJ(n,p) + multiply(dot(0.5,p),(- (SphericalBesselJ(n,p) / p) + SphericalBesselJ(- 1 + n,p) - SphericalBesselJ(1 + n,p)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrateJ2.m:28
    return res
    
if __name__ == '__main__':
    pass
    