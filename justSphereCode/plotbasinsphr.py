# Generated with SMOP  0.41
from libsmop import *
# 

    
@function
def plotbasinsphr(order=None,r=None,k=None,polarization=None,bg_Nindx=None,saveFig=None,*args,**kwargs):
    varargin = plotbasinsphr.varargin
    nargin = plotbasinsphr.nargin

    # plots example attraction basins and contour selection
    
    factor=copy(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:4
    sphr=copy(SphereGeometry)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:5
    # field properties
    sphr.k = copy(k)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:8
    sphr.a = copy(r)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:8
    # cylinder properties
#sphr.epi = 1; sphr.mui = 1;
    sphr.orders = copy(order)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:12
    if nargin > 4:
        sphr.ep = copy(bg_Nindx ** 2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:14
    else:
        sphr.ep = copy(1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:16
    
    #sphr.beta = 0.0; sphr.phi = 0;
    roots_to_show=6
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:19
    jzero=besselzero(order + 0.5,roots_to_show)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:20
    # jzero = jzero(2:end) - diff(jzero)/2;
    
    a=dot(- abs(jzero(roots_to_show)),1.1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:23
    b=dot(abs(jzero(roots_to_show)),1.1)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:23
    reals=linspace(a,b,500)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:24
    c=- 15
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:25
    d=5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:25
    imags=linspace(c,d,500)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:26
    re,im=meshgrid(reals,imags,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:28
    # get zero of J, corresponds to kperpi*a
    epis=re + multiply(1j,im)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:30
    if (polarization == 'M'):
        detm,hfunc=sphrdispTM(sphr,epis,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:33
        level0=1.6
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:35
        f0_epis=newton_raphson(concat([dot(- 2j,level0),jzero - dot(level0,1j)]),hfunc,6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:36
        while length(f0_epis(imag(f0_epis) < - 3)) > 0 and level0 > 0:

            level0=level0 - 0.4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:38
            f0_epis=newton_raphson(concat([dot(- 2j,level0),jzero - dot(1j,level0)]),hfunc,6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:39

        # zz=newton_raphson_f(jzero-3i,hfunc,10)
        # w = solvingBasicEq(hfunc,1)
    # w = solveQuadratic(hfunc/6,-0.5 - hfunc,1)
    # x = sqrt(w)
    # y = x(1)*x(2)
    else:
        detm,hfunc=sphrdispTE(sphr,epis,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:50
        level0=1.6
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:51
        f0_epis=newton_raphson(concat([- 2j,jzero - dot(level0,1j)]),hfunc,6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:52
        while length(f0_epis(imag(f0_epis) < - 3)) > 0 and level0 > 0:

            level0=level0 - 0.4
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:54
            f0_epis=newton_raphson(concat([dot(- 2j,level0),jzero - dot(1j,level0)]),hfunc,6)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:55

    
    # plot attraction basins
    h=copy(figure)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:60
    __,chan=contourf(re,im,log10(abs(detm)),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:62
    hold('on')
    t=linspace(0,1,1000)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:64
    shirFactor=0.5
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:65
    # new approach
    rad,cen=contours_new(f0_epis,nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:67
    max_root=copy(roots_to_show)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:68
    elipse_angle=0
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:69
    
    # for k = 1:max_root
#     z= plotContour(cen(k),rad(k), elipse_angle,t, shirFactor);
#     plot(real(z), imag(z), 'k', 'LineWidth', 2);
# end
# plot(real(f0_epis),imag(f0_epis),'yo','LineWidth', 3);
    
    hold('off')
    caxis(concat([- 2,2]))
    axis('equal')
    # adjust level curves and color map
    title(sprintf('roots T%c, l = %d, k*a = %g',polarization,order,dot(dot(sphr.k,sphr.a),bg_Nindx)),'fontsize',16)
    xlabel('\epsilon_{nl}^{(M)} real','fontsize',16)
    ylabel('\epsilon_{nl}^{(M)} imaginary','fontsize',16)
    colorbar
    set(chan,'LevelList',arange(- 2.5,6.5,0.2))
    set(gca,'fontsize',16)
    if (saveFig):
        if (polarization == 'M'):
            saveas(h,sprintf('../figures/rootsTM_l%dka%g.jpeg',order,dot(sphr.k,sphr.a)))
        else:
            saveas(h,sprintf('../figures/rootsTE_l%dka%g.jpeg',order,dot(sphr.k,sphr.a)))
    
    return
    
if __name__ == '__main__':
    pass
    
    
@function
def plotContour(c=None,r=None,phi=None,t=None,o=None,*args,**kwargs):
    varargin = plotContour.varargin
    nargin = plotContour.nargin

    # create oblate contour
    expt=multiply(exp(dot(1j,phi)),(multiply((1 - o),cos(multiply(dot(2.0,pi),t))) + multiply(multiply(1j,o),sin(multiply(dot(2.0,pi),t)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:98
    dexpt=multiply(exp(multiply(1j,phi)),(multiply(o,cos(multiply(dot(2.0,pi),t))) + multiply(multiply(1j,(1 - o)),sin(multiply(dot(2.0,pi),t)))))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:99
    z=c + multiply(r,expt)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:100
    return z
    
if __name__ == '__main__':
    pass
    
    
@function
def solveQuadratic(a=None,b=None,c=None,*args,**kwargs):
    varargin = solveQuadratic.varargin
    nargin = solveQuadratic.nargin

    x=zeros(1,2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:104
    # Compute the discriminant
    D=b ** 2 - dot(dot(4,a),c)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:106
    x[1]=(- b + sqrt(D)) / (dot(2,a))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:109
    x[2]=(- b - sqrt(D)) / (dot(2,a))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:110
    return x
    
if __name__ == '__main__':
    pass
    
    
@function
def solvingBasicEq(a=None,b=None,*args,**kwargs):
    varargin = solvingBasicEq.varargin
    nargin = solvingBasicEq.nargin

    syms('x')
    
    
    eqn=dot(dot(a,sin(x)),(x)) == dot(b,cos(x))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:117
    sol=solve(eqn,x)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:118
    
    
    disp('Solutions:')
    disp(sol)
    return sol
    
if __name__ == '__main__':
    pass
    
    
@function
def newton_raphson(x0=None,a=None,N=None,*args,**kwargs):
    varargin = newton_raphson.varargin
    nargin = newton_raphson.nargin

    # Newton-Raphson method for solving f(x) = a*x*sin(x) - cos(x) = 0
    # Inputs:
    #   x0 - Array of initial guesses
    #   a  - Constant a (can be complex)
    #   N  - Number of iterations
    # Output:
    #   roots - Array of refined roots
    
    # Ensure x0 is a column vector
    x=ravel(x0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:134
    t=1
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:135
    for k in arange(1,N).reshape(-1):
        # Function f(x)
        fx=multiply(multiply(a,x),sin(dot(t,x))) - cos(dot(t,x))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:138
        dfx=multiply(a,(sin(dot(t,x)) + multiply(x,cos(dot(t,x))))) + sin(dot(t,x))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:141
        x=x - fx / dfx
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:144
    
    # Return roots as the same shape as input
    roots=reshape(x,size(x0))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:148
    __,order=sort(real(roots),nargout=2)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:149
    roots=roots(order)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:150
    return roots
    
if __name__ == '__main__':
    pass
    
    
@function
def newton_raphson_f(x0=None,a=None,N=None,*args,**kwargs):
    varargin = newton_raphson_f.varargin
    nargin = newton_raphson_f.nargin

    # Newton-Raphson method for solving f(x) = 0
    # Inputs:
    #   x0 - Array of initial guesses
    #   a  - Constant a
    #   N  - Number of iterations
    # Output:
    #   roots - Array of refined roots
    
    # Ensure x0 is a column vector
    x=ravel(x0)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:163
    for k in arange(1,N).reshape(-1):
        # Function f(x)
        fx=(sin(x) / (sin(x) - multiply(x,cos(x)))) - (1 / x ** 2) - a
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:167
        dfx=(multiply(- x,cos(dot(2,x))) / (sin(x) - multiply(x,cos(x))) ** 2) + (2 / x ** 3)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:170
        x=x - fx / dfx
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:173
    
    # Return roots as the same shape as input
    roots=reshape(x,size(x0))
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:177
    return roots
    
if __name__ == '__main__':
    pass
    
    
@function
def contours_new(sings=None,*args,**kwargs):
    varargin = contours_new.varargin
    nargin = contours_new.nargin

    # lower boundary is 3/4 distance to next lower singularity
    dz=diff(sings)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:182
    cen=sings(arange(2,end())) - dz / 2
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:184
    rad=dot(abs(dz),1.05)
# /home/elio/dev/ScatretingGENOMEnew_ver3/ScatretingGENOMEnew/justSphereCode/plotbasinsphr.m:185
    return rad,cen
    
if __name__ == '__main__':
    pass
    