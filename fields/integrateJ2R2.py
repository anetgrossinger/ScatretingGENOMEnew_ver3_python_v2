# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def integrateJ2R2(maxL=None,a=None,coeff1=None,coeff2=None,*args,**kwargs):
    varargin = integrateJ2R2.varargin
    nargin = integrateJ2R2.nargin

    #integrateJ2R2 from Mathmatica 
# l - bessel index number
# a - radius of sphere (for integration)
# coeff1 - length coefficient (k*sqrt(epsilon))
# coeff2 - second length coefficient for the second bessel function
    l=transpose(arange(1,maxL))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrateJ2R2.m:7
    fac=multiply(a,pi) / 4.0 / sqrt(multiply(coeff1,coeff2)) / (coeff1 ** 2 - coeff2 ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrateJ2R2.m:8
    
    #            coeff1.*besselj(-(1/2) + l, a.*coeff1).* besselj(1/2 + l, a.*coeff2));
    res=multiply(fac,(multiply(multiply(coeff2,besselj(1 / 2 + l,multiply(a,coeff1))),(besselj(- (1 / 2) + l,multiply(a,coeff2)) - besselj((3 / 2) + l,multiply(a,coeff2)))) + multiply(multiply(coeff1,besselj(1 / 2 + l,multiply(a,coeff2))),(besselj((3 / 2) + l,multiply(a,coeff1)) - besselj(- (1 / 2) + l,multiply(a,coeff1))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/integrateJ2R2.m:11
    return res
    
if __name__ == '__main__':
    pass
    
    # if l1 == l2
# else
#     res = 2.^(-3 - l1 - l2).* a.^(3 + l1 + l2).*pi.* gamma(2 + l1 + l2).*...
#         gamma(1/2 *(3 + l1 + l2)) .* hypergeom([1/2 *(2 + l1 + l2),1/2 *(3 + l1 + l2), 1/2 *(3 + l1 + l2)],...
#             [3/2 + l1, 1/2 *(5 + l1 + l2), 3/2 + l2, 2 + l1 + l2],-a.^2);
# end
    