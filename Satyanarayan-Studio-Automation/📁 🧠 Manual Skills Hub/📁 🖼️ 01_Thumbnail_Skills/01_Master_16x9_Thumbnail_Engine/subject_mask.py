#!/usr/bin/env python3
"""Face-aware subject mask (white = subject) for thumbnail.py --style behind.

  python3 scripts/subject_mask.py art.png subj_mask.png
Needs opencv-python (cv2) and numpy. Works best on dark or plain backgrounds. Always check the result by eye.
"""
import os
import sys

import cv2
import numpy as np


def main(src, dst):
    img = cv2.imread(src)
    if img is None:
        raise SystemExit(f"cannot read {src}")
    h, w = img.shape[:2]
    casc = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml"))
    faces = casc.detectMultiScale(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 1.1, 5, minSize=(w // 14, w // 14))
    if len(faces) == 0:
        raise SystemExit("no face found: use --style box instead, or cut the subject out in Canva or remove.bg")
    fx, fy, fw, fh = max(faces, key=lambda f: f[2] * f[3])
    x0, x1 = max(0, fx - int(fw * 0.9)), min(w, fx + fw + int(fw * 0.7))
    y0 = max(0, fy - int(fh * 0.75))
    m = np.full((h, w), cv2.GC_BGD, np.uint8)
    m[y0:h, x0:x1] = cv2.GC_PR_BGD
    m[max(0, fy - int(fh * 0.55)):h, max(0, fx - int(fw * 0.35)):min(w, fx + fw + int(fw * 0.35))] = cv2.GC_PR_FGD
    m[fy + int(fh * 0.15):fy + int(fh * 0.85), fx + int(fw * 0.15):fx + int(fw * 0.85)] = cv2.GC_FGD
    m[min(h - 1, fy + fh + 40):h, max(0, fx - 20):min(w, fx + fw + 20)] = cv2.GC_FGD
    small = cv2.resize(img, (w // 2, h // 2))
    ms = cv2.resize(m, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST)
    cv2.grabCut(small, ms, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    out = np.where((ms == cv2.GC_FGD) | (ms == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    out = cv2.morphologyEx(out, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    out = cv2.morphologyEx(out, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    out = cv2.GaussianBlur(cv2.resize(out, (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), 2)
    cv2.imwrite(dst, out)
    print(f"wrote {dst}. Check it: white = subject. If edges are bad, use --style box.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
