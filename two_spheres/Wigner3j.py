# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Wigner3j(j1=None,j2=None,j3=None,m1=None,m2=None,m3=None,ifs=None,ifcb=None,*args,**kwargs):
    varargin = Wigner3j.varargin
    nargin = Wigner3j.nargin

    # Computes the Wigner 3j symbols
#    wig =(j1 j2 j3
#          m1 m2 m3)
# or the Clebsch-Gordan coefficient
#    wig = <j1,m1,j2,m2|j3,m3>
# using the Racah formula.
    
    #     USAGE
# wig = Wigner3j(j1,j2,j3,m1,m2,m3,ifs,ifcb);
# Wigner3j(j1,j2,j3,m1,m2,m3)
    
    #     INPUT
#     mandatory arguments:
# j1, j2, j3, m1, m2, m3
#      - the sets of the angular momenta and their projections; arrays of the same sizes;
#     optional arguments, the default values are adopted when they are absent or empty in the input:
# ifs  - the switch of the computational methods;
#        although the central part of all the computations is based on the Racah formula, some details differ:
#      = 0 - the symbolic (presumably accurate) computation with the double-precision output;
#      =-1 - the same symbolic computation as ifs=0 but with the symbolic output (accurate square root/rational-type equation, simplified);
#      =-2 - the same as ifs=-1 but without a final simplification of the symbolic expression, which can be time-consuming sometimesl
#      = 1 (default, recommended), =2, =3 - numeric double-precision algorithms (see REMARKS below);
#      all other input values of ifs are set to the closest from the above list.
# ifcb - if exists and is true, switches to computing the Clebsch-Gordan coefficients instead of the 3j-symbols;
#        default ifcb=false (3j-symbols are computed);
#     OUTPUT
# wig  - the resulting values of the 3j-symbols (ifcb=false) or the Clebsch-Gordan coefficients (ifcb=true) in either numeric double-precision or symbolic form (see the input parameter ifs);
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
# (g) the algorithm ifs=1 ensures a reasonably good accuracy; the worst registered case was
#     Wigner3j(56,59,51,-2,14,-12,1)=-0.00019235064 (exact Wigner3j(56,59,51,-2,14,-12,0)=-0.00019235487)
#     with the relative inaccuracy of 2.2e-5
#     (occuring before switching to the symbolic regime);
# (h) the algorithm ifs=2 (comparing to ifs=1) proceeds in a wider range of quantum numbers numerically
#     before switching to the symbolic regime (i.e., can work faster with big quantum numbers)
#     but with somewhat lower precision; in our experimental probing we registered the cases with the worst
#     relative inaccuracy of 0.13 for Wigner3j(80.5,85,68.5,-18.5,-15,33.5,2)=-2.781e-06 (exact Wigner3j(80.5,85,68.5,-18.5,-15,33.5,0)=-2.4637e-06)
#     and abolute inaccuracy of 0.0001 for Wigner3j(82.5,67,90.5,4.5,1,-5.5,2)=0.0045102 (exact 0.0046133=0.0046133);
#     in the range of the numeric calculations of the algorithm ifs=1, the algorithm ifs=2 provides the same characteristic accuracy as ifs=1;
# (i) the algorithm ifs=3 (comparing to ifs=2) proceeds in a wider range of quantum numbers numerically
#     before switching to the symbolic regime (i.e., can work faster with big quantum numbers)
#     but for some combinations of big quantum numbers, completely wrong results are observed:
#     e.g., Wigner3j(465.5,488.5,498,13.5,-90.5,77,3); Wigner3j(95,96,99,-17,1,16,3);
#     thereby, we do not recommend using the algorithm ifs=3 at all, and only keep it here in view of the completeness.
    
    #     LINKS (DEFINITIONS)
# (1) https://en.wikipedia.org/wiki/3-j_symbol
# (2) https://en.wikipedia.org/wiki/Clebsch萌ordan_coefficients
# (3) R. N. Zare, Angular Momentum: Understanding Spatial Aspects in Chemistry and
#     Physics, John Wiley & Sons, New York砲hichester烹risbane傍oronto亡igapore, 1988.
#     URL: http://eu.wiley.com/WileyCDA/WileyTitle/productCd-0471858927.html
    
    # VERSION of January, 2020
    
    # Programmer: V. B. Sovkov
# St. Petersburg State University
# Shanxi University
##
    
    try:
        ##
#   general check, preprocessing
        NJ=min(concat([numel(j1),numel(j2),numel(j3),numel(m1),numel(m2),numel(m3)]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:76
        Nj1S=size(j1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:77
        j1=double(reshape(j1(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:78
        j2=double(reshape(j2(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:79
        j3=double(reshape(j3(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:80
        m1=double(reshape(m1(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:81
        m2=double(reshape(m2(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:82
        m3=double(reshape(m3(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:83
        if nargin < 7 or isempty(ifs) or logical_not(isnumeric(ifs)) and logical_not(islogical(ifs)) or ifs(1) > 0 and ifs(1) <= 1.5:
            ifs=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:86
        else:
            if ifs(1) > 0:
                ifs=min(round(ifs(1)),3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:88
            else:
                ifs=max(round(ifs(1)),- 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:90
        NK=logical_and(logical_and(logical_and(logical_and(logical_and(logical_and(logical_and(if3jc(j1,j2,j3),(m1 + m2 + m3 == 0)),(j1 - m1 == floor(j1 - m1))),(j2 - m2 == floor(j2 - m2))),(j3 - m3 == floor(j3 - m3))),(abs(m1) <= j1)),(abs(m2) <= j2)),(abs(m3) <= j3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:93
        if all(logical_not(NK)):
            if ifs >= 0:
                wig=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:96
            else:
                wig=sym(zeros(NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:98
            return wig
        if ifs > 0:
            wig=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:104
        else:
            wig=sym(zeros(NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:106
        ifcb=nargin > 7 and logical_not(isempty(ifcb)) and ifcb(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:109
        if ifcb:
            m3=- m3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:111
            M3=copy(m3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:112
            J1=copy(j1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:113
            J2=copy(j2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:114
            J3=copy(j3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:115
        sp=ones(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:118
        for k in arange(1,NJ).reshape(-1):
            jj=concat([[j1(k)],[j2(k)],[j3(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:121
            mm=concat([[m1(k)],[m2(k)],[m3(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:122
            ind,a,b=ArranA(jj,abs(mm),nargout=3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:123
            j1[k]=a(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:124
            j2[k]=a(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:125
            j3[k]=a(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:126
            m1[k]=b(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:127
            if mm(ind(1)) < 0 or (logical_not(mm(ind(1))) and (mm(ind(2)) < 0 or (logical_not(mm(ind(2))) and mm(ind(3)) < 0))):
                m2[k]=- mm(ind(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:129
                m3[k]=- mm(ind(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:130
                if mod(j1(k) + j2(k) + j3(k),2) and logical_not(sper(ind)):
                    sp[k]=- 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:132
            else:
                m2[k]=mm(ind(2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:135
                m3[k]=mm(ind(3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:136
                if mod(j1(k) + j2(k) + j3(k),2) and sper(ind):
                    sp[k]=- 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:138
        if NJ > 1:
            ind0,j1,j2,j3,m1,m2,m3=ArranA(j1,j2,j3,m1,m2,m3,nargout=7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:144
            NK=NK(ind0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:146
            sp=sp(ind0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:147
        kk=find(logical_and(mod(j1 + j2 + j3,2),(m1 == logical_and(0,m2) == logical_and(0,m3) == logical_or(0,j1) == logical_and(j2,m1) == logical_or(m2,j2) == logical_and(j3,m2) == m3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:150
        if logical_not(isempty(kk)):
            NK[kk]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:152
        kk=find(j1(arange(1,NJ - 1)) == logical_and(j1(arange(2,NJ)),j2(arange(1,NJ - 1))) == logical_and(j2(arange(2,NJ)),j3(arange(1,NJ - 1))) == logical_and(j3(arange(2,NJ)),m1(arange(1,NJ - 1))) == logical_and(m1(arange(2,NJ)),m2(arange(1,NJ - 1))) == logical_and(m2(arange(2,NJ)),m3(arange(1,NJ - 1))) == m3(arange(2,NJ)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:155
        if logical_not(isempty(kk)):
            NK[kk]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:157
        NKs=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:160
        ##
#   special cases - faster and more accurate computation than the general case below
        if any(logical_and(NK,j1) <= 2):
            #   case j = 0
            kp=find(logical_and(NK,j1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:167
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))) / sqrt(dot(2,j2(kp)) + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:170
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:171
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:173
                else:
                    wig[kp]=multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))) / sqrt(sym(dot(2,j2(kp)) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:176
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:178
            #   case   j = 1/2
            kp=find(logical_and(NK,j1) == 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:181
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) - 1 / 2)),sqrt((j2(kp) - m3(kp) + 0.5) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:184
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:185
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:187
                else:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) - 1 / 2)),sqrt(sym((j2(kp) - m3(kp) + 1 / 2) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:190
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:192
            #   case   j = 1
            kp=find(logical_and(NK,j1) == logical_and(1,j2) == logical_and(j3,m1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:195
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),(dot(2,m2(kp)))) / sqrt(multiply(multiply((dot(2,j2(kp)) + 2),(dot(2,j2(kp)) + 1)),(dot(2,j2(kp)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:198
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:199
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:201
                else:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sym(dot(2,m2(kp)))) / sqrt(sym(multiply(multiply((dot(2,j2(kp)) + 2),(dot(2,j2(kp)) + 1)),(dot(2,j2(kp))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:204
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:206
            kp=find(logical_and(NK,j1) == logical_and(1,m1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:208
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp) - 1)),sqrt(multiply(dot(2,(j2(kp) + m2(kp) + 1)),(j2(kp) - m2(kp) + 1)) / (dot(2,j2(kp)) + 3) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:211
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:212
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:214
                else:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp) - 1)),sqrt(sym(multiply(dot(2,(j2(kp) + m2(kp) + 1)),(j2(kp) - m2(kp) + 1)) / (dot(2,j2(kp)) + 3) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:217
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:219
            kp=find(logical_and(NK,j1) == logical_and(1,j2) == logical_and(j3,m1) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:221
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sqrt(multiply(dot(2,(j2(kp) - m2(kp))),(j2(kp) + m2(kp) + 1)) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1) / (dot(2,j2(kp)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:224
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:225
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:227
                else:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sqrt(sym(multiply(dot(2,(j2(kp) - m2(kp))),(j2(kp) + m2(kp) + 1)) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1) / (dot(2,j2(kp))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:230
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:232
            kp=find(logical_and(NK,j1) == logical_and(1,m1) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:234
            if logical_not(isempty(kp)):
                if ifs > 0:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) - 1)),sqrt(multiply((j2(kp) - m3(kp)),(j2(kp) - m3(kp) + 1)) / (dot(2,j2(kp)) + 3) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:237
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:238
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:240
                else:
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) - 1)),sqrt(sym(multiply((j2(kp) - m3(kp)),(j2(kp) - m3(kp) + 1)) / (dot(2,j2(kp)) + 3) / (dot(2,j2(kp)) + 2) / (dot(2,j2(kp)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:243
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:245
            #   case   j = 3/2
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(1 / 2,m1) == 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:248
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:251
                    wig[kp]=multiply(multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),(j2(kp) + dot(3,m3(kp)) + 3 / 2)),sqrt(j2(kp) - m3(kp) + 1 / 2)) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:252
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:256
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:258
                else:
                    A=sym(dot(2,j2(kp)) + 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:261
                    wig[kp]=multiply(multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sym(j2(kp) + dot(3,m3(kp)) + 3 / 2)),sqrt(sym(j2(kp) - m3(kp) + 1 / 2))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:262
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:267
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,m1) == 1 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:269
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:272
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sqrt(multiply(multiply(dot(3,(j2(kp) - m3(kp) + 1 / 2)),(j2(kp) - m3(kp) + 3 / 2)),(j2(kp) + m3(kp) + 3 / 2)))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:273
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:277
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:279
                else:
                    A=sym(dot(2,j2(kp)) + 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:282
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sqrt(sym(multiply(multiply(dot(3,(j2(kp) - m3(kp) + 1 / 2)),(j2(kp) - m3(kp) + 3 / 2)),(j2(kp) + m3(kp) + 3 / 2))))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:283
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:288
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,j3 - j2) == logical_and(1 / 2,m1) == 3 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:290
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:293
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sqrt(multiply(multiply(dot(3,(j2(kp) - m3(kp) - 1 / 2)),(j2(kp) - m3(kp) + 1 / 2)),(j2(kp) + m3(kp) + 3 / 2)))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:294
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:298
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:300
                else:
                    A=sym(dot(2,j2(kp)) + 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:303
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sqrt(sym(multiply(multiply(dot(3,(j2(kp) - m3(kp) - 1 / 2)),(j2(kp) - m3(kp) + 1 / 2)),(j2(kp) + m3(kp) + 3 / 2))))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:304
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:309
            kp=find(logical_and(NK,j1) == logical_and(3 / 2,m1) == 3 / 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:311
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:314
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sqrt(multiply(multiply((j2(kp) - m3(kp) - 1 / 2),(j2(kp) - m3(kp) + 1 / 2)),(j2(kp) - m3(kp) + 3 / 2)))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:315
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:319
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:321
                else:
                    A=sym(dot(2,j2(kp)) + 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:324
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp) + 1 / 2)),sqrt(sym(multiply(multiply((j2(kp) - m3(kp) - 1 / 2),(j2(kp) - m3(kp) + 1 / 2)),(j2(kp) - m3(kp) + 3 / 2))))) / sqrt(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:325
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:330
            #   case   j = 2, m = 0
            kp=find(logical_and(NK,j1) == logical_and(2,j3) == logical_and(j2,m1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:333
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:336
                    wig[kp]=dot(multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),2),(dot(3,m2(kp) ** 2) - multiply(j2(kp),(j2(kp) + 1)))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:337
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:341
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:343
                else:
                    A=sym(dot(2,j2(kp)) + 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:346
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sym(dot(2,(dot(3,m2(kp) ** 2) - multiply(j2(kp),(j2(kp) + 1)))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:347
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:352
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,m1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:354
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:357
                    wig[kp]=multiply(dot(multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),2),m3(kp)),sqrt(multiply(dot(6,(j2(kp) + m2(kp) + 1)),(j2(kp) - m2(kp) + 1)))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:358
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:362
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:364
                else:
                    A=sym(dot(2,j2(kp)) + 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:367
                    wig[kp]=multiply(multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sym(dot(2,m3(kp)))),sqrt(sym(multiply(dot(6,(j2(kp) + m2(kp) + 1)),(j2(kp) - m2(kp) + 1))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:368
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:373
            kp=find(logical_and(NK,j1) == logical_and(2,m1) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:375
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:378
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(multiply(multiply(multiply(dot(6,(j2(kp) + m3(kp) + 2)),(j2(kp) - m3(kp) + 2)),(j2(kp) + m3(kp) + 1)),(j2(kp) - m3(kp) + 1)))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:379
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:383
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:385
                else:
                    A=sym(dot(2,j2(kp)) + 5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:388
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(sym(multiply(multiply(multiply(dot(6,(j2(kp) + m3(kp) + 2)),(j2(kp) - m3(kp) + 2)),(j2(kp) + m3(kp) + 1)),(j2(kp) - m3(kp) + 1))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:389
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:394
            #   case   j = 2, m = 1
            kp=find(logical_and(NK,j1) == logical_and(2,j3) == logical_and(j2,m1) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:397
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:400
                    wig[kp]=multiply(multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),(dot(2,m2(kp)) + 1)),sqrt(multiply(dot(6,(j2(kp) + m2(kp) + 1)),(j2(kp) - m2(kp))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:401
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:405
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:407
                else:
                    A=sym(dot(2,j2(kp)) + 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:410
                    wig[kp]=multiply(multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sym(dot(2,m2(kp)) + 1)),sqrt(sym(multiply(dot(6,(j2(kp) + m2(kp) + 1)),(j2(kp) - m2(kp)))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:411
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:416
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,m1) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:418
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:421
                    wig[kp]=multiply(dot(multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),2),(j2(kp) + dot(2,m3(kp)) + 2)),sqrt(multiply((j2(kp) - m3(kp) + 1),(j2(kp) - m3(kp))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:422
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:426
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:428
                else:
                    A=sym(dot(2,j2(kp)) + 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:431
                    wig[kp]=multiply(multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sym(dot(2,(j2(kp) + dot(2,m3(kp)) + 2)))),sqrt(sym(multiply((j2(kp) - m3(kp) + 1),(j2(kp) - m3(kp)))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:432
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:437
            kp=find(logical_and(NK,j1) == logical_and(2,m1) == 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:439
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:442
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(multiply(multiply(multiply(dot(4,(j2(kp) + m3(kp) + 2)),(j2(kp) - m3(kp) + 2)),(j2(kp) - m3(kp) + 1)),(j2(kp) - m3(kp))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:443
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:447
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:449
                else:
                    A=sym(dot(2,j2(kp)) + 5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:452
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(sym(multiply(multiply(multiply(dot(4,(j2(kp) + m3(kp) + 2)),(j2(kp) - m3(kp) + 2)),(j2(kp) - m3(kp) + 1)),(j2(kp) - m3(kp)))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:453
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:458
            #   case   j = 2, m = 2
            kp=find(logical_and(NK,j1) == logical_and(2,j3) == logical_and(j2,m1) == 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:461
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 3
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:464
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sqrt(multiply(multiply(multiply(dot(6,(j2(kp) - m2(kp) - 1)),(j2(kp) - m2(kp))),(j2(kp) + m2(kp) + 1)),(j2(kp) + m2(kp) + 2)))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:465
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:469
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:471
                else:
                    A=sym(dot(2,j2(kp)) + 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:474
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) - m2(kp))),sqrt(sym(multiply(multiply(multiply(dot(6,(j2(kp) - m2(kp) - 1)),(j2(kp) - m2(kp))),(j2(kp) + m2(kp) + 1)),(j2(kp) + m2(kp) + 2))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:475
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:480
            kp=find(logical_and(NK,j1) == logical_and(2,j3 - j2) == logical_and(1,m1) == 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:482
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:485
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(multiply(multiply(multiply(dot(4,(j2(kp) - m3(kp) - 1)),(j2(kp) - m3(kp))),(j2(kp) - m3(kp) + 1)),(j2(kp) + m3(kp) + 2)))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:486
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:490
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:492
                else:
                    A=sym(dot(2,j2(kp)) + 4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:495
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(sym(multiply(multiply(multiply(dot(4,(j2(kp) - m3(kp) - 1)),(j2(kp) - m3(kp))),(j2(kp) - m3(kp) + 1)),(j2(kp) + m3(kp) + 2))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:496
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:501
            kp=find(logical_and(NK,j1) == logical_and(2,m1) == 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:503
            if logical_not(isempty(kp)):
                if ifs > 0:
                    A=dot(2,j2(kp)) + 5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:506
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(multiply(multiply(multiply((j2(kp) - m3(kp) - 1),(j2(kp) - m3(kp))),(j2(kp) - m3(kp) + 1)),(j2(kp) - m3(kp) + 2)))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:507
                    k0=find(logical_or(isinf(wig(kp)),isnan(wig(kp))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:511
                    if logical_not(isempty(k0)):
                        NKs=concat([[NKs],[NK(kp(k0))]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:513
                else:
                    A=sym(dot(2,j2(kp)) + 5)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:516
                    wig[kp]=multiply(multiply(sp(kp),(- 1) ** (j2(kp) + m3(kp))),sqrt(sym(multiply(multiply(multiply((j2(kp) - m3(kp) - 1),(j2(kp) - m3(kp))),(j2(kp) - m3(kp) + 1)),(j2(kp) - m3(kp) + 2))))) / sqrt(multiply(multiply(multiply(multiply(A,(A - 1)),(A - 2)),(A - 3)),(A - 4)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:517
                NK[kp]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:522
        #   If other exact equation are known for some other partial cases, they can be included in the same manner
        ##
#   main computation --- general case
        NK=find(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:531
        if logical_not(isempty(NK)):
            if ifs > 0:
                C=zeros(length(NK),1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:536
                if ifs == 3:
                    for k in arange(length(NK),1,- 1).reshape(-1):
                        C[k]=sum(log(arange(max(2,(- j1(NK(k)) + j2(NK(k)) + j3(NK(k)) + 1)),(j1(NK(k)) + j2(NK(k)) + j3(NK(k)) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:539
                        if isinf(C(k)) or isnan(C(k)):
                            NKs=sort(concat([[NKs],[NK(k)]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:541
                            NK[k]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:542
                            C[k]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:543
                        else:
                            C[k]=(dot(2,sum(log(arange(2,(j1(NK(k)) - abs(m1(NK(k)))))))) + dot(2,sum(log(arange(2,(j2(NK(k)) - abs(m2(NK(k)))))))) + dot(2,sum(log(arange(2,(j3(NK(k)) - abs(m3(NK(k)))))))) + sum(log(arange((j1(NK(k)) - abs(m1(NK(k))) + 1),(j1(NK(k)) + abs(m1(NK(k))))))) + sum(log(arange((j2(NK(k)) - abs(m2(NK(k))) + 1),(j2(NK(k)) + abs(m2(NK(k))))))) + sum(log(arange((j3(NK(k)) - abs(m3(NK(k))) + 1),(j3(NK(k)) + abs(m3(NK(k))))))) - C(k) + (sum(log(arange(2,(j1(NK(k)) + j2(NK(k)) - j3(NK(k)))))) + sum(log(arange(2,(j1(NK(k)) - j2(NK(k)) + j3(NK(k)))))))) / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:545
                            if isinf(C(k)) or isnan(C(k)):
                                NKs=sort(concat([[NKs],[NK(k)]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:556
                                NK[k]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:557
                                C[k]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:558
                    k0=find(logical_or(isinf(C),isnan(C)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:563
                    if logical_not(isempty(k0)):
                        NKs=sort(concat([[NKs],[NK(k0)]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:565
                        NK[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:566
                        C[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:567
                else:
                    if ifs == 2:
                        for k in arange(1,length(NK)).reshape(-1):
                            C[k]=prod(arange((- j1(NK(k)) + j2(NK(k)) + j3(NK(k)) + 1),(j1(NK(k)) + j2(NK(k)) + j3(NK(k)) + 1)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:572
                        k0=find(logical_or(isinf(C),isnan(C)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:574
                        if logical_not(isempty(k0)):
                            NKs=sort(concat([[NKs],[NK(k0)]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:576
                            NK[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:577
                            C[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:578
                    else:
                        C=factorial(j1(NK) + j2(NK) + j3(NK) + 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:581
                        k0=find(logical_or(isinf(C),isnan(C)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:582
                        if logical_not(isempty(k0)):
                            NKs=sort(concat([[NKs],[NK(k0)]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:584
                            NK[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:585
                            C[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:586
                        if logical_not(isempty(NK)):
                            C=C / factorial(- j1(NK) + j2(NK) + j3(NK))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:589
                    if logical_not(isempty(NK)):
                        C=multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply((- 1) ** (j1(NK) - j2(NK) - m3(NK)),sp(NK)),sqrt(factorial(j1(NK) - j2(NK) + j3(NK)) / C)),sqrt(factorial(j1(NK) + m1(NK)))),sqrt(factorial(j1(NK) - m1(NK)))),sqrt(factorial(j2(NK) + m2(NK)))),sqrt(factorial(j2(NK) - m2(NK)))),sqrt(factorial(j3(NK) + m3(NK)))),sqrt(factorial(j3(NK) - m3(NK)))),sqrt(factorial(j1(NK) + j2(NK) - j3(NK))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:593
                        k0=find(logical_or(isinf(C),isnan(C)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:600
                        if logical_not(isempty(k0)):
                            C[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:602
                            NKs=sort(concat([[NKs],[NK(k0)]]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:603
                            NK[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:604
            else:
                C=multiply(multiply((- 1) ** (j1(NK) - j2(NK) - m3(NK)),sp(NK)),sqrt(multiply(multiply(multiply(multiply(multiply(multiply(multiply(multiply(factorial(sym(- j1(NK) + j2(NK) + j3(NK))) / factorial(sym(j1(NK) + j2(NK) + j3(NK) + 1)),factorial(sym(j1(NK) - j2(NK) + j3(NK)))),factorial(sym(j1(NK) + j2(NK) - j3(NK)))),factorial(sym(j3(NK) + m3(NK)))),factorial(sym(j3(NK) - m3(NK)))),factorial(sym(j2(NK) + m2(NK)))),factorial(sym(j2(NK) - m2(NK)))),factorial(sym(j1(NK) + m1(NK)))),factorial(sym(j1(NK) - m1(NK))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:609
            if logical_not(isempty(NK)):
                t1=j2(NK) - m1(NK) - j3(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:624
                t2=j1(NK) + m2(NK) - j3(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:625
                t3=j1(NK) + j2(NK) - j3(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:626
                t4=j1(NK) - m1(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:627
                t5=j2(NK) + m2(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:628
                tmin=max(concat([zeros(size(t1)),t1,t2]),[],2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:630
                tmax=min(concat([t3,t4,t5]),[],2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:631
                for k in arange(numel(NK),1,- 1).reshape(-1):
                    kN=NK(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:635
                    t=arange(tmin(k),tmax(k))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:637
                    if ifs > 0:
                        if ifs == 3:
                            wig[kN]=dot(dot(sp(kN),(- 1) ** (j1(kN) - j2(kN) - m3(kN) + t)),exp(C(k) - (gammaln(t - t1(k) + 1) + gammaln(t - t2(k) + 1) + gammaln(t + 1) + gammaln(t3(k) - t + 1) + gammaln(t4(k) - t + 1) + gammaln(t5(k) - t + 1))).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:641
                        else:
                            wig[kN]=dot((- 1) ** t,(C(k) / factorial(t) / factorial(t - t1(k)) / factorial(t - t2(k)) / factorial(t3(k) - t) / factorial(t4(k) - t) / factorial(t5(k) - t)).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:646
                    else:
                        wig[kN]=dot((- 1) ** t,(C(k) / factorial(sym(t)) / factorial(sym(t - t1(k))) / factorial(sym(t - t2(k))) / factorial(sym(t3(k) - t)) / factorial(sym(t4(k) - t)) / factorial(sym(t5(k) - t))).T)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:656
        ##
#   post-processing
        if logical_not(ifcb):
            if logical_not(ifs):
                wig=double(wig)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:674
            else:
                if ifs == - 1:
                    wig=simplify(wig)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:676
        if logical_not(isempty(NKs)):
            NKs=sort(NKs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:681
            wig[NKs]=multiply(sp(NKs),Wigner3j(j1(NKs),j2(NKs),j3(NKs),m1(NKs),m2(NKs),m3(NKs),0))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:682
        if logical_not(isempty(kk)):
            k0=diff(kk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:686
            if all(k0 != 1):
                wig[kk]=multiply(multiply(sp(kk + 1),sp(kk)),wig(kk + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:688
            else:
                k0=find(k0 > 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:690
                k00=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:691
                for k in arange(1,numel(k0)).reshape(-1):
                    wig[kk(arange(k00,k0(k)))]=multiply(multiply(sp(kk(k0(k)) + 1),sp(kk(arange(k00,k0(k))))),wig(kk(k0(k)) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:693
                    k00=k0(k) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:694
                wig[kk(arange(k00,end()))]=multiply(multiply(sp(kk(end()) + 1),sp(kk(arange(k00,end())))),wig(kk(end()) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:696
        if exist('ind0','var'):
            wig[ind0]=wig
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:701
        if ifcb:
            if ifs > 0:
                wig=multiply(multiply(wig,sqrt(dot(2,J3) + 1)),(- 1) ** (J1 - J2 - M3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:706
            else:
                if ifs == 0:
                    wig=double(multiply(multiply(wig,sqrt(sym(dot(2,J3) + 1))),(- 1) ** (J1 - J2 - M3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:708
                else:
                    if ifs == - 1:
                        wig=simplify(multiply(multiply(wig,sqrt(sym(dot(2,J3) + 1))),(- 1) ** (J1 - J2 - M3)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:710
                    else:
                        wig=multiply(multiply(wig,sqrt(sym(dot(2,J3) + 1))),(- 1) ** (J1 - J2 - M3))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:712
        if NJ > 1 and prod(Nj1S) == NJ:
            wig=reshape(wig,Nj1S)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner3j.m:717
    finally:
        pass
    
    return wig
    return wig
    
if __name__ == '__main__':
    pass
    