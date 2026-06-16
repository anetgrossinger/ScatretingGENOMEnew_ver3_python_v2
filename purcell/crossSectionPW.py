# Generated with SMOP  0.41
from libsmop import *
# 

    #implements equation 4.61 from Bohern Haffman
    
@function
def crossSectionPW(sphr=None,lmin=None,lmax=None,*args,**kwargs):
    varargin = crossSectionPW.varargin
    nargin = crossSectionPW.nargin

    res=dot(dot(2,pi),sum(multiply((dot(2,(arange(lmin,lmax)).T) + 1),(multiply(sphr.AmE(arange(lmin,lmax)),conj(sphr.AmE(arange(lmin,lmax)))) + multiply(sphr.BmE(arange(lmin,lmax)),conj(sphr.BmE(arange(lmin,lmax)))))))) / sphr.k ** 2 / sphr.ep
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/purcell/crossSectionPW.m:3
    return res
    
if __name__ == '__main__':
    pass
    