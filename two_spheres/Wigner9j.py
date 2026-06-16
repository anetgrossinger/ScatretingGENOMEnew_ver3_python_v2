# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def Wigner9j(j1=None,j2=None,j3=None,j4=None,j5=None,j6=None,j7=None,j8=None,j9=None,ifs=None,ifcb=None,*args,**kwargs):
    varargin = Wigner9j.varargin
    nargin = Wigner9j.nargin

    # Computes the Wigner 9j symbols
#    wig = {j1 j2 j3
#           j4 j5 j6
#           j7 j8 j9}
# or the recoupling matrix elements
#    wig = <(j1,j2)j3,(j4,j5)j6,j9|(j1,j5)j7,(j2,j4)j8,j9>
# using their expression in terms of the 6j-symbols.
    
    #     USAGE
# wig = Wigner9j(j1,j2,j3,j4,j5,j6,j7,j8,j9,ifs,ifcb);
# Wigner9j(j1,j2,j3,j4,j5,j6,j7,j8,j9)
    
    #     INPUT
#     mandatory arguments:
# j1, j2, j3, j4, j5, j6, j7, j8, j9
#      - the sets of the angular momenta; arrays of the same sizes;
#     optional arguments:
# ifs  - the switch of the computational methods;
#        the main use of the ifs parameter is its transferring to the 6j-symbol procedure---see comments in Wigner6j.m for details;
#        although the central part of all the computations is based on the Racah formula, some details differ:
#      = 0 - the symbolic (presumably accurate) computation with the double-precision output;
#      =-1 - the same symbolic computation as ifs=0 but with the symbolic output (accurate square root/rational-type equation, simplified);
#      =-2 - the same as ifs=-1 but without a final simplification of the symbolic expression, which can be time-consuming sometimesl
#      = 1, =2 (default, recommended), =3 - numeric double-precision algorithms (see REMARKS below);
#      all other input values of ifs are set to the closest from the above list.
# ifcb - if exists and is true, switches to computing the coupling matrix elements instead of the 9j-symbols;
#        default ifcb=false (9j-symbols are computed);
#     OUTPUT
# wig  - the resulting values of the 9j-symbols (ifcb=false) or the coupling matrix element (ifcb=true) in either numeric double-precision or symbolic form (see the input parameter ifs);
#        array of the same size as j1.
    
    #     LINKS (DEFINITIONS)
# (1) https://en.wikipedia.org/wiki/9-j_symbol
# (2) R. N. Zare, Angular Momentum: Understanding Spatial Aspects in Chemistry and
#     Physics, John Wiley & Sons, New York砲hichester烹risbane傍oronto亡igapore, 1988.
#     URL: http://eu.wiley.com/WileyCDA/WileyTitle/productCd-0471858927.html
    
    # VERSION of January, 2020
    
    # Programmer: V. B. Sovkov
# St. Petersburg State University
# Shanxi University
##
    
    try:
        NJ=min(concat([numel(j1),numel(j2),numel(j3),numel(j4),numel(j5),numel(j6),numel(j7),numel(j8),numel(j9)]))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:48
        Nj1S=size(j1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:49
        j1=double(reshape(j1(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:50
        j2=double(reshape(j2(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:51
        j3=double(reshape(j3(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:52
        j4=double(reshape(j4(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:53
        j5=double(reshape(j5(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:54
        j6=double(reshape(j6(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:55
        j7=double(reshape(j7(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:56
        j8=double(reshape(j8(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:57
        j9=double(reshape(j9(arange(1,NJ)),NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:58
        if nargin < 10 or isempty(ifs) or logical_not(isnumeric(ifs)) and logical_not(islogical(ifs)) or ifs(1) > 0 and ifs(1) <= 1.5:
            ifs=2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:61
            ifs0=copy(ifs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:62
        else:
            if ifs(1) > 0:
                ifs=min(round(ifs(1)),3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:64
                ifs0=copy(ifs)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:65
            else:
                ifs=max(round(ifs(1)),- 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:67
                ifs0=- 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:68
        NK=logical_and(logical_and(logical_and(logical_and(logical_and(if3jc(j1(arange(1,NJ)),j2(arange(1,NJ)),j3(arange(1,NJ))),if3jc(j4(arange(1,NJ)),j5(arange(1,NJ)),j6(arange(1,NJ)))),if3jc(j7(arange(1,NJ)),j8(arange(1,NJ)),j9(arange(1,NJ)))),if3jc(j1(arange(1,NJ)),j4(arange(1,NJ)),j7(arange(1,NJ)))),if3jc(j2(arange(1,NJ)),j5(arange(1,NJ)),j8(arange(1,NJ)))),if3jc(j3(arange(1,NJ)),j6(arange(1,NJ)),j9(arange(1,NJ))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:71
        if all(logical_not(NK)):
            if ifs >= 0:
                wig=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:74
            else:
                wig=sym(zeros(NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:76
            if prod(Nj1S) == NJ:
                reshape(wig,Nj1S)
            return wig
        if ifs > 0:
            wig=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:85
        else:
            wig=sym(zeros(NJ,1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:87
        ifcb=nargin > 10 and logical_not(isempty(ifcb)) and ifcb(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:90
        if ifcb:
            #         J1=j1;
#         J2=j2;
            J3=copy(j3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:94
            #         J4=j4;
#         J5=j5;
            J6=copy(j6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:97
            J7=copy(j7)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:98
            J8=copy(j8)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:99
            #         J9=j9;
        s=zeros(NJ,1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:103
        for k in arange(1,NJ).reshape(-1):
            ind1=concat([2,3,1])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:105
            ind2=copy(ind1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:106
            while logical_not(issorted(ind1)) or logical_not(issorted(ind2)):

                j01=concat([[j1(k)],[j2(k)],[j3(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:108
                j02=concat([[j4(k)],[j5(k)],[j6(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:109
                j03=concat([[j7(k)],[j8(k)],[j9(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:110
                ind1,j01,j02,j03=ArranA(j01,j02,j03,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:111
                if logical_not(issorted(ind1)):
                    j1[k]=j01(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:113
                    j2[k]=j01(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:114
                    j3[k]=j01(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:115
                    j4[k]=j02(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:116
                    j5[k]=j02(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:117
                    j6[k]=j02(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:118
                    j7[k]=j03(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:119
                    j8[k]=j03(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:120
                    j9[k]=j03(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:121
                    s[k]=ceil(mod(s(k) + sper(ind1),2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:122
                j01=concat([[j1(k)],[j4(k)],[j7(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:124
                j02=concat([[j2(k)],[j5(k)],[j8(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:125
                j03=concat([[j3(k)],[j6(k)],[j9(k)]])
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:126
                ind2,j01,j02,j03=ArranA(j01,j02,j03,nargout=4)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:127
                if logical_not(issorted(ind2)):
                    j1[k]=j01(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:129
                    j4[k]=j01(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:130
                    j7[k]=j01(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:131
                    j2[k]=j02(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:132
                    j5[k]=j02(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:133
                    j8[k]=j02(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:134
                    j3[k]=j03(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:135
                    j6[k]=j03(2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:136
                    j9[k]=j03(3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:137
                    s[k]=ceil(mod(s(k) + sper(ind2),2))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:138

        if NJ > 1:
            ind0,j1,j2,j3,j4,j5,j6,j7,j8,j9=ArranA(reshape(j1(arange(1,NJ)),NJ,1),reshape(j2(arange(1,NJ)),NJ,1),reshape(j3(arange(1,NJ)),NJ,1),reshape(j4(arange(1,NJ)),NJ,1),reshape(j5(arange(1,NJ)),NJ,1),reshape(j6(arange(1,NJ)),NJ,1),reshape(j7(arange(1,NJ)),NJ,1),reshape(j8(arange(1,NJ)),NJ,1),reshape(j9(arange(1,NJ)),NJ,1),nargout=10)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:143
            NK=NK(ind0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:145
            s=s(ind0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:146
        sj=mod(j1 + j2 + j3 + j4 + j5 + j6 + j7 + j8 + j9,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:148
        s=logical_and(s,sj)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:149
        kk=find(logical_and(sj,(j1 == logical_and(j2,j4) == logical_and(j5,j7) == logical_or(j8,j2) == logical_and(j3,j5) == logical_and(j6,j8) == logical_or(j9,j1) == logical_and(j4,j2) == logical_and(j5,j3) == logical_or(j6,j4) == logical_and(j7,j5) == logical_and(j8,j6) == j9)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:151
        if logical_not(isempty(kk)):
            NK[kk]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:153
        kk=find(j1(arange(1,NJ - 1)) == logical_and(j1(arange(2,NJ)),j2(arange(1,NJ - 1))) == logical_and(j2(arange(2,NJ)),j3(arange(1,NJ - 1))) == logical_and(j3(arange(2,NJ)),j4(arange(1,NJ - 1))) == logical_and(j4(arange(2,NJ)),j5(arange(1,NJ - 1))) == logical_and(j5(arange(2,NJ)),j6(arange(1,NJ - 1))) == j6(arange(2,NJ)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:156
        if logical_not(isempty(kk)):
            NK[kk]=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:158
        NK=find(NK)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:161
        ##
        k0=find(j1(NK) == 0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:165
        if logical_not(isempty(k0)):
            k=NK(k0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:167
            k=k(j4(k) == logical_and(j7(k),j2(k)) == j3(k))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:168
            if logical_not(isempty(k)):
                if ifs > 0:
                    wig[k]=multiply(Wigner6j(j2(k),j5(k),j8(k),j4(k),j9(k),j6(k),ifs0) / sqrt(multiply((dot(2,j4(k)) + 1),(dot(2,j2(k)) + 1))),(- 1) ** (j6(k) + j4(k) + j8(k) + j2(k) + s(k)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:171
                else:
                    wig[k]=multiply(Wigner6j(j2(k),j5(k),j8(k),j4(k),j9(k),j6(k),ifs0) / sqrt(sym(multiply((dot(2,j4(k)) + 1),(dot(2,j2(k)) + 1)))),(- 1) ** (j6(k) + j4(k) + j8(k) + j2(k) + s(k)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:174
            NK[k0]=[]
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:178
        if logical_not(isempty(NK)):
            t2=min(concat([j1(NK) + j9(NK),j2(NK) + j6(NK),j4(NK) + j8(NK)]),[],2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:181
            t1=max(abs(concat([j1(NK) - j9(NK),j2(NK) - j6(NK),j4(NK) - j8(NK)])),[],2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:182
            for k in arange(1,numel(NK)).reshape(-1):
                kN=NK(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:184
                t=arange(t1(k),t2(k))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:185
                k12=numel(t)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:186
                if k12:
                    w=Wigner6j(concat([[repmat(j1(kN),1,k12)],[repmat(j2(kN),1,k12)],[repmat(j3(kN),1,k12)]]),concat([[repmat(j4(kN),1,k12)],[repmat(j5(kN),1,k12)],[repmat(j6(kN),1,k12)]]),concat([[repmat(j7(kN),1,k12)],[repmat(j8(kN),1,k12)],[repmat(j9(kN),1,k12)]]),concat([[repmat(j8(kN),1,k12)],[repmat(j4(kN),1,k12)],[t]]),concat([[repmat(j9(kN),1,k12)],[t],[repmat(j1(kN),1,k12)]]),concat([[t],[repmat(j6(kN),1,k12)],[repmat(j2(kN),1,k12)]]),ifs0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:188
                    wig[kN]=dot(multiply(prod(w,1),(- 1) ** (s(kN) + dot(2,t))),(dot(2,t.T) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:196
        #   post-processing
        if logical_not(ifcb):
            if logical_not(ifs):
                wig=double(wig)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:205
            else:
                if ifs == - 1:
                    wig=simplify(wig)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:207
        if logical_not(isempty(kk)):
            k0=diff(kk)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:212
            if all(k0 != 1):
                wig[kk]=multiply((- 1) ** (s(kk) - s(kk + 1)),wig(kk + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:214
            else:
                k0=find(k0 > 1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:216
                k00=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:217
                for k in arange(1,numel(k0)).reshape(-1):
                    wig[kk(arange(k00,k0(k)))]=multiply((- 1) ** (s(kk(arange(k00,k0(k)))) - s(kk(k0(k)) + 1)),wig(kk(k0(k)) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:219
                    k00=k0(k) + 1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:220
                wig[kk(arange(k00,end()))]=multiply((- 1) ** (s(kk(arange(k00,end()))) - s(kk(end()) + 1)),wig(kk(end()) + 1))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:222
        if exist('ind0','var'):
            wig[ind0]=wig
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:227
        if ifcb:
            if ifs > 0:
                wig=multiply(wig,sqrt(multiply(multiply(multiply((dot(2,J3) + 1),(dot(2,J6) + 1)),(dot(2,J7) + 1)),(dot(2,J8) + 1))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:232
            else:
                if ifs == 0:
                    wig=double(multiply(wig,sqrt(sym(multiply(multiply(multiply((dot(2,J3) + 1),(dot(2,J6) + 1)),(dot(2,J7) + 1)),(dot(2,J8) + 1))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:234
                else:
                    if ifs == - 1:
                        wig=simplify(multiply(wig,sqrt(sym(multiply(multiply(multiply((dot(2,J3) + 1),(dot(2,J6) + 1)),(dot(2,J7) + 1)),(dot(2,J8) + 1))))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:236
                    else:
                        wig=multiply(wig,sqrt(sym(multiply(multiply(multiply((dot(2,J3) + 1),(dot(2,J6) + 1)),(dot(2,J7) + 1)),(dot(2,J8) + 1)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:238
        if ifs > 0:
            k=find(logical_or(isinf(wig),isnan(wig)))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:243
            if logical_not(isempty(k)):
                wig[k]=multiply((- 1) ** s(k),Wigner9j(j1(k),j2(k),j3(k),j4(k),j5(k),j6(k),j7(k),j8(k),j9(k),0,ifcb))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:245
        if NJ > 1 and prod(Nj1S) == NJ:
            wig=reshape(wig,Nj1S)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/two_spheres/Wigner9j.m:250
    finally:
        pass
    
    return wig
    return wig
    
if __name__ == '__main__':
    pass
    