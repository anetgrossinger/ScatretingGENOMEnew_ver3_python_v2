import numpy as np
import csv
import matplotlib as mpl
import matplotlib.pyplot as plt

def generate_perlin_noise_2d(shape, res):
    def f(t):
        return 6*t**5 - 15*t**4 + 10*t**3

    delta = (res[0] / shape[0], res[1] / shape[1])
    d = (shape[0] // res[0], shape[1] // res[1])
    grid = np.mgrid[0:res[0]:delta[0],0:res[1]:delta[1]].transpose(1, 2, 0) % 1
    # Gradients
    angles = 2*np.pi*np.random.rand(res[0]+1, res[1]+1)
    gradients = np.dstack((np.cos(angles), np.sin(angles)))
    g00 = gradients[0:-1,0:-1].repeat(d[0], 0).repeat(d[1], 1)
    g10 = gradients[1:,0:-1].repeat(d[0], 0).repeat(d[1], 1)
    g01 = gradients[0:-1,1:].repeat(d[0], 0).repeat(d[1], 1)
    g11 = gradients[1:,1:].repeat(d[0], 0).repeat(d[1], 1)
    # Ramps
    n00 = np.sum(grid * g00, 2)
    n10 = np.sum(np.dstack((grid[:,:,0]-1, grid[:,:,1])) * g10, 2)
    n01 = np.sum(np.dstack((grid[:,:,0], grid[:,:,1]-1)) * g01, 2)
    n11 = np.sum(np.dstack((grid[:,:,0]-1, grid[:,:,1]-1)) * g11, 2)
    # Interpolation
    t = f(grid)
    n0 = n00*(1-t[:,:,0]) + t[:,:,0]*n10
    n1 = n01*(1-t[:,:,0]) + t[:,:,0]*n11
    return np.sqrt(2)*((1-t[:,:,1])*n0 + t[:,:,1]*n1)


def fourier_basis(dim, coeffs):
    coeffs_num = coeffs.shape[0]
    n = np.array(range(1, coeffs_num+1))
    x = np.linspace(0, 2*np.pi, dim)
    angle = np.outer(x,n)
    sum =  np.matmul(np.sin(angle),coeffs[:,0]) + np.matmul(np.cos(angle),coeffs[:,1])
    return np.fft.fftshift(sum)

def rand_fourier_basis(dim, rng, coeffs_num=24):
    samples = rng.rand(coeffs_num, 2)
    return fourier_basis(dim, samples)

def steps_basis(dim, coeffs_num=24, dx = 0,s = 1):
    n = np.array(range(1, coeffs_num + 1))
    samples = np.stack([(n%(s*2) == s)*2*s*np.cos(n*dx/s)/n, (n%(s*2)==s)*2*s/n*np.sin(n*dx/s)]).transpose()
    return fourier_basis(dim,samples)


# def noise_basis(dim, coeffs_num = 32)
#     np.repeat

def generate_sample(dim,orders_num,seed=1):
    rng = np.random.RandomState(seed)

    mask = np.zeros(dim)
    mask[(dim // 2 - orders_num // 2): (dim // 2 + orders_num // 2 + 1)] = np.ones(
        orders_num)

    # plt.plot(mask)
    fb = fourier_basis(dim,rng,32)
    fb = fb/np.max(fb)

    state = np.fft.ifft(np.fft.ifftshift(mask * np.exp(1j * (-np.pi + 2 * np.pi * rng.rand( dim)))))
    plt.figure()
    plt.plot(fb)
    plt.plot(np.real(mask + fb))
    # s = np.stack([np.real(np.exp(1j * state)), np.imag(np.exp(1j * state))])
    # s = np.arctan2(np.imag(state / np.abs(state)), np.real(state / np.abs(state)))
    return state

def show(state):
    plt.figure()
    plt.plot(state)
    # plt.title("efficiency {0} uniformity {1}".format(self.eff, self.contrast))
    plt.figure()
    tmp = state * np.pi * 1j
    # res = np.fft.fftshift(np.fft.fft(np.exp(tmp)))
    amp = np.abs(np.fft.fftshift(np.fft.fft(np.exp(tmp))))**2
    plt.plot(amp)
    # plt.figure()
    # tmp = np.fft.ifft(np.fft.ifftshift(res))
    # plt.plot(np.arctan2(-np.imag(tmp/np.abs(tmp)),np.real(tmp/np.abs(tmp))))

def read_signal_from_files(filename):
    with open(filename, newline='') as csvfile:
        spamreader = csv.reader(csvfile, delimiter=',', quotechar='|')
        state = np.round(np.array(list(spamreader)).astype(np.float32)).flatten()
    return state

def fourier_series_coeff_numpy(f, T, N, return_complex=False):
    """Calculates the first 2*N+1 Fourier series coeff. of a periodic function.

    Given a periodic, function f(t) with period T, this function returns the
    coefficients a0, {a1,a2,...},{b1,b2,...} such that:

    f(t) ~= a0/2+ sum_{k=1}^{N} ( a_k*cos(2*pi*k*t/T) + b_k*sin(2*pi*k*t/T) )

    If return_complex is set to True, it returns instead the coefficients
    {c0,c1,c2,...}
    such that:

    f(t) ~= sum_{k=-N}^{N} c_k * exp(i*2*pi*k*t/T)

    where we define c_{-n} = complex_conjugate(c_{n})

    Refer to wikipedia for the relation between the real-valued and complex
    valued coeffs at http://en.wikipedia.org/wiki/Fourier_series.

    Parameters
    ----------
    f : the periodic function, a callable like f(t)
    T : the period of the function f, so that f(0)==f(T)
    N_max : the function will return the first N_max + 1 Fourier coeff.

    Returns
    -------
    if return_complex == False, the function returns:

    a0 : float
    a,b : numpy float arrays describing respectively the cosine and sine coeff.

    if return_complex == True, the function returns:

    c : numpy 1-dimensional complex-valued array of size N+1

    """
    # From Shanon theoreom we must use a sampling freq. larger than the maximum
    # frequency you want to catch in the signal.
    f_sample = 2 * N
    # we also need to use an integer sampling frequency, or the
    # points will not be equispaced between 0 and 1. We then add +2 to f_sample
    t, dt = np.linspace(0, T, np.int(f_sample + 2), endpoint=False, retstep=True)

    y = np.fft.rfft(np.fft.fftshift(f)) / t.size

    if return_complex:
        return y
    else:
        y *= 2
        return y[0].real/2, y[1:(2*N + 1)].real, -y[1:(2*N + 1)].imag
