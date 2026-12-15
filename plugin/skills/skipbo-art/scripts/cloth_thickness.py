"""Thickness of the teal cloth: 2 x max distance to the edge (chamfer distance), and median width of the sleeve
(2 x the 75th-percentile of the distance ridge). usage: thick.py <scratch> <png>..."""
import sys, numpy as np; sys.path.insert(0, sys.argv[1]); import pngio
for f in sys.argv[2:]:
    im = pngio.read_png(f).astype(float) / 255; c = im[..., :3]; a = im[..., 3] > 0.5
    teal = a & (c[..., 2] > c[..., 0] + 0.05)
    d = np.zeros(teal.shape); m = teal.copy(); k = 0
    while m.any():
        k += 1; d[m] = k; p = np.pad(m, 1); m = m & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    # ridge = local maxima of d
    p = np.pad(d, 1); ridge = teal & (d >= p[:-2, 1:-1]) & (d >= p[2:, 1:-1]) & (d >= p[1:-1, :-2]) & (d >= p[1:-1, 2:]) & (d > 3)
    print("%-22s maxwidth %3d  ridge-median width %5.1f  teal area %6d" % (f.replace('\\','/').split('/')[-2][-12:] + '/' + f.split('/')[-1][:14], 2 * d.max(), 2 * np.median(d[ridge]), teal.sum()))
