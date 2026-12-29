#!/usr/bin/env python3
"""Before/after: warps a 3ds Max viewport screenshot onto the geometry of its final image (same camera), so a wipe is pixel-aligned.
Output: reports/<project>/before/<stem>.jpg (same ratio as the final; black where the viewport does not reach).
usage: align_before.py <project> <final_image> <viewport_image>      stem = final file name
Prints the ECC score: above ~0.5 = same camera; check the result by eye (also written as <stem>-check.jpg in /tmp)."""
import sys, pathlib, cv2, numpy as np


def edges(im):
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
    m = np.minimum(np.hypot(cv2.Sobel(g, 5, 1, 0), cv2.Sobel(g, 5, 0, 1)), 60)
    return cv2.GaussianBlur(m, (0, 0), 1).astype("float32")


def main():
    pid, fp, vp = sys.argv[1:4]; stem = pathlib.Path(fp).stem
    f = cv2.imread(fp); b = cv2.imread(vp)[4:-4, 4:-4]          # 4 px = viewport frame line
    H0, W0 = f.shape[:2]; k = 1000 / W0
    fs = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = fs.shape[:2]
    e1, gb = edges(fs), edges(b); best = None; pad = 250
    E = cv2.copyMakeBorder(e1, pad, pad, pad, pad, cv2.BORDER_CONSTANT)
    for sc in np.arange(.45, 1.75, .02):                          # rough scale + position
        c = cv2.resize(gb, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); ox = oy = 0
        if c.shape[0] > E.shape[0] or c.shape[1] > E.shape[1]:
            ch, cw = min(c.shape[0], h), min(c.shape[1], w); oy, ox = (c.shape[0] - ch) // 2, (c.shape[1] - cw) // 2
            c = c[oy:oy + ch, ox:ox + cw]
        _, m, _, l = cv2.minMaxLoc(cv2.matchTemplate(E, c, cv2.TM_CCOEFF_NORMED))
        m *= min(1, c.shape[0] * c.shape[1] / (h * w)) ** .3
        if best is None or m > best[0]:
            best = (m, sc, l[0] - pad - ox, l[1] - pad - oy)
    _, sc, tx, ty = best
    M = np.float32([[1 / sc, 0, -tx / sc], [0, 1 / sc, -ty / sc], [0, 0, 1]])
    for g in (9, 5):                                              # fine homography
        cc, M = cv2.findTransformECC(e1, gb, M, cv2.MOTION_HOMOGRAPHY, (3, 200, 1e-6), None, g)
    ow = 2400 if W0 >= H0 else 2000; oh = round(ow * H0 / W0); s = 1000 / ow
    out = cv2.warpPerspective(b, M @ np.diag([s, s, 1]), (ow, oh), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP)
    od = pathlib.Path(f"reports/{pid}/before"); od.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(od / f"{stem}.jpg"), out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    cv2.imwrite(f"/tmp/{stem}-check.jpg", cv2.addWeighted(fs, .5, cv2.resize(out, (w, h)), .5, 0))
    print(stem, "ecc", round(float(cc), 3))


if __name__ == "__main__":
    main()
