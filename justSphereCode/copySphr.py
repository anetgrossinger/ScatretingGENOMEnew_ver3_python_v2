# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def copySphr(sphr2=None,Nindx=None,len_=None,type_=None,*args,**kwargs):
    varargin = copySphr.varargin
    nargin = copySphr.nargin

    # Creates a sphere data base for GENOME or Mie 
# (sphere properties + eigenvalues + normalization 
# l - maximum number of angular orders
# n - maximum number of radial orders
# a - sphere radius
# k - wave number
# Nindex - refractive index
# Nindex_bg - refractive index of background
# len - grid resolution for display and numerical integration.
# type - GEN for GENOME. MIEPW - for Mie plane wave solutions
# MIEPS - for Mie point source solution
    
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:14
    
    
    sphr.mu = copy(sphr2.mu)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:18
    sphr.ep = copy(sphr2.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:19
    
    sphr.k = copy(sphr2.k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:21
    
    sphr.a = copy(sphr2.a)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:22
    sphr.mui = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:23
    sphr.epi = copy(Nindx ** 2 / sphr.mui)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:24
    sphr.orders = copy(sphr2.orders)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:26
    sphr.ordersN = copy(sphr2.ordersN)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:27
    sphr.len = copy(len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:28
    if char('GEN') == type_:
        sphr.Xnl_TE = copy(sphr2.Xnl_TE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:33
        sphr.Xnl_TM = copy(sphr2.Xnl_TM)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:34
        sphr.AmE = copy(sphr2.AmE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:35
        sphr.AmH = copy(sphr2.AmH)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:36
        sphr.BmE = copy(sphr2.BmE)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:37
        sphr.BmH = copy(sphr2.BmH)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:38
        type_='sphr_GENOME'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:40
    else:
        if char('MIEPSIn') == type_:
            sphr.AmE,sphr.BmE,sphr.AmH,sphr.BmH=calcCoeff3(sphr,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:42
            type_='sphr_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:43
        else:
            if char('MIEPSOut') == type_:
                sphr.AmE,sphr.BmE,sphr.AmH,sphr.BmH=calcCoeff2(sphr,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:45
                type_='sphr_PS_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:46
            else:
                if char('MIEPW') == type_:
                    sphr.AmE,sphr.BmE,sphr.AmH,sphr.BmH=calcCoeff(sphr,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:48
                    type_='sphr_PW_MIE'
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:49
    
    
    
    
    fileName=sprintf('data/sphrs/%s_n=%d_l=%d_m=1_r%g_k%g_eps%g_bgEps%g_grid%d.mat',type_,sphr.ordersN,sphr.orders,sphr.a,sphr.k,real(sphr.epi),sphr.ep,len_)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/copySphr.m:54
    save(fileName,'sphr')
    return sphr
    
if __name__ == '__main__':
    pass
    