# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Ylm(l=None,m=None,th=None,phi=None,*args,**kwargs):
    varargin = Ylm.varargin
    nargin = Ylm.nargin

    if l >= abs(m):
        ## Shrink th & phi
        ths=size(th)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:4
        phis=size(phi)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:5
        th,ra,thc=unique(th,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:6
        phi,ra,phic=unique(phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:7
        norm=sqrt(multiply((dot(2.0,l) + 1) / 4.0 / pi / factorial(l + m),factorial(l - m)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:10
        elev=legendrePlm(l,m,cos(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:11
        azim=exp(multiply(multiply(1j,m),phi))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:13
        elev=elev(thc)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:16
        elev=reshape(elev,ths)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:17
        azim=azim(phic)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:18
        azim=reshape(azim,phis)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:19
        value=multiply(multiply(norm,elev),azim)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:22
    else:
        value=zeros(size(th))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/GENOMEcalc/Ylm.m:24
    
    return value
    
if __name__ == '__main__':
    pass
    