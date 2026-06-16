# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Wigner6j(j1=None,j2=None,j3=None,j4=None,j5=None,j6=None,ifs=None,ifcb=None,*args,**kwargs):
    varargin = Wigner6j.varargin
    nargin = Wigner6j.nargin

    # Computes the Wigner 6j symbols
#    wig = {j1 j2 j3
#           j4 j5 j6}
# or the recoupling matrix element
#    wig = <(j1,j2)j3,j4,j5|j1,(j2,j4)j6,j5>
# using the Racah formula.
    
    #     USAGE
# wig = Wigner6j(j1,j2,j3,j4,j5,j6,ifs,ifcb);
# Wigner6j(j1,j2,j3,j4,j5,j6)
    
    #     INPUT
#     mandatory arguments:
# j1, j2, j3, j4, j5, j6
#      - the sets of the angular momenta; arrays of the same sizes;
#     optional arguments:
# ifs  - the switch of the computational methods;
#        although the central part of all the computations is based on the Racah formula, some details differ:
#      = 0 - the symbolic (presumably accurate) computation with the double-precision output;
#      =-1 - the same symbolic computation as ifs=0 but with the symbolic output (accurate square root/rational-type equation, simplified);
#      =-2 - the same as ifs=-1 but without a final simplification of the symbolic expression, which can be time-consuming sometimesl
#      = 1, =2 (default, recommended), =3 - numeric double-precision algorithms (see REMARKS below);
#      all other input values of ifs are set to the closest from the above list.
# ifcb - if exists and is true, switches to computing the coupling matrix elements instead of the 6j-symbols;
#        default ifcb=false (6j-symbols are computed);
#     OUTPUT
# wig  - the resulting values of the 6j-symbols (ifcb=false) or the coupling matrix element (ifcb=true) in either numeric double-precision or symbolic form (see the input parameter ifs);
#        array of the same size as j1.
#     REMARKS:
#     most of the estimates below is based on extensive numerical tests within a range of the quantum nubers <=1000
# (a) the numeric algorithms (ifs>0) are usually much faster than the symbolic algorithm (ifs<=0);
# (b) the accuracy of the symbolic algorithm remains the uttermost possible;
# (c) the accuracy of the numeric algorithms can worsen for big quantum numbers;
# (d) all the "numeric" algorithms switch automatically to the symbolic computations
#     as soon as the numeric overflow occurs, thereby improving the accuracy
#     but slowing down the computations for some big quantum numbers;
# (e) in cases with at least one of the j quantum numbers <=2, the explicit accurate equations
#     are applied in all the algorithms ensuring the highest possible accuracy;
# (f) for relatively small quantum numbers (up to ~20) all the algorithms provide
#     approximately equivalent results with a reasonably high accuracy;
# (g) the algorithms ifs=1 and ifs=2 ensure a reasonably good accuracy; the worst registered cases
#     for both algorithms (occuring before switching to the symbolic regime) was;
#     Wigner6j(41.5,52,43.5,36,38.5,46)=-0.00029 with the biggest relative inaccuracy of 3.6e-10
# (h) the algorithm ifs=2 (comparing to ifs=1) proceeds in a wider range of quantum numbers numerically
#     before switching to the symbolic regime (i.e., can work faster with big quantum numbers);
#     in our experimental probing it proved to ensure a good enough accuracy and was chosen as a default one;
# (i) the algorithm ifs=3 (comparing to ifs=2) proceeds in a wider range of quantum numbers numerically
#     before switching to the symbolic regime (i.e., can work faster with big quantum numbers)
#     but for some combinations of big quantum numbers, completely wrong results are observed:
#     e.g., Wigner6j(227,230.5,210.5,249.5,235,232,3);
#     thereby, we do not recommend using the algorithm ifs=3 at all, and only keep it here in view of the completeness.
    
    #     LINKS (DEFINITIONS)
# (1) https://en.wikipedia.org/wiki/6-j_symbol
# (2) R. N. Zare, Angular Momentum: Understanding Spatial Aspects in Chemistry and
#     Physics, John Wiley & Sons, New York砲hichester烹risbane傍oronto亡igapore, 1988.
#     URL: http://eu.wiley.com/WileyCDA/WileyTitle/productCd-0471858927.html
    
    # VERSION of January, 2020
    
    # Programmer: V. B. Sovkov
# St. Petersburg State University
# Shanxi University
##
    
    try:
        NJ=min(concat([numel(j1),numel(j2),numel(j3),numel(j4),numel(j5),numel(j6)]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:70
        Nj1S=size(j1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:71
        j1=double(reshape(j1(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:72
        j2=double(reshape(j2(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:73
        j3=double(reshape(j3(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:74
        j4=double(reshape(j4(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:75
        j5=double(reshape(j5(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:76
        j6=double(reshape(j6(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:77
        if nargin < 7 or isempty(ifs) or logical_not(isnumeric(ifs)) and logical_not(islogical(ifs)) or ifs(1) > 0 and ifs(1) <= 1.5:
            ifs=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:80
        else:
            if ifs(1) > 0:
                ifs=min(round(ifs(1)),3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:82
            else:
                ifs=max(round(ifs(1)),- 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:84
        NK=logical_and(logical_and(logical_and(if3jc(j1,j2,j3),if3jc(j1,j5,j6)),if3jc(j3,j4,j5)),if3jc(j2,j4,j6))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:87
        if all(logical_not(NK)):
            if ifs >= 0:
                wig=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:90
            else:
                wig=sym(zeros(NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:92
            if prod(Nj1S) == NJ:
                reshape(wig,Nj1S)
            return wig
        if ifs > 0:
            wig=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:101
        else:
            wig=sym(zeros(NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:103
        ifcb=nargin > 7 and logical_not(isempty(ifcb)) and ifcb(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:106
        if ifcb:
            J1=copy(j1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:108
            J2=copy(j2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:109
            J3=copy(j3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:110
            J4=copy(j4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:111
            J5=copy(j5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:112
            J6=copy(j6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:113
        for k in arange(1,NJ).reshape(-1):
            jup=concat([j1(k),j2(k),j3(k)]).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:117
            jdw=concat([j4(k),j5(k),j6(k)]).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:118
            if min(jdw) < min(jup):
                __,jup,jdw=ArranA(jdw,jup,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:120
                jj=jdw(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:121
                jdw[3]=jup(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:122
                jup[3]=jj
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:123
            __,jup,jdw=ArranA(jup,jdw,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:125
            while jup(2) > jdw(2):

                jj=jdw(arange(2,3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:127
                jdw[arange(2,3)]=jup(arange(2,3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:128
                jup[arange(2,3)]=jj
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:129
                __,jup,jdw=ArranA(jup,jdw,nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:130

            j1[k]=jup(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:132
            j2[k]=jup(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:133
            j3[k]=jup(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:134
            j4[k]=jdw(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:135
            j5[k]=jdw(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:136
            j6[k]=jdw(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:137
        if NJ > 1:
            ind0,j1,j2,j3,j4,j5,j6=ArranA(reshape(j1(arange(1,NJ)),NJ,1),reshape(j2(arange(1,NJ)),NJ,1),reshape(j3(arange(1,NJ)),NJ,1),reshape(j4(arange(1,NJ)),NJ,1),reshape(j5(arange(1,NJ)),NJ,1),reshape(j6(arange(1,NJ)),NJ,1),nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:140
            NK=NK(ind0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:142
            kk=find(j1(arange(1,NJ - 1)) == logical_and(j1(arange(2,NJ)),j2(arange(1,NJ - 1))) == logical_and(j2(arange(2,NJ)),j3(arange(1,NJ - 1))) == logical_and(j3(arange(2,NJ)),j4(arange(1,NJ - 1))) == logical_and(j4(arange(2,NJ)),j5(arange(1,NJ - 1))) == logical_and(j5(arange(2,NJ)),j6(arange(1,NJ - 1))) == j6(arange(2,NJ)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:144
            if logical_not(isempty(kk)):
                NK[kk]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:146
        else:
            kk=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:149
        NKs=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:152
        ##
#   special cases - faster and more accurate computation than the general case below
        if any(logical_and(NK,j1) <= 2):
            #   case j = 0
            kp=find(logical_and(NK,j1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:160
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=(- 1) ** (j2(kp) + j4(kp) + j5(kp)) / sqrt(multiply((dot(2,j2(kp)) + 1),(dot(2,j5(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:163
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:164
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:166
                else:
                    wig[kp]=(- 1) ** (j2(kp) + j4(kp) + j5(kp)) / sqrt(sym(multiply((dot(2,j2(kp)) + 1),(dot(2,j5(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:169
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:171
            #   case   j = 1/2
            kp=find(logical_and(NK,j1) == logical_and(1 / 2,j5) < j6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:174
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:176
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply((s - dot(2,j5(kp))) / (dot(2,j5(kp)) + 1) / (dot(2,j5(kp)) + 2),(s - dot(2,j3(kp)) + 1)) / (dot(2,j3(kp))) / (dot(2,j3(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:178
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:179
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:181
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply((s - dot(2,j5(kp))) / (dot(2,j5(kp)) + 1) / (dot(2,j5(kp)) + 2),(s - dot(2,j3(kp)) + 1)) / (dot(2,j3(kp))) / (dot(2,j3(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:184
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:186
            kp=find(logical_and(NK,j1) == 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:188
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:190
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply((s + 1) / (dot(2,j5(kp))) / (dot(2,j5(kp)) + 1),(s - dot(2,j4(kp)))) / (dot(2,j3(kp))) / (dot(2,j3(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:192
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:193
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:195
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply((s + 1) / (dot(2,j5(kp))) / (dot(2,j5(kp)) + 1),(s - dot(2,j4(kp)))) / (dot(2,j3(kp))) / (dot(2,j3(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:198
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:200
            #   case   j = 1
            kp=find(logical_and(NK,j1) == logical_and(1,j5) > logical_and(j6,j3) > j2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:203
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:205
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(s / (dot(2,j5(kp)) - 1) / (dot(2,j5(kp))),(s + 1)) / (dot(2,j5(kp)) + 1),(s - dot(2,j4(kp)) - 1)) / (dot(2,j3(kp)) - 1),(s - dot(2,j4(kp)))) / (dot(2,j3(kp))) / (dot(2,j3(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:207
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:208
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:210
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(s / (dot(2,j5(kp)) - 1) / (dot(2,j5(kp))),(s + 1)) / (dot(2,j5(kp)) + 1),(s - dot(2,j4(kp)) - 1)) / (dot(2,j3(kp)) - 1),(s - dot(2,j4(kp)))) / (dot(2,j3(kp))) / (dot(2,j3(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:213
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:215
            kp=find(logical_and(NK,j1) == logical_and(1,j5) < logical_and(j6,j3) > j2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:217
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:219
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply((s - dot(2,j5(kp)) - 1) / (dot(2,j5(kp)) + 1) / (dot(2,j5(kp)) + 2),(s - dot(2,j5(kp)))) / (dot(2,j5(kp)) + 3) / (dot(2,j3(kp)) - 1),(s - dot(2,j3(kp)) + 1)) / (dot(2,j3(kp))),(s - dot(2,j3(kp)) + 2)) / (dot(2,j3(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:221
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:222
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:224
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply((s - dot(2,j5(kp)) - 1) / (dot(2,j5(kp)) + 1) / (dot(2,j5(kp)) + 2),(s - dot(2,j5(kp)))) / (dot(2,j5(kp)) + 3) / (dot(2,j3(kp)) - 1),(s - dot(2,j3(kp)) + 1)) / (dot(2,j3(kp))),(s - dot(2,j3(kp)) + 2)) / (dot(2,j3(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:227
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:229
            kp=find(logical_and(NK,j1) == logical_and(1,j5) == logical_and(j6,j3) > j2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:231
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:233
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(dot(2,(s + 1)) / (dot(2,j5(kp))) / (dot(2,j5(kp)) + 1),(s - dot(2,j4(kp)))) / (dot(2,j5(kp)) + 2) / (dot(2,j3(kp)) - 1),(s - dot(2,j5(kp)))) / (dot(2,j3(kp))),(s - dot(2,j3(kp)) + 1)) / (dot(2,j3(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:235
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:236
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:238
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(dot(2,(s + 1)) / (dot(2,j5(kp))) / (dot(2,j5(kp)) + 1),(s - dot(2,j4(kp)))) / (dot(2,j5(kp)) + 2) / (dot(2,j3(kp)) - 1),(s - dot(2,j5(kp)))) / (dot(2,j3(kp))),(s - dot(2,j3(kp)) + 1)) / (dot(2,j3(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:241
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:243
            kp=find(logical_and(NK,j1) == logical_and(1,j5) < logical_and(j6,j3) == j2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:245
            if logical_not(isempty(kp)):
                s=j2(kp) + j4(kp) + j6(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:247
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(dot(2,(s + 1)) / (dot(2,j2(kp))) / (dot(2,j2(kp)) + 1),(s - dot(2,j4(kp)))) / (dot(2,j2(kp)) + 2) / (dot(2,j6(kp)) - 1),(s - dot(2,j2(kp)))) / (dot(2,j6(kp))),(s - dot(2,j6(kp)) + 1)) / (dot(2,j6(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:249
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:250
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:252
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(dot(2,(s + 1)) / (dot(2,j2(kp))) / (dot(2,j2(kp)) + 1),(s - dot(2,j4(kp)))) / (dot(2,j2(kp)) + 2) / (dot(2,j6(kp)) - 1),(s - dot(2,j2(kp)))) / (dot(2,j6(kp))),(s - dot(2,j6(kp)) + 1)) / (dot(2,j6(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:255
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:257
            kp=find(logical_and(NK,j1) == logical_and(1,j5) == logical_and(j6,j2) == j3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:259
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:261
                if ifs > 0:
                    wig[kp]=multiply(dot(2,(- 1) ** s),(multiply(j4(kp),(j4(kp) + 1)) - multiply(j5(kp),(j5(kp) + 1)) - multiply(j3(kp),(j3(kp) + 1)))) / sqrt(multiply(multiply(multiply(multiply(multiply((dot(2,j5(kp))),(dot(2,j5(kp)) + 1)),(dot(2,j5(kp)) + 2)),(dot(2,j3(kp)))),(dot(2,j3(kp)) + 1)),(dot(2,j3(kp)) + 2)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:263
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:264
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:266
                else:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sym(multiply(j4(kp),(j4(kp) + 1)) - multiply(j5(kp),(j5(kp) + 1)) - multiply(j3(kp),(j3(kp) + 1)))) / sqrt(sym(multiply(multiply(multiply(multiply(multiply((dot(2,j5(kp))),(dot(2,j5(kp)) + 1)),(dot(2,j5(kp)) + 2)),(dot(2,j3(kp)))),(dot(2,j3(kp)) + 1)),(dot(2,j3(kp)) + 2))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:269
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:271
            #   case   j = 3/2
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(3 / 2,j5 - j6) == 3 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:274
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:276
                A1=dot(2,j5(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:277
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:278
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply((s - 1),s),(s + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j4(kp)) - 2)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:280
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:286
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:288
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply((s - 1),s),(s + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j4(kp)) - 2)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:291
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:298
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(3 / 2,j5 - j6) == 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:300
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:302
                A1=dot(2,j5(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:303
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:304
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(dot(3,s),(s + 1)),(s - dot(2,j4(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:306
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:312
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:314
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(dot(3,s),(s + 1)),(s - dot(2,j4(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:317
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:324
            ################################
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(1 / 2,j5 - j6) == 3 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:327
            if logical_not(isempty(kp)):
                s=j4(kp) + j3(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:329
                A1=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:330
                A2=dot(2,j5(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:331
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(dot(3,s),(s + 1)),(s - dot(2,j4(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j4(kp)))),(s - dot(2,j3(kp)))),(s - dot(2,j5(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:333
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:339
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:341
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(dot(3,s),(s + 1)),(s - dot(2,j4(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j4(kp)))),(s - dot(2,j3(kp)))),(s - dot(2,j5(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:344
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:351
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(1 / 2,j5 - j6) == - 3 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:353
            if logical_not(isempty(kp)):
                s=j4(kp) + j2(kp) + j6(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:355
                A1=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:356
                A2=dot(2,j6(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:357
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(dot(3,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j2(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)),(s - dot(2,j6(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:359
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:365
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:367
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(dot(3,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j2(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)),(s - dot(2,j6(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:370
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:377
            ################################
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(3 / 2,j5 - j6) == - 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:380
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:382
                A1=dot(2,j5(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:383
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:384
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(dot(3,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:386
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:392
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:394
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(dot(3,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:397
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:404
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(3 / 2,j5 - j6) == - 3 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:406
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:408
                A1=dot(2,j5(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:409
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:410
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply((s - dot(2,j5(kp)) - 2),(s - dot(2,j5(kp)) - 1)),(s - dot(2,j5(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)),(s - dot(2,j3(kp)) + 3)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:412
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:418
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:420
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply((s - dot(2,j5(kp)) - 2),(s - dot(2,j5(kp)) - 1)),(s - dot(2,j5(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)),(s - dot(2,j3(kp)) + 3)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:423
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:430
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j5 - j6) == logical_and(1 / 2,j3 - j2) == 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:432
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:434
                A1=dot(2,j5(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:435
                A2=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:436
                if ifs > 0:
                    wig[kp]=multiply(multiply((- 1) ** s,sqrt(multiply((s + 1),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))),(multiply(dot(2,(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)))) - multiply((s + 2),(s - dot(2,j4(kp)) - 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:438
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:446
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:448
                else:
                    wig[kp]=multiply(multiply((- 1) ** s,sqrt(sym(multiply((s + 1),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))),sym(multiply(dot(2,(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)))) - multiply((s + 2),(s - dot(2,j4(kp)) - 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:451
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:460
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(1 / 2,j5 - j6) == - 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:462
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:464
                A1=dot(2,j5(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:465
                A2=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:466
                if ifs > 0:
                    wig[kp]=multiply(multiply((- 1) ** s,sqrt(multiply((s - dot(2,j5(kp))),(s - dot(2,j3(kp)) + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3))),(multiply((s - dot(2,j5(kp)) - 1),(s - dot(2,j3(kp)))) - multiply(dot(2,(s + 2)),(s - dot(2,j4(kp))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:468
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:476
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:478
                else:
                    wig[kp]=multiply(multiply((- 1) ** s,sqrt(sym(multiply((s - dot(2,j5(kp))),(s - dot(2,j3(kp)) + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3)))),sym(multiply((s - dot(2,j5(kp)) - 1),(s - dot(2,j3(kp)))) - multiply(dot(2,(s + 2)),(s - dot(2,j4(kp))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:481
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:490
            #   case   j = 2, j3-j2=2
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(2,j5 - j6) == 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:493
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:495
                A1=dot(2,j5(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:496
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:497
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - 2),(s - 1)),s),(s + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j4(kp)) - 3)),(s - dot(2,j4(kp)) - 2)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:499
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:506
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:508
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - 2),(s - 1)),s),(s + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j4(kp)) - 3)),(s - dot(2,j4(kp)) - 2)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:511
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:519
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(2,j5 - j6) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:521
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:523
                A1=dot(2,j5(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:524
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:525
                if ifs > 0:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - 1),s),(s + 1)),(s - dot(2,j4(kp)) - 2)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:527
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:534
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:536
                else:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - 1),s),(s + 1)),(s - dot(2,j4(kp)) - 2)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:539
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:547
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(2,j5) == j6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:549
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:551
                A1=dot(2,j5(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:552
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:553
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply(dot(6,s),(s + 1)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j5(kp)) - 1)),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:555
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:562
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:564
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply(dot(6,s),(s + 1)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j5(kp)) - 1)),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:567
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:575
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(2,j5 - j6) == - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:577
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:579
                A1=dot(2,j5(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:580
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:581
                if ifs > 0:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s + 1),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)) - 2)),(s - dot(2,j5(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)),(s - dot(2,j3(kp)) + 3)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:583
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:590
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:592
                else:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s + 1),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)) - 2)),(s - dot(2,j5(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)),(s - dot(2,j3(kp)) + 3)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:595
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:603
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(2,j5 - j6) == - 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:605
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:607
                A1=dot(2,j5(kp)) + 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:608
                A2=dot(2,j3(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:609
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - dot(2,j5(kp)) - 3),(s - dot(2,j5(kp)) - 2)),(s - dot(2,j5(kp)) - 1)),(s - dot(2,j5(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)),(s - dot(2,j3(kp)) + 3)),(s - dot(2,j3(kp)) + 4)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:611
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:618
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:620
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - dot(2,j5(kp)) - 3),(s - dot(2,j5(kp)) - 2)),(s - dot(2,j5(kp)) - 1)),(s - dot(2,j5(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)),(s - dot(2,j3(kp)) + 3)),(s - dot(2,j3(kp)) + 4)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:623
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:631
            #   case   j = 2, j3-j2=1
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,j5 - j6) == 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:634
            if logical_not(isempty(kp)):
                s=j4(kp) + j3(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:636
                A1=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:637
                A2=dot(2,j5(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:638
                if ifs > 0:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - 1),s),(s + 1)),(s - dot(2,j4(kp)) - 2)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))),(s - dot(2,j3(kp)))),(s - dot(2,j5(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:640
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:647
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:649
                else:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s - 1),s),(s + 1)),(s - dot(2,j4(kp)) - 2)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))),(s - dot(2,j3(kp)))),(s - dot(2,j5(kp)) + 1)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:652
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:660
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,j5 - j6) == - 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:662
            if logical_not(isempty(kp)):
                s=j4(kp) + j2(kp) + j6(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:664
                A1=dot(2,j2(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:665
                A2=dot(2,j6(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:666
                if ifs > 0:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s + 1),(s - dot(2,j4(kp)))),(s - dot(2,j2(kp)) - 2)),(s - dot(2,j2(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)),(s - dot(2,j6(kp)) + 2)),(s - dot(2,j6(kp)) + 3)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:668
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:675
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:677
                else:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply((s + 1),(s - dot(2,j4(kp)))),(s - dot(2,j2(kp)) - 2)),(s - dot(2,j2(kp)) - 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)),(s - dot(2,j6(kp)) + 2)),(s - dot(2,j6(kp)) + 3)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:680
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:688
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,j5 - j6) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:690
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:692
                A1=dot(2,j5(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:693
                A2=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:694
                if ifs > 0:
                    wig[kp]=multiply(multiply(dot(4,(- 1) ** s),sqrt(multiply(multiply(multiply(s,(s + 1)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))),(multiply((j4(kp) + j5(kp)),(j4(kp) - j5(kp) + 1)) - multiply((j3(kp) - 1),(j3(kp) - j5(kp) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:696
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:704
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:706
                else:
                    wig[kp]=multiply(multiply(dot(4,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(s,(s + 1)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))),sym(multiply((j4(kp) + j5(kp)),(j4(kp) - j5(kp) + 1)) - multiply((j3(kp) - 1),(j3(kp) - j5(kp) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:709
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:718
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,j5) == j6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:720
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:722
                A1=dot(2,j5(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:723
                A2=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:724
                if ifs > 0:
                    wig[kp]=multiply(multiply(dot(2,(- 1) ** s),sqrt(multiply(multiply(multiply(dot(6,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))),(multiply((j4(kp) + j5(kp) + 1),(j4(kp) - j5(kp))) - j3(kp) ** 2 + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:726
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:734
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:736
                else:
                    wig[kp]=multiply(multiply(dot(2,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(dot(6,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))),sym(multiply((j4(kp) + j5(kp) + 1),(j4(kp) - j5(kp))) - j3(kp) ** 2 + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:739
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:748
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,j5 - j6) == - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:750
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:752
                A1=dot(2,j5(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:753
                A2=dot(2,j3(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:754
                if ifs > 0:
                    wig[kp]=multiply(multiply(dot(4,(- 1) ** s),sqrt(multiply(multiply(multiply((s - dot(2,j5(kp)) - 1),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))),(multiply((j4(kp) + j5(kp) + 2),(j4(kp) - j5(kp) - 1)) - multiply((j3(kp) - 1),(j5(kp) + j3(kp) + 2))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:756
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:764
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:766
                else:
                    wig[kp]=multiply(multiply(dot(4,(- 1) ** s),sqrt(sym(multiply(multiply(multiply((s - dot(2,j5(kp)) - 1),(s - dot(2,j5(kp)))),(s - dot(2,j3(kp)) + 1)),(s - dot(2,j3(kp)) + 2)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))),sym(multiply((j4(kp) + j5(kp) + 2),(j4(kp) - j5(kp) - 1)) - multiply((j3(kp) - 1),(j5(kp) + j3(kp) + 2))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:769
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:778
            #   case   j = 2, j3==j2
            kp=find(logical_and(NK,j1) == logical_and(2,j3) == logical_and(j2,j5 - j6) == - 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:781
            if logical_not(isempty(kp)):
                s=j4(kp) + j2(kp) + j6(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:783
                A1=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:784
                A2=dot(2,j6(kp)) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:785
                if ifs > 0:
                    wig[kp]=multiply((- 1) ** s,sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply(dot(6,s),(s + 1)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j2(kp)) - 1)),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)),(s - dot(2,j6(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:787
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:794
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:796
                else:
                    wig[kp]=multiply((- 1) ** s,sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply(dot(6,s),(s + 1)),(s - dot(2,j4(kp)) - 1)),(s - dot(2,j4(kp)))) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4),(s - dot(2,j2(kp)) - 1)),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)),(s - dot(2,j6(kp)) + 2)) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:799
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:807
            kp=find(logical_and(NK,j1) == logical_and(2,j3) == logical_and(j2,j5 - j6) == - 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:809
            if logical_not(isempty(kp)):
                s=j4(kp) + j2(kp) + j6(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:811
                A1=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:812
                A2=dot(2,j6(kp)) + 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:813
                if ifs > 0:
                    wig[kp]=multiply(multiply(dot(2,(- 1) ** s),sqrt(multiply(multiply(multiply(dot(6,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4))),(multiply((j4(kp) + j2(kp) + 1),(j4(kp) - j2(kp))) - j6(kp) ** 2 + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:815
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:823
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:825
                else:
                    wig[kp]=multiply(multiply(dot(2,(- 1) ** s),sqrt(sym(multiply(multiply(multiply(dot(6,(s + 1)),(s - dot(2,j4(kp)))),(s - dot(2,j2(kp)))),(s - dot(2,j6(kp)) + 1)) / A1 / (A1 - 1) / (A1 - 2) / (A1 - 3) / (A1 - 4) / A2 / (A2 - 1) / (A2 - 2) / (A2 - 3) / (A2 - 4)))),sym(multiply((j4(kp) + j2(kp) + 1),(j4(kp) - j2(kp))) - j6(kp) ** 2 + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:828
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:837
            kp=find(logical_and(NK,j1) == logical_and(2,j3) == logical_and(j2,j5) == j6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:839
            if logical_not(isempty(kp)):
                s=j3(kp) + j4(kp) + j5(kp)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:841
                A1=dot(2,j5(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:842
                A2=dot(2,j3(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:843
                C=multiply(j4(kp),(j4(kp) + 1)) - multiply(j5(kp),(j5(kp) + 1)) - multiply(j3(kp),(j3(kp) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:844
                if ifs > 0:
                    wig[kp]=multiply(dot(2,(- 1) ** s),(multiply(dot(3,C),(C + 1)) - multiply(multiply(multiply(dot(4,j5(kp)),(j5(kp) + 1)),j3(kp)),(j3(kp) + 1)))) / sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply(A1,(A1 - 1)),(A1 - 2)),(A1 - 3)),(A1 - 4)),A2),(A2 - 1)),(A2 - 2)),(A2 - 3)),(A2 - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:846
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:852
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:854
                else:
                    wig[kp]=multiply(dot(2,(- 1) ** s),sym(multiply(dot(3,C),(C + 1)) - multiply(multiply(multiply(dot(4,j5(kp)),(j5(kp) + 1)),j3(kp)),(j3(kp) + 1)))) / sqrt(sym(multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply(A1,(A1 - 1)),(A1 - 2)),(A1 - 3)),(A1 - 4)),A2),(A2 - 1)),(A2 - 2)),(A2 - 3)),(A2 - 4))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:857
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:864
        ##
        NK=find(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:870
        if logical_not(isempty(NK)):
            if ifs == 3:
                C=tc(j1(NK),j2(NK),j3(NK),ifs) + tc(j1(NK),j5(NK),j6(NK),ifs) + tc(j4(NK),j2(NK),j6(NK),ifs) + tc(j4(NK),j5(NK),j3(NK),ifs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:874
            else:
                C=multiply(multiply(multiply(tc(j1(NK),j2(NK),j3(NK),ifs),tc(j1(NK),j5(NK),j6(NK),ifs)),tc(j4(NK),j2(NK),j6(NK),ifs)),tc(j4(NK),j5(NK),j3(NK),ifs))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:876
            k0=find(logical_or(isinf(C),isnan(C)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:878
            if logical_not(isempty(k0)):
                NKs=concat([[NKs],[NK(k0)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:880
                NK[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:881
                C[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:882
            if logical_not(isempty(NK)):
                t1=max(concat([j1(NK) + j2(NK) + j3(NK),j1(NK) + j5(NK) + j6(NK),j4(NK) + j2(NK) + j6(NK),j4(NK) + j5(NK) + j3(NK)]),[],2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:887
                t2=min(concat([j1(NK) + j2(NK) + j4(NK) + j5(NK),j2(NK) + j3(NK) + j5(NK) + j6(NK),j3(NK) + j1(NK) + j6(NK) + j4(NK)]),[],2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:888
                if ifs > 0:
                    if ifs == 3:
                        for k in arange(numel(NK),1,- 1).reshape(-1):
                            kN=NK(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:893
                            t=(arange(t1(k),t2(k))).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:894
                            wig[kN]=dot(((- 1) ** t).T,exp(dot(gammaln(concat([(t + 2),(t - j1(kN) - j2(kN) - j3(kN) + 1),(t - j1(kN) - j5(kN) - j6(kN) + 1),(t - j4(kN) - j2(kN) - j6(kN) + 1),(t - j4(kN) - j5(kN) - j3(kN) + 1),(j1(kN) + j2(kN) + j4(kN) + j5(kN) - t + 1),(j2(kN) + j3(kN) + j5(kN) + j6(kN) - t + 1),(j3(kN) + j1(kN) + j6(kN) + j4(kN) - t + 1)])),concat([[1],[- 1],[- 1],[- 1],[- 1],[- 1],[- 1],[- 1]])) + C(k)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:895
                    else:
                        for k in arange(numel(NK),1,- 1).reshape(-1):
                            kN=NK(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:901
                            t=(arange(t1(k),t2(k))).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:902
                            wig[kN]=dot((- 1) ** t.T,(dot(factorial(t + 1) / factorial(t - j1(kN) - j2(kN) - j3(kN)),C(k)) / factorial(t - j1(kN) - j5(kN) - j6(kN)) / factorial(t - j4(kN) - j2(kN) - j6(kN)) / factorial(t - j4(kN) - j5(kN) - j3(kN)) / factorial(j1(kN) + j2(kN) + j4(kN) + j5(kN) - t) / factorial(j2(kN) + j3(kN) + j5(kN) + j6(kN) - t) / factorial(j3(kN) + j1(kN) + j6(kN) + j4(kN) - t)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:903
                    k0=find(logical_or(isinf(wig(NK)),isnan(wig(NK))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:916
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(k0)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:918
                else:
                    for k in arange(numel(NK),1,- 1).reshape(-1):
                        kN=NK(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:922
                        t=(arange(t1(k),t2(k))).T
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:923
                        wig[kN]=dot((- 1) ** t.T,(dot(factorial(sym(t + 1)) / factorial(sym(t - j1(kN) - j2(kN) - j3(kN))),C(k)) / factorial(sym(t - j1(kN) - j5(kN) - j6(kN))) / factorial(sym(t - j4(kN) - j2(kN) - j6(kN))) / factorial(sym(t - j4(kN) - j5(kN) - j3(kN))) / factorial(sym(j1(kN) + j2(kN) + j4(kN) + j5(kN) - t)) / factorial(sym(j2(kN) + j3(kN) + j5(kN) + j6(kN) - t)) / factorial(sym(j3(kN) + j1(kN) + j6(kN) + j4(kN) - t))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:924
        ##
#   post-processing
        if logical_not(ifcb):
            if logical_not(ifs):
                wig=double(wig)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:944
            else:
                if ifs == - 1:
                    wig=simplify(wig)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:946
        if logical_not(isempty(NKs)):
            NKs=sort(NKs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:951
            wig[NKs]=Wigner6j(j1(NKs),j2(NKs),j3(NKs),j4(NKs),j5(NKs),j6(NKs),0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:952
        if logical_not(isempty(kk)):
            k0=diff(kk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:956
            if all(k0 != 1):
                wig[kk]=wig(kk + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:958
            else:
                k0=find(k0 > 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:960
                k00=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:961
                for k in arange(1,numel(k0)).reshape(-1):
                    wig[kk(arange(k00,k0(k)))]=wig(kk(k0(k)) + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:963
                    k00=k0(k) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:964
                wig[kk(arange(k00,end()))]=wig(kk(end()) + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:966
        if exist('ind0','var'):
            wig[ind0]=wig
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:971
        if ifcb:
            if ifs > 0:
                wig=multiply(multiply(wig,sqrt(multiply((dot(2,J3) + 1),(dot(2,J6) + 1)))),(- 1) ** (J1 + J2 + J4 + J5))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:976
            else:
                if ifs == 0:
                    wig=double(multiply(multiply(wig,sqrt(sym(multiply((dot(2,J3) + 1),(dot(2,J6) + 1))))),(- 1) ** (J1 + J2 + J4 + J5)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:978
                else:
                    if ifs == - 1:
                        wig=simplify(multiply(multiply(wig,sqrt(sym(multiply((dot(2,J3) + 1),(dot(2,J6) + 1))))),(- 1) ** (J1 + J2 + J4 + J5)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:980
                    else:
                        wig=multiply(multiply(wig,sqrt(sym(multiply((dot(2,J3) + 1),(dot(2,J6) + 1))))),(- 1) ** (J1 + J2 + J4 + J5))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:982
        if NJ > 1 and prod(Nj1S) == NJ:
            wig=reshape(wig,Nj1S)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner6j.m:987
    finally:
        pass
    
    return wig
    return wig
    
if __name__ == '__main__':
    pass
    