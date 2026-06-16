# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def saveMieMode(l=None,m=None,a=None,k=None,mode=None,toSave=None,len_=None,Nindx=None,*args,**kwargs):
    varargin = saveMieMode.varargin
    nargin = saveMieMode.nargin

    #len = 50;
    range_=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:3
    # Nindx = 1.5;
    sphr,X,Y,Z,r,th,phi=constructSystem(len_,range_,a,k,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:5
    sphr.epi = copy(Nindx ** 2 / sphr.ep)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:7
    ext=r >= sphr.a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:9
    if 'MO' == (mode):
        MrJi,MthJi,MphiJi,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:12
        MrJ,MthJ,MphiJ,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:13
    else:
        if 'ME' == (mode):
            MrJi,MthJi,MphiJi,MrH,MthH,MphiH=MEField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:15
            MrJ,MthJ,MphiJ,MrH,MthH,MphiH=MEField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:16
        else:
            if 'NE' == (mode):
                NrJi,NthJi,NphiJi,NrH,NthH,NphiH=NEField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:18
                NrJ,NthJ,NphiJ,NrH,NthH,NphiH=NEField(r,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:19
            else:
                if 'NO' == (mode):
                    NrJi,NthJi,NphiJi,NrH,NthH,NphiH=NOField(r,th,phi,sphr,l,m,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:21
                    NrJ,NthJ,NphiJ,NrH,NthH,NphiH=NOField(r,th,phi,sphr,l,m,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:22
                else:
                    MrJi,MthJi,MphiJi,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,1,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:24
                    MrJ,MthJ,MphiJ,MrH,MthH,MphiH=MOField(r,th,phi,sphr.k,l,m,sphr.a,sphr.epi,nargout=6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:25
    
    a,b,c,d=calcCoeff(sphr,sphr.ep,l,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:27
    #MO
    if (mode(1) == 'M'):
        Ex,Ey,Ez=mySph2cart(dot(multiply(MrJ,(logical_not(ext))),c(l)) - dot(b(l),MrH) + multiply(MrJ,(ext)),dot(multiply(MthJ,(logical_not(ext))),c(l)) - dot(b(l),MthH) + multiply(MthJ,(ext)),dot(multiply(MphiJ,(logical_not(ext))),c(l)) - dot(b(l),MphiH) + multiply(MphiJ,(ext)),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:30
        #Ex = MrJ.*(~ext)*c(l) - b(l)* MrH + MrJi.*(-(~ext));
    #Ey = MthJ.*(~ext)*c(l) - b(l)* MthH  + MthJi.*(-(~ext));
    #Ez = MphiJ.*(~ext)*c(l) - b(l)* MphiH + MphiJi.*(-(~ext));
    else:
        #[Ex,Ey,Ez] = mySph2cart(  NrJ.*(~ext)*d(l) - a(l)* NrH + NrJi.*(-(~ext))  , NthJ.*(~ext)*d(l) - a(l)* NthH + NthJi.*(-(~ext))  , NphiJ.*(~ext)*d(l) - a(l)* NphiH + NphiJi.*(-(~ext))  ,th,phi);
        Ex,Ey,Ez=mySph2cart(dot(multiply(NrJ,(logical_not(ext))),d(l)) - dot(a(l),NrH) + multiply(NrJ,ext),dot(multiply(NthJ,(logical_not(ext))),d(l)) - dot(a(l),NthH) + multiply(NthJ,ext),dot(multiply(NphiJ,(logical_not(ext))),d(l)) - dot(a(l),NphiH) + multiply(NphiJ,ext),th,phi,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/fields/saveMieMode.m:39
        #    Ey =  NthJ.*(~ext)*d(l)- a(l)* NthH  - NthJi.*(~ext);
  #Ez =  NphiJ.*(~ext)*d(l) - a(l)* NphiH - NphiJi.*(~ext);
        #      Ex =  NrJ.*(~ext)*c(l)*sqrt(sphr.epi) - b(l)* NrH  - NrJi.*(~ext);
#      Ey =  NthJ.*(~ext)*c(l)*sqrt(sphr.epi)- b(l)* NthH  - NthJi.*(~ext);
#      Ez =  NphiJ.*(~ext)*c(l)*sqrt(sphr.epi) - b(l)* NphiH - NphiJi.*(~ext);
    
    #ME
#[Ex,Ey,Ez] = mySph2cart(  MrJ.*(~ext)*d(l)*sqrt(sphr.epi) - a(l)* MrH + MrJ.*(ext)  , MthJ.*(~ext)*d(l)*sqrt(sphr.epi) - a(l)* MthH + MthJ.*ext  , MphiJ.*(~ext)*d(l)*sqrt(sphr.epi) - a(l)* MphiH  + MphiJ.*(ext)  ,th,phi);
#[Ex,Ey,Ez] = mySph2cart(  MrJ.*(~ext)*d(l)*sqrt(sphr.epi) - a(l)* MrH - MrJi.*(~ext) , MthJ.*(~ext)*d(l)*sqrt(sphr.epi) - a(l)* MthH - MthJi.*(~ext)  , MphiJ.*(~ext)*d(l)*sqrt(sphr.epi) - a(l)* MphiH  - MphiJi.*(~ext)  ,th,phi);
#NO
#[Ex,Ey,Ez] = mySph2cart(  NrJ.*(~ext)*c(l)*sqrt(sphr.epi) - b(l)* NrH + NrJ.*(ext)  , NthJ.*(~ext)*c(l)*sqrt(sphr.epi) - b(l)* NthH + NthJ.*(ext)  , NphiJ.*(~ext)*c(l)*sqrt(sphr.epi) - b(l)* NphiH  + NphiJ.*(ext)  ,th,phi);
    if (toSave):
        saveFieldData(sphr,Ex,Ey,Ez,sprintf('scattering_field_MieMode_%s_l=%d_m=%d',mode,l,m),len_)
    else:
        displayFields(real(Ex),real(Ey),real(Ez),X,Y,Z,1,l,m,0,1,0,'')
    
    return Ex,Ey,Ez,r
    
if __name__ == '__main__':
    pass
    