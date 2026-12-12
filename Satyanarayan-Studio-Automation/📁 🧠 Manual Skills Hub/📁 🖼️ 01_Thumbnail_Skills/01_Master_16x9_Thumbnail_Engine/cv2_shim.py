"""Lightweight OpenCV shim for Termux environment without heavy C++ binaries.
Implements OpenCV functions used by viral-thumbnail-master using numpy, scipy, and PIL.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

MORPH_RECT = 0
MORPH_CROSS = 1
MORPH_ELLIPSE = 2

INTER_NEAREST = 0
INTER_LINEAR = 1
INTER_CUBIC = 2
INTER_AREA = 3

BORDER_CONSTANT = 0
BORDER_REPLICATE = 1


def getStructuringElement(shape, ksize):
    kw, kh = ksize
    if shape == MORPH_ELLIPSE:
        y, x = np.ogrid[-kh // 2 : kh // 2 + 1, -kw // 2 : kw // 2 + 1]
        mask = (x * x) / max(1, (kw // 2) ** 2) + (y * y) / max(1, (kh // 2) ** 2) <= 1
        return mask.astype(np.uint8)
    return np.ones((kh, kw), dtype=np.uint8)


def GaussianBlur(src, ksize, sigmaX, dst=None, sigmaY=0, borderType=BORDER_CONSTANT):
    if sigmaY == 0:
        sigmaY = sigmaX
    if src.ndim == 2:
        return ndimage.gaussian_filter(src.astype(np.float32), sigma=(sigmaY, sigmaX)).astype(src.dtype)
    out = np.zeros_like(src)
    for c in range(src.shape[2]):
        out[..., c] = ndimage.gaussian_filter(src[..., c].astype(np.float32), sigma=(sigmaY, sigmaX))
    return out


def dilate(src, kernel, dst=None, iterations=1):
    kh, kw = kernel.shape[:2]
    # Fast hierarchical downsampling for massive kernels on high-res images
    scale = max(1, max(kh, kw) // 8)
    if scale > 1 and src.ndim == 2:
        small = src[::scale, ::scale]
        skh, skw = max(1, kh // scale), max(1, kw // scale)
        skernel = getStructuringElement(MORPH_ELLIPSE, (skw, skh))
        d_small = ndimage.grey_dilation(small, structure=skernel)
        pil_d = Image.fromarray(d_small).resize((src.shape[1], src.shape[0]), Image.Resampling.BILINEAR)
        return np.array(pil_d)
    return ndimage.grey_dilation(src, structure=kernel)


def erode(src, kernel, dst=None, iterations=1):
    kh, kw = kernel.shape[:2]
    scale = max(1, max(kh, kw) // 8)
    if scale > 1 and src.ndim == 2:
        small = src[::scale, ::scale]
        skh, skw = max(1, kh // scale), max(1, kw // scale)
        skernel = getStructuringElement(MORPH_ELLIPSE, (skw, skh))
        e_small = ndimage.grey_erosion(small, structure=skernel)
        pil_e = Image.fromarray(e_small).resize((src.shape[1], src.shape[0]), Image.Resampling.BILINEAR)
        return np.array(pil_e)
    return ndimage.grey_erosion(src, structure=kernel)


def resize(src, dsize, fx=0, fy=0, interpolation=INTER_LINEAR):
    w, h = dsize
    pil_img = Image.fromarray(src)
    resample = Image.Resampling.BILINEAR if interpolation in (INTER_LINEAR, INTER_AREA) else Image.Resampling.NEAREST
    out = pil_img.resize((w, h), resample=resample)
    return np.array(out)


def warpAffine(src, M, dsize, dst=None, flags=INTER_LINEAR, borderMode=BORDER_CONSTANT, borderValue=0):
    pil_img = Image.fromarray(src)
    w, h = dsize
    matrix = (M[0, 0], M[0, 1], M[0, 2], M[1, 0], M[1, 1], M[1, 2])
    out = pil_img.transform((w, h), Image.Transform.AFFINE, matrix, resample=Image.Resampling.BILINEAR)
    return np.array(out)


def line(img, pt1, pt2, color, thickness=1):
    pil_img = Image.fromarray(img)
    draw = ImageDraw.Draw(pil_img)
    draw.line([pt1, pt2], fill=tuple(color), width=thickness)
    img[:] = np.array(pil_img)
    return img


def circle(img, center, radius, color, thickness=1):
    pil_img = Image.fromarray(img)
    draw = ImageDraw.Draw(pil_img)
    x, y = center
    bbox = [x - radius, y - radius, x + radius, y + radius]
    if thickness == -1:
        draw.ellipse(bbox, fill=tuple(color))
    else:
        draw.ellipse(bbox, outline=tuple(color), width=thickness)
    img[:] = np.array(pil_img)
    return img
