# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def legendreP(l=None,m=None,x=None,*args,**kwargs):
    varargin = legendreP.varargin
    nargin = legendreP.nargin

    # Calculate the Associated Legendre polynomials. Speed is obtained by
# direct calculation of polynomial coefficients rather than recursion.
# Polynomial coefficients can increase in magnitude very quickly with
# polynomial degree, leading to decreased accuracy (estimated by err return
# parameter). If you need higher degrees for the polynomials, use
# recursion-based algorithms.
    
    # If called with two return values, the second is a scalar, estimating the
# error, based on worst case scenario and the significant digits. Error is
# based on the largest polynomial coefficient and machine error, "eps"
# maxcf is used to store the largest polynomial coefficient If there are
# only two input arguments, the second argument is x, and m defaults to 0;
# then legendreP is the Legendre polynomial of degree m
    if (nargin == 2):
        x=copy(m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:17
        clear('m')
        m=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:19
    
    #Some basic error checking of parameters
    
    # Definition states that if |m|>l, the polynomial is 0; so set to 0 rather
# than return an error. Some algorithms depend on this behaviour. Note that
# the original definition requires 0<=m<=l
    if (abs(m) > abs(l)):
        p=zeros(size(x))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:28
        err=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:28
        return p,err
    
    # Definition for l<0
    if (l < 0):
        l=- l - 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:31
    
    # For m<0, polynomials are proportional to those with m>0, cfnm is the
# proportionality coefficient
    cfnm=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:35
    if (m < 0):
        m=- m
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:37
        cfnm=dot((- 1) ** m,factorial(l - m)) / factorial(l + m)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:38
    
    # Calculate coef of maximum degree in x from the explicit analytical
# formula
    cl=dot(dot((- 1) ** m,cfnm),factorial(dot(2,l))) / (dot(dot((2 ** l),factorial(l)),factorial(l - m)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:45
    maxcf=abs(cl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:46
    #fprintf('Coef is #.16f\n',cl);
    px=l - m
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:48
    # Power of x changes from one term to the next by 2. Also needed for
# sqrt(1-x^2).
    x2=multiply(x,x)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:52
    # Calculate efficiently P_l^m (x)/sqrt(1-x^2)^(m/2) - that is, only the
# polynomial part. At least one coefficient is guaranteed to exist - there
# is no null Legendre polynomial.
    p=dot(cl,ones(size(x)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:58
    for j in arange(l - 1,0,- 1).reshape(-1):
        # just exit the loop
        if (px < 2):
            break
        # by x2 and add it. Calculate the current coefficient
        cl=dot(dot(- (j + j + 2 - l - m),(j + j + 1 - l - m)) / (dot(dot(2,(j + j + 1)),(l - j))),cl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:66
        if (maxcf < abs(cl)):
            maxcf=abs(cl)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:68
        # ...and add to the polynomial
        p=multiply(p,x2) + cl
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:71
        # to the newly added coefficient
        px=px - 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:74
    
    # Estimate the error
    err=dot(maxcf,eps)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:77
    #fprintf('Coef is #.16f, err #.16f\n',maxcf, err);
    
    # Now we're done adding coefficients. However, if the exponent of x
# corresponding to the last added coefficient is 1 (polynomial is odd),
# multiply the polynomial by x
    if (px == 1):
        p=multiply(p,x)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:83
    
    # All that's left is to multiply the whole thing with sqrt(1-x^2)^(m/2). No
# further calculations are needed if m=0.
    if (m == 0):
        return p,err
    
    x2=1 - x2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:89
    #First, multiply by the integer part of m/2
    for j in arange(1,floor(m / 2)).reshape(-1):
        p=multiply(p,x2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:91
    
    #If m is odd, there is an additional factor sqrt(1-x^2)
    if (m != dot(2,floor(m / 2))):
        p=multiply(p,sqrt(x2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:93
    
    # Finally, the polynomials are not defined for |x|>1. If you do not need
# this behaviour, comment the following line
    p[abs(x) > 1]=NaN
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/legendrePlm.m:97
    # Done.