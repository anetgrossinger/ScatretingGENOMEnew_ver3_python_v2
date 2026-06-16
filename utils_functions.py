import numpy as np
import skimage.measure    
from skimage.feature import blob_log
from skimage.feature import  local_binary_pattern
from skimage.metrics import peak_signal_noise_ratio, structural_similarity, mean_squared_error
from scipy.ndimage import gaussian_filter, gaussian_filter1d
from scipy.signal import convolve, convolve2d
import cv2
import pywt
# from sewar.full_ref import fsim, vifp

def shift_left_zero_np(x, n):
    """Shift 2D array x left by n pixels (zero fill right)."""
    if n == 0:
        return x
    zeros = np.zeros_like(x[:, :n])
    shifted = np.hstack([x[:, n:], zeros])
    return shifted


def shift_right_zero_np(x, n):
    """Shift 2D array x right by n pixels (zero fill left)."""
    if n == 0:
        return x
    zeros = np.zeros_like(x[:, :n])
    shifted = np.hstack([zeros, x[:, :-n]])
    return shifted

def shift_down_zero_np(x, n):
    """Shift 2D array x down by n pixels (zero fill top)."""
    if n == 0:
        return x
    zeros = np.zeros_like(x[:n, :])
    shifted = np.vstack([zeros, x[:-n, :]])
    return shifted

def shift_up_zero_np(x, n):
    """Shift 2D array x up by n pixels (zero fill bottom)."""
    if n == 0:
        return x
    zeros = np.zeros_like(x[:n, :])
    shifted = np.vstack([x[n:, :], zeros])
    return shifted

def convolve_image(image, kernel_size, kernel_type='gaussian', dim=2):
    """
    Convolve a 2D or 1D image with a specified kernel type and size.

    Args:
        image: 2D or 1D numpy array (image).
        kernel_size: Size of the kernel (int).
        kernel_type: 'gaussian' or 'box'.

    Returns:
        Convolved image (2D numpy array).
    """

    if kernel_type == 'gaussian':
        if dim == 2:
            return gaussian_filter(image, sigma=kernel_size/6)
        elif dim == 1:
            return gaussian_filter1d(image, sigma=kernel_size/2)
    elif kernel_type == 'box':
        if dim == 2:
            kernel = np.ones((kernel_size, kernel_size), dtype=np.float32) / (kernel_size ** 2)
            return convolve2d(image, kernel, mode='same', boundary='fill', fillvalue=0)
        elif dim == 1:
            kernel = np.ones(kernel_size, dtype=np.float32) / kernel_size
            return convolve(image, kernel, mode='same')
    else:
        raise ValueError(f"Invalid kernel type: {kernel_type}")


def image_convolution(imgs, kernel_size, bio_indx=0, filter_indx=0, times=1, kernel_type='gaussian'):
    """
    Applies convolution to images using the specified kernel type and size.
    Uses the convolve_image function for all cases.
    """
    if len(imgs.shape) == 3:
        for _ in range(times):
            imgs[filter_indx, :, :] = convolve_image(imgs[filter_indx, :, :], kernel_size, kernel_type)
    elif len(imgs.shape) == 4:
        for _ in range(times):
            imgs[bio_indx, filter_indx, :, :] = convolve_image(imgs[bio_indx, filter_indx, :, :], kernel_size, kernel_type)
    elif len(imgs.shape) == 2:
        for _ in range(times):
            imgs = convolve_image(imgs, kernel_size, kernel_type)
    else:
        raise ValueError(f"Invalid image shape: {imgs.shape}")
    return imgs

def average_image(imgs):
    '''
    Average image over all frames and return average image
    ''' 
    if type(imgs) == list:
        imgs = np.stack(imgs, axis=0)
    return convert16bit_to_8bit(np.mean(imgs, axis=0))

def detect_blobs(image, min_sigma=10,max_sigma=30,num_sigma=5, threshold=0.15):
    blobs = blob_log(image, min_sigma=min_sigma,max_sigma=max_sigma,num_sigma=num_sigma, threshold=threshold)
    return blobs

def zero_inside_blobs(image, blobs):
    """
    Set pixels inside detected blobs to zero.
    :param image: The input image.
    :param blobs: Detected blobs.
    :return: Image with pixels under blobs set to zero.
    """
    for blob in blobs:
        y, x, r = blob
        y = int(y)
        x = int(x)
        r = int(r)*2
        yy, xx = np.ogrid[-r:r+1, -r:r+1]
        mask = xx**2 + yy**2 < r**2
        y_min = max(y - r, 0)
        y_max = min(y + r + 1, image.shape[0])
        x_min = max(x - r, 0)
        x_max = min(x + r + 1, image.shape[1])
        mask_y1 = max(0, r - y)
        mask_y2 = mask_y1 + (y_max - y_min)
        mask_x1 = max(0, r - x)
        mask_x2 = mask_x1 + (x_max - x_min)
        image[y_min:y_max, x_min:x_max][mask[mask_y1:mask_y2, mask_x1:mask_x2]] = 0
    return image

def zero_outside_blobs(image, blobs):
    """
    Set pixels outside detected blobs to zero.
    :param image: The input image.
    :param blobs: Detected blobs.
    :return: Image with pixels outside blobs set to zero.
    """
    for blob in blobs:
        y, x, r = blob
        y = int(y)
        x = int(x)
        r = int(r)*2
        yy, xx = np.ogrid[-r:r+1, -r:r+1]
        mask = xx**2 + yy**2 >= r**2
        y_min = max(y - r, 0)
        y_max = min(y + r + 1, image.shape[0])
        x_min = max(x - r, 0)
        x_max = min(x + r + 1, image.shape[1])
        mask_y1 = max(0, r - y)
        mask_y2 = mask_y1 + (y_max - y_min)
        mask_x1 = max(0, r - x)
        mask_x2 = mask_x1 + (x_max - x_min)
        image[y_min:y_max, x_min:x_max][mask[mask_y1:mask_y2, mask_x1:mask_x2]] = 0
        # Zero all cells above y_min and below y_max
        image[0:y_min, :] = 0
        image[y_max:, :] = 0
        # Zero all cells left of x_min and right of x_max
        image[:, 0:x_min] = 0
        image[:, x_max:] = 0
    return image

def crop_blobs(image, blobs, update_blobs=True):
    """
    Crop the image to the bounding box of the detected blobs.
    :param image: The input image.
    :param blobs: Detected blobs.
    :return: Cropped image.
    """
    if len(blobs) == 0:
        return image

    y_min = int(np.min(blobs[:, 0] - blobs[:, 2]*4)) #+ int(np.min(blobs[:, 2]))
    y_max = int(np.max(blobs[:, 0] + blobs[:, 2]*4)) #+ int(np.max(blobs[:, 2]))
    x_min = int(np.min(blobs[:, 1] - blobs[:, 2]*4)) #+ int(np.min(blobs[:, 2]))
    x_max = int(np.max(blobs[:, 1] + blobs[:, 2]*4)) #+ int(np.max(blobs[:, 2]))
    # update blobs coordinates
    if update_blobs:
        blobs[:, 0] = blobs[:, 2]*4
        blobs[:, 1] = blobs[:, 2]*4

    return image[y_min:y_max, x_min:x_max]

def crop_center(image, size, center=None):
    """
    Crop the image to the center with the given size.
    :param image: The input image.
    :param size: Tuple (height, width) of the cropped area.
    :param center: Optional tuple (y, x) of the center coordinates. If None, use the image center.
    :return: Cropped image.
    """
    if center is None:
        center = (image.shape[0] // 2, image.shape[1] // 2)
    
    y, x = center
    h, w = size
    y_min = max(y - h // 2, 0)
    y_max = min(y + h // 2, image.shape[0])
    x_min = max(x - w // 2, 0)
    x_max = min(x + w // 2, image.shape[1])
    
    return image[y_min:y_max, x_min:x_max]

# a function that gets a 2D array and blobs and returns a 2D array that x and y of the larest blob is in the center of the array
# the new array is the same size as the input array
# and change the blobs coordinates accordingly,
# writ the function using np.roll
def center_blobs(data, blobs, max_radius=36):
    if len(blobs) == 0:
        return data
    max_blob_idx = np.argmax(blobs[:, 2])
    y, x, r= blobs[max_blob_idx, 0], blobs[max_blob_idx, 1], blobs[max_blob_idx, 2]
    # scale image by the retio of maxradius/r
    if r > max_radius:
        scale_factor = max_radius / r
        data = cv2.resize(data, None, fx=scale_factor, fy=scale_factor, interpolation=cv2.INTER_LINEAR)
        blobs[:, 2] *= scale_factor
        blobs[:, 0] *= scale_factor
        blobs[:, 1] *= scale_factor 
        x = x * scale_factor
        y = y * scale_factor
        # r = r * scale_factor
    center_y, center_x = data.shape[0] // 2, data.shape[1] // 2
    roll_y, roll_x = center_y - int(y), center_x - int(x)
    # update the blobs coordinates
    blobs[:, 0] += roll_y
    blobs[:, 1] += roll_x

    return np.roll(np.roll(data, roll_y, axis=0), roll_x, axis=1)

def gaussian_2d(y, x, y0, x0, sigma, amplitude=1):
    """Returns a 2D Gaussian evaluated at (y, x)."""
    return amplitude * np.exp(-(((y - y0) ** 2 + (x - x0) ** 2) / (2 * sigma ** 2)))

#function that get image and blobs and return the difference between the image and the 2D gaussian fitting

def fit_blobs_and_difference(image, blobs, amplitudes=None):
    """
    image: 2D numpy array
    blobs: array of shape (n_blobs, 3) -> [y, x, sigma]
    amplitudes: optional, array of amplitudes for each blob
    Returns:
        diff: difference image (original - sum of gaussians)
        mse: mean of the squared difference (float)
    """
    out = np.zeros_like(image, dtype=float)
    Y, X = np.indices(image.shape)
    if amplitudes is None:
        amplitudes = []
        # amplitudes = np.ones(len(blobs))
        amplitudes.append(np.mean(image[blobs[0, 0].astype(int)-2:blobs[0, 0].astype(int)+2, blobs[0, 1].astype(int)-2:blobs[0, 1].astype(int)+2]))

    for i, (y0, x0, sigma) in enumerate(blobs):
        out += gaussian_2d(Y, X, y0, x0, sigma, amplitudes[i])
    diff = image - out
    mse = np.mean(diff ** 2)
    return diff, mse


def get_center_of_mass(img):
    """
    Calculate the center of mass (centroid) of a 2D grayscale image.

    Parameters:
        img (np.ndarray): 2D array representing the grayscale image.

    Returns:
        (float, float): (y_center, x_center) of mass.
    """
    if img.ndim != 2:
        raise ValueError("Input image must be a 2D array (grayscale).")
    img = np.asarray(img, dtype=float)
    total = np.sum(img)
    if total == 0:
        return (np.nan, np.nan)  # Avoid division by zero

    H, W = img.shape
    y, x = np.meshgrid(np.arange(H), np.arange(W), indexing='ij')
    y_center = np.sum(y * img) / total
    x_center = np.sum(x * img) / total
    return (y_center, x_center)


# count the number of suturated pixels in the image
def count_saturated_pixels(image, threshold=65535): 
    """
    Count the number of saturated pixels in the image.
    :param image: The input image.
    :param threshold: The saturation threshold.
    :return: Number of saturated pixels.
    """
    return np.sum(image >= threshold)

def angular_spectrum(sourceWave, wavelength, z, xDim, yDim,refractiveIndex, discardEvanescentWave=False):
    xPixSize = xDim / sourceWave.shape[0]
    xMaxAngleDeg = np.asin(wavelength / (2 * xPixSize)) # 2 - pixel is one period
    yPixSize = yDim / sourceWave.shape[1]
    yMaxAngleDeg = np.asin(wavelength / (2 * yPixSize)) # 2 - pixel is one period

    k = 2 * np.pi / wavelength
    xs = sourceWave.shape[0]
    ys = sourceWave.shape[1]
    mx = np.fix(xs / 2)
    my = np.fix(ys / 2)
    x = np.linspace(-my,ys-my-1,ys) / yDim
    y = np.linspace(-mx,xs-mx-1,xs) / xDim
    [dx, dy] = np.meshgrid(x, y)
    mu = 1 - ((wavelength * dx) ** 2 + (wavelength * dy)** 2)
    trans = np.exp(1j*k*z*np.sqrt(mu)*refractiveIndex)

    targetWave = np.fft.ifft2(np.fft.ifftshift(trans * np.fft.fftshift(np.fft.fft2((sourceWave)))))
    return targetWave

def calculate_entropy(img):
    entropy = skimage.measure.shannon_entropy(img)
    return entropy


def compare_texture_glcm(img1, img2, prop='contrast', distances=[1], angles=[0]):
    """Compare texture using GLCM and a chosen property (e.g., 'contrast')."""
    glcm1 = graycomatrix(img1, distances=distances, angles=angles, symmetric=True, normed=True)
    glcm2 = graycomatrix(img2, distances=distances, angles=angles, symmetric=True, normed=True)
    p1 = graycoprops(glcm1, prop)[0, 0]
    p2 = graycoprops(glcm2, prop)[0, 0]
    return abs(p1 - p2)

def compare_texture_lbp(img1, img2, radius=3, n_points=24):
    """Compare texture using Local Binary Patterns histogram distance."""
    lbp1 = local_binary_pattern(img1, n_points, radius, method='uniform')
    lbp2 = local_binary_pattern(img2, n_points, radius, method='uniform')
    # Histograms
    hist1, _ = np.histogram(lbp1.ravel(), bins=np.arange(0, n_points+3), density=True)
    hist2, _ = np.histogram(lbp2.ravel(), bins=np.arange(0, n_points+3), density=True)
    # Histogram intersection
    score = np.sum(np.minimum(hist1, hist2))
    return score  # 1.0 = identical

def keypoint_matching(img1, img2, method='ORB'):
    """Count the number of matched keypoints using ORB or BRISK."""
    if method == 'ORB':
        detector = cv2.ORB_create()
    elif method == 'BRISK':
        detector = cv2.BRISK_create()
    else:
        raise ValueError("Unsupported method")
    
    kp1, des1 = detector.detectAndCompute(img1, None)
    kp2, des2 = detector.detectAndCompute(img2, None)
    if des1 is None or des2 is None:
        return 0

    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    return len(matches)


def compare_texture_wavelet(img1, img2, wavelet='db1'):
    """Compare texture using wavelet transform energy difference."""
    c1 = pywt.dwt2(img1, wavelet)
    c2 = pywt.dwt2(img2, wavelet)
    # Approximation coefficients
    A1 = c1[0]
    A2 = c2[0]
    return np.mean((A1 - A2) ** 2), A1, A2  # MSE of wavelet approx

def compare_texture_wavelet_high(img1, img2, wavelet='db1'):
    """Compare texture using wavelet transform energy difference."""
    c1 = pywt.dwt2(img1, wavelet)
    c2 = pywt.dwt2(img2, wavelet)
    # Approximation coefficients
    A1 = np.sqrt(c1[1][0]**2 + c1[1][1]**2 + c1[1][2]**2)
    A2 = np.sqrt(c2[1][0]**2 + c2[1][1]**2 + c2[1][2]**2)
    return np.mean((A1 - A2) ** 2), A1, A2  # MSE of wavelet approx

def convert16bit_to_8bit(img16):
    """
    Convert a 16-bit image (numpy array) to 8-bit.
    Handles arbitrary intensity range.
    """
    img16 = img16.astype(np.float32)
    # Optionally: clip to avoid outliers
    min_val, max_val = img16.min(), img16.max()
    # Prevent division by zero
    if max_val == min_val:
        return np.zeros_like(img16, dtype=np.uint8)
    img8 = 255 * (img16 - min_val) / (max_val - min_val)
    return img8.astype(np.uint8)

def image_entropy_16bit(img):
    histogram, _ = np.histogram(img, bins=65536, range=(0, 65535), density=True)
    histogram = histogram[histogram > 0]
    return -np.sum(histogram * np.log2(histogram))

def my_cmplx_cross_corr(x, y, mode):
    delta = 1e-8

    if mode == 0:
        x[0] += delta * 100
        y[0] += delta * 100
        M = np.corrcoef(x, y)
        return np.real(M[0, 1])

    elif mode == 1:
        x[0] += delta * 100
        y[0] += delta * 100
        M = np.corrcoef(abs(x)**2, abs(y)**2)
        return np.real(M[0, 1])

    elif mode == 2:
        mean_x = np.mean(x)
        mean_y = np.mean(y)
        mean_abs_x = np.mean(abs(x - mean_x)) + delta
        mean_abs_y = np.mean(abs(y - mean_y)) + delta
        return 1 - np.mean(abs((x - mean_x) / mean_abs_x - (y - mean_y) / mean_abs_y))

    elif mode == 3:
        x = abs(x)**2
        y = abs(y)**2
        mean_x = np.mean(x)
        mean_y = np.mean(y)
        mean_abs_x = np.mean(abs(x - mean_x)) + delta
        mean_abs_y = np.mean(abs(y - mean_y)) + delta
        return 1 - np.mean(abs((x - mean_x) / mean_abs_x - (y - mean_y) / mean_abs_y))

    elif mode == 4:
        ang = np.angle(x * np.conj(y) / (np.linalg.norm(x) * np.linalg.norm(y)))
        mean_x = np.mean(abs(x)) * np.exp(1j * ang / 2)
        mean_y = np.mean(abs(y)) * np.exp(-1j * ang / 2)
        sigma_x = np.sqrt(np.var(x))
        sigma_y = np.sqrt(np.var(y))
        return np.real(np.sum((x - mean_x) * np.conj(y - mean_y)) / (sigma_y * sigma_x * len(x)))
    

def check_curr(data, start, step_size, end_indx, min_time, gap, max_time, coeffs):
    total_score = 0
    err_plot = np.zeros((2, len(range(min_time + coeffs[0], max_time, gap))))
    count = 1
    delta = 1e-4
    sum_int = delta
 
    for t in range(min_time + coeffs[0], max_time, gap):
        prof1 = data[start:end_indx:step_size, t - coeffs[0]]
        prof2 = data[start:end_indx:step_size, t]
        if np.max(abs(prof1)) > delta and np.max(abs(prof2)) > delta:
            curr_int = min(np.sum(abs(prof1)**2), np.sum(abs(prof2)**2))
            sum_int += curr_int

            corr = my_cmplx_cross_corr(prof1, prof2, coeffs[1])
            total_score += curr_int * (1 - np.real(corr))

            # err_plot[0, count - 1] = 1 - corr
            # err_plot[1, count - 1] = curr_int
            count += 1

    total_score /= sum_int
    return total_score

# ---- PSNR ----
def compute_psnr(img1, img2):
    """Compute Peak Signal-to-Noise Ratio (PSNR) between two images."""
    return peak_signal_noise_ratio(img1, img2, data_range=img1.max() - img1.min())

# ---- SSIM ----
def compute_ssim(img1, img2):
    """Compute Structural Similarity Index (SSIM) between two images."""
    if img1.ndim == 3:
        # multichannel for color images
        return structural_similarity(img1, img2, channel_axis=-1, data_range=img1.max() - img1.min())
    else:
        return structural_similarity(img1, img2, data_range=img1.max() - img1.min())

# ---- MSE ----
def compute_mse(img1, img2):
    """Compute Mean Squared Error (MSE) between two images."""
    return mean_squared_error(img1, img2)

# # ---- FSIM ----
# def compute_fsim(img1, img2):
#     """Compute Feature Similarity Index (FSIM) between two images."""
#     # Install sewar: pip install sewar
#     return fsim(img1, img2)[0]

# # ---- VIF ----
# def compute_vif(img1, img2):
#     """Compute Visual Information Fidelity (VIF) between two images."""
#     # Install sewar: pip install sewar
#     return vifp(img1, img2) 

def compute_snr(image):
    """
    Compute Signal-to-Noise Ratio (SNR) for an image.
    SNR = mean / stddev (higher = less noise, more signal)
    """
    img = image.astype(np.float32)
    mean_signal = np.mean(img)
    std_noise = np.std(img)
    return mean_signal / std_noise if std_noise > 0 else float('inf')

def estimate_gaussian_noise(image, kernel_size=3):
    """
    Estimate the standard deviation of Gaussian noise in an image by
    subtracting a median-filtered version.
    """
    img = image.astype(np.float32)
    denoised = cv2.medianBlur(image, kernel_size)
    noise = img - denoised.astype(np.float32)
    sigma = np.std(noise)
    return sigma

def detect_blur_laplacian(image):
    """
    Blur detection using the variance of the Laplacian.
    Higher variance = sharper image; lower = blurrier.
    """
    laplacian_var = cv2.Laplacian(image, cv2.CV_64F).var()
    return laplacian_var


def detect_blur_wavelet(image, wavelet='haar'):
    """
    Blur detection using wavelet detail coefficients.
    Returns total energy in high-frequency details (lower = blurrier).
    """
    coeffs2 = pywt.dwt2(image, wavelet)
    LL, (LH, HL, HH) = coeffs2
    detail_energy = np.sqrt(np.sum(LH**2) + np.sum(HL**2) + np.sum(HH**2))
    return detail_energy

def sift_keypoint_matches(img1, img2):
    """Count the number of good SIFT keypoint matches between two images."""
    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(img1, None)
    kp2, des2 = sift.detectAndCompute(img2, None)

    if des1 is None or des2 is None:
        return 0

    bf = cv2.BFMatcher()
    matches = bf.knnMatch(des1, des2, k=2)
    # Ratio test
    good = []
    for m, n in matches:
        if m.distance < 0.75 * n.distance:
            good.append(m)
    return len(good)

def compare_histograms(img1, img2, method='correlation'):
    """
    Compare histograms using the specified method.
    Available: 'correlation', 'chi-square', 'intersection', 'bhattacharyya'
    """
    hist1 = cv2.calcHist([img1], [0], None, [256], [0, 256])
    hist2 = cv2.calcHist([img2], [0], None, [256], [0, 256])
    hist1 = cv2.normalize(hist1, hist1).flatten()
    hist2 = cv2.normalize(hist2, hist2).flatten()

    methods = {
        'correlation': cv2.HISTCMP_CORREL,
        'chi-square': cv2.HISTCMP_CHISQR,
        'intersection': cv2.HISTCMP_INTERSECT,
        'bhattacharyya': cv2.HISTCMP_BHATTACHARYYA,
    }
    if method not in methods:
        raise ValueError("Unknown method")
    return cv2.compareHist(hist1, hist2, methods[method])


def compute_affine_and_homography(img1, img2):
    """Estimate affine and homography transforms and return residual error metrics."""

    # Detect ORB keypoints and descriptors
    orb = cv2.ORB_create(500)
    kp1, des1 = orb.detectAndCompute(img1, None)
    kp2, des2 = orb.detectAndCompute(img2, None)
    
    if des1 is None or des2 is None:
        raise ValueError("No descriptors found in one or both images")
    
    # Match descriptors
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    matches = sorted(matches, key=lambda x: x.distance)
    
    # Extract matched points
    pts1 = np.float32([kp1[m.queryIdx].pt for m in matches])
    pts2 = np.float32([kp2[m.trainIdx].pt for m in matches])
    
    # Affine
    affine, inliers_affine = cv2.estimateAffine2D(pts1, pts2, method=cv2.RANSAC)
    if affine is not None:
        pts1_affine = cv2.transform(np.array([pts1]), affine)[0]
        affine_error = np.linalg.norm(pts1_affine - pts2, axis=1).mean()
    else:
        affine_error = None
    
    # Homography
    H, inliers_h = cv2.findHomography(pts1, pts2, cv2.RANSAC)
    if H is not None:
        pts1_hom = cv2.perspectiveTransform(np.array([pts1]), H)[0]
        homography_error = np.linalg.norm(pts1_hom - pts2, axis=1).mean()
    else:
        homography_error = None

    return {
        'affine_matrix': affine,
        'affine_residual': affine_error,
        'homography_matrix': H,
        'homography_residual': homography_error
    }

def fft_difference(img1, img2):
    """Return the MSE between the log-magnitude of FFTs of two images."""
    f1 = np.fft.fft2(img1)
    f2 = np.fft.fft2(img2)
    f1_shift = np.fft.fftshift(f1)
    f2_shift = np.fft.fftshift(f2)
    mag1 = np.log(np.abs(f1_shift) + 1)
    mag2 = np.log(np.abs(f2_shift) + 1)
    return (mag1 - mag2) ** 2, mag1, mag2