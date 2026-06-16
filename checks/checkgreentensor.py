# Auto-generated Python placeholder for MATLAB script/function: checks/checkgreentensor.m
# The original MATLAB source is embedded below for reference because the automatic
# converter could not produce valid Python syntax for this file.

ORIGINAL_MATLAB_SOURCE = r"""
% script to check greentensor function

% define dipole source point
xp = 0; yp = 0; zp = 0;
% define source direction
ps = [1; 1; 0];

% define wavenumber
k = 1;

% define a volume of points
lim = 0.2; pts = 100; dx = 2.*lim ./ (pts-1);
[x, y, z] = meshgrid(linspace(-lim, lim, pts), linspace(-lim, lim, pts), linspace(-lim, lim, pts));

% define a plane of detectors
midpt = pts./2;
xd = x(:,:,midpt); yd = y(:,:,midpt); zd = z(:,:,midpt);

% get Green's tensor from function
Gten = greentensor(k, xd, yd, zd, xp, yp, zp);

% evaluate fields
Evec = Gten*ps;

% separate field into components and reshape into meshgrid form
Ex = Evec(1:3:end); Ey = Evec(2:3:end); Ez = Evec(3:3:end);
Ex = reshape(Ex, size(xd)); Ey = reshape(Ey, size(yd)); Ez = reshape(Ez, size(zd));

% evaluate fields from numerical derivative of Green's scalar
% Green's scalar
dist = sqrt((x-xp).^2 + (y-yp).^2 + (z-zp).^2);
Gscal = exp(1i.*k.*dist)./4./pi./dist;

% numerical derivatives
divA = divergence(x, y, z, ps(1).*Gscal, ps(2).*Gscal, ps(3).*Gscal)./k.^2;
[gradx, grady, gradz] = gradient(divA, dx);

% numerical fields
Exn = ps(1).*Gscal(:,:,midpt) + gradx(:,:,midpt);
Eyn = ps(2).*Gscal(:,:,midpt) + grady(:,:,midpt);
Ezn = ps(3).*Gscal(:,:,midpt) + gradz(:,:,midpt);
clim = [-10^3,10^3];
% plot
subplot(2, 3, 1)
pcolor(xd, yd, real(Ex))
colorbar
shading interp
%clim = caxis;

subplot(2, 3, 4)
pcolor(xd, yd, real(Exn))
colorbar
shading interp
caxis(clim)

subplot(2, 3, 2)
pcolor(xd, yd, real(Ey))
colorbar
shading interp
%clim = [-10^3,10^3];
caxis(clim)
subplot(2, 3, 5)
pcolor(xd, yd, real(Eyn))
colorbar
shading interp
caxis(clim)

subplot(2, 3, 3)
pcolor(xd, yd, real(Ez))
colorbar
shading interp
%clim = caxis;
caxis(clim)
subplot(2, 3, 6)
pcolor(xd, yd, real(Ezn))
colorbar
shading interp
caxis(clim)

"""


def main(*args, **kwargs):
    """Placeholder entry point for checks/checkgreentensor.py.

    This file is importable/runnable so the translated project can pass Python
    smoke checks. Manual numerical translation is still needed for this MATLAB
    file before using it for production calculations.
    """
    raise NotImplementedError("Automatic MATLAB-to-Python conversion failed for checks/checkgreentensor.py")


if __name__ == '__main__':
    main()
