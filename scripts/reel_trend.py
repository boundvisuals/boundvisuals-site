#!/usr/bin/env python3
"""Trend reels: SILENT 1080x1920 edits cut to the BPM of a trending Instagram song (Vítor Hugo adds the song in the app).

usage: reel_trend.py <src_dir> <project_id> [date ...]
  src_dir    = folder with the project's ORIGINAL finals (files named as in reports/<p>/ig, i.e. <sub>/<file>)
  Reads config/reels_plan.yml (entries for this project; only the given dates if any) and writes
  reports/<p>/reel/trend-<date>.mp4 + trend-<date>-cover.jpg.

Styles (all cut on the beat; rotate them, never the same style twice in a row):
  beatcut   hard cuts every 2 beats over details + wides, micro push-in, soft flash every bar
  reveal    tight detail opening slowly to the whole image, 3 images
  details   one image, 5 details at 1 beat each, then the whole image (×2 images)
  split     3 horizontal bands sliding in on the beat, then one image full screen
  whip      whip-pan transitions (directional motion blur) between images
  grid      6 images pop into a grid on the beat, one cell grows to full screen
  swipe     carousel swipe (like an Instagram carousel) on the beat
  series    slow edge-to-edge pans (calm, for slow songs)
  zoomcut   fast punch-ins (1 → 2 → 3 steps deeper) on the beat, then back to the whole image
  mirror    split vertical mirror reveal: the image opens from the centre line
Every reel: optional hook text in the first 2 bars (brand typeface), small end tag "Vítor Hugo · Bound Visuals".
"""
import math, pathlib, subprocess, sys
import cv2
import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
BG = (12, 12, 11)  # BGR of #0b0c0c
FONT = pathlib.Path(__file__).resolve().parent / "fonts" / "VisbyCF-DemiBold.ttf"
FONT_L = pathlib.Path(__file__).resolve().parent / "fonts" / "VisbyCF-Medium.ttf"
cv2.setNumThreads(2)


def ease(t):
    t = min(max(t, 0.0), 1.0); return t * t * (3 - 2 * t)


def ease_out(t):
    t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** 3


class Img:
    """Original image + pyramid, so any box renders sharp and sub-pixel smooth."""
    def __init__(self, path):
        a = cv2.imread(str(path), cv2.IMREAD_COLOR)
        if a is None:
            a = cv2.cvtColor(np.array(Image.open(path).convert("RGB")), cv2.COLOR_RGB2BGR)
        self.pyr = [a]
        while max(self.pyr[-1].shape[:2]) > 1400:
            self.pyr.append(cv2.pyrDown(self.pyr[-1]))
        self.h, self.w = a.shape[:2]
        self._blur = None

    def view(self, box, ow=W, oh=H):
        """box = (x0, y0, x1, y1) in original pixels → ow×oh frame."""
        x0, y0, x1, y1 = box
        s = (x1 - x0) / ow            # source px per output px
        lvl = 0
        while lvl + 1 < len(self.pyr) and s / 2 >= 1.0:
            s /= 2; lvl += 1
        f = 2 ** lvl; src = self.pyr[lvl]
        sx = (x1 - x0) / f / ow; sy = (y1 - y0) / f / oh
        M = np.float32([[sx, 0, x0 / f], [0, sy, y0 / f]])
        return cv2.warpAffine(src, M, (ow, oh), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)

    def box(self, cx, cy, h, ratio=W / H):
        ch = min(h * self.h, self.h); cw = ch * ratio
        if cw > self.w:
            cw = self.w; ch = cw / ratio
        x0 = min(max(cx * self.w - cw / 2, 0), self.w - cw); y0 = min(max(cy * self.h - ch / 2, 0), self.h - ch)
        return (x0, y0, x0 + cw, y0 + ch)

    def blurred(self):
        if self._blur is None:
            b = self.view(self.box(0.5, 0.5, 1.0), W // 4, H // 4)
            b = cv2.GaussianBlur(b, (0, 0), 18)
            self._blur = cv2.resize((b * 0.55).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
        return self._blur

    def fit(self, scale=1.0, bg=None):
        """Whole image, never cropped, centred on its own blurred copy (or bg colour)."""
        fw = W * scale; fh = fw * self.h / self.w
        if fh > H * scale:
            fh = H * scale; fw = fh * self.w / self.h
        fw, fh = int(round(fw)), int(round(fh))
        out = (self.blurred().copy() if bg is None else np.full((H, W, 3), bg, np.uint8))
        im = self.view((0, 0, self.w, self.h), fw, fh)
        x, y = (W - fw) // 2, (H - fh) // 2
        out[y:y + fh, x:x + fw] = im
        return out


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))


def full_box(im):
    """Box of the whole image placed as a 9:16 window (letterboxed in source coords) — used to zoom from detail to fit."""
    r = W / H
    if im.w / im.h > r:
        bw = im.w; bh = bw / r
    else:
        bh = im.h; bw = bh * r
    cx, cy = im.w / 2, im.h / 2
    return (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)


def view_on_blur(im, box):
    """Like view() but outside-the-image areas show the blurred copy (for zoom-outs past the image edges)."""
    x0, y0, x1, y1 = box
    if x0 >= -0.5 and y0 >= -0.5 and x1 <= im.w + 0.5 and y1 <= im.h + 0.5:
        return im.view(box)
    out = im.blurred().copy()
    sx = W / (x1 - x0); sy = H / (y1 - y0)
    ix0, iy0 = max(x0, 0), max(y0, 0); ix1, iy1 = min(x1, im.w), min(y1, im.h)
    ow, oh = int(round((ix1 - ix0) * sx)), int(round((iy1 - iy0) * sy))
    if ow > 2 and oh > 2:
        px, py = int(round((ix0 - x0) * sx)), int(round((iy0 - y0) * sy))
        ow, oh = min(ow, W - px), min(oh, H - py)
        out[py:py + oh, px:px + ow] = im.view((ix0, iy0, ix1, iy1), ow, oh)
    return out


# ---------------- shots ----------------
class Edit:
    def __init__(self, bpm):
        self.beat = 60.0 / bpm
        self.frames = []          # callables f(t_local) → frame, with durations
        self.dur = []

    def add(self, fn, beats):
        self.frames.append(fn); self.dur.append(beats * self.beat)

    def total(self):
        return sum(self.dur)


def shot_push(im, box, amount=0.05):
    def f(t, d):
        k = 1 - amount * ease(t / d)
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        bw, bh = (box[2] - box[0]) * k, (box[3] - box[1]) * k
        return im.view((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2))
    return f


def shot_reveal(im, box):
    fb = full_box(im)
    def f(t, d):
        u = ease(min(t / (d * 0.85), 1))
        return view_on_blur(im, lerp(box, fb, u))
    return f


def shot_fit(im, grow=0.03):
    def f(t, d):
        return im.fit(1.0 - grow + grow * ease(t / d))
    return f


def shot_pan(im):
    a = im.box(0.0, 0.5, 1.0); b = im.box(1.0, 0.5, 1.0)
    if im.h > im.w:   # portrait: vertical drift
        a = im.box(0.5, 0.0, 0.8); b = im.box(0.5, 1.0, 0.8)
    def f(t, d):
        return im.view(lerp(a, b, ease(t / d)))
    return f


def motion_blur(fr, k, horiz=True):
    k = max(3, int(k) | 1)
    ker = np.zeros((k, k), np.float32)
    if horiz:
        ker[k // 2, :] = 1.0 / k
    else:
        ker[:, k // 2] = 1.0 / k
    return cv2.filter2D(fr, -1, ker)


# ---------------- styles ----------------
def details_of(im, crops, n):
    """n 9:16 boxes: hand crops first (story crops, then post crops reshaped), then tighter variants of them."""
    out = [im.box(*c) for c in crops]
    k = 0
    while len(out) < n and crops:
        cx, cy, h = crops[k % len(crops)]
        out.append(im.box(cx, cy, max(0.38, h * (0.62 if k < len(crops) else 0.48))))
        k += 1
    while len(out) < n:
        out.append(im.box(0.5, 0.5, 0.6 - 0.05 * len(out)))
    return out[:n]


def build(style, imgs, crops, bpm, rng):
    e = Edit(bpm)
    if style == "beatcut":
        seq = []
        for i, im in enumerate(imgs):
            for b in details_of(im, crops[i], 3):
                seq.append((im, b))
        for j, (im, b) in enumerate(seq[:12]):
            e.add(shot_push(im, b, 0.06), 2)
        e.add(shot_fit(imgs[0]), 4)
    elif style == "reveal":
        for i, im in enumerate(imgs[:3]):
            b = details_of(im, crops[i], 1)[0]
            cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            bh = (b[3] - b[1]) * 0.45; bw = bh * W / H
            e.add(shot_reveal(im, (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)), 8)
    elif style == "details":
        for i, im in enumerate(imgs[:2]):
            for b in details_of(im, crops[i], 5):
                e.add(shot_push(im, b, 0.04), 1)
            e.add(shot_fit(im), 4)
    elif style == "split":
        e.add(split_shot(imgs[:3], e.beat), 8)
        e.add(split_shot(imgs[3:6] or imgs[:3][::-1], e.beat), 8)
        e.add(shot_fit(imgs[0]), 4)
    elif style == "whip":
        for i, im in enumerate(imgs[:6]):
            b = details_of(im, crops[i], 1)[0]
            e.add(whip_shot(im, b, e.beat * 4, first=(i == 0), last=(i == min(5, len(imgs) - 1))), 4)
    elif style == "grid":
        e.add(grid_shot(imgs[:6], e.beat), 12)
        e.add(shot_fit(imgs[0]), 4)
    elif style == "swipe":
        e.add(swipe_shot(imgs[:6], e.beat * 2), 2 * min(6, len(imgs)) + 2)
    elif style == "series":
        for im in imgs[:4]:
            e.add(shot_pan(im), 8)
    elif style == "zoomcut":
        for i, im in enumerate(imgs[:3]):
            b = details_of(im, crops[i], 1)[0]
            cx, cy = (b[0] + b[2]) / 2 / im.w, (b[1] + b[3]) / 2 / im.h
            for h in (1.0, 0.62, 0.40):
                e.add(shot_push(im, im.box(cx, cy, h), 0.03), 1)
            e.add(shot_fit(im), 3)
    elif style == "beforeafter":
        for i, im in enumerate(imgs):
            e.add(beforeafter_shot(im.before, im, crops[i], e.beat, flip=i % 2 == 1), 8)
        e.add(stack_shot(imgs[0].before, imgs[0]), 6)
    elif style == "mirror":
        for im in imgs[:3]:
            e.add(mirror_shot(im), 6)
    else:
        raise SystemExit(f"unknown style {style}")
    return e


def split_shot(imgs, beat):
    bands = len(imgs); bh = H // bands
    tiles = [im.view(im.box(0.5, 0.5, 1.0, W / bh), W, bh) for im in imgs]
    base = imgs[0].blurred()
    def f(t, d):
        out = base.copy()
        for k, tile in enumerate(tiles):
            u = ease_out((t - k * beat + beat * 0.6) / (beat * 0.9))
            if u <= 0:
                continue
            dx = int((1 - u) * W) * (1 if k % 2 == 0 else -1)
            drift = int((t / d) * 40) * (-1 if k % 2 == 0 else 1)
            x = dx + drift
            y = k * bh
            src = tile
            if x >= 0:
                out[y:y + bh, x:W] = src[:, :W - x] if x < W else out[y:y + bh, x:W]
            else:
                out[y:y + bh, 0:W + x] = src[:, -x:]
        for k in range(1, bands):      # thin gutters
            out[k * bh - 3:k * bh + 3] = BG
        return out
    return f


def whip_shot(im, box, dur, first, last):
    def f(t, d):
        fr = im.view(lerp(box, (box[0] + (box[2] - box[0]) * 0.04, box[1], box[2] + (box[2] - box[0]) * 0.04, box[3]), t / d))
        tail = 0.22
        if not last and t > d - tail:
            u = (t - (d - tail)) / tail
            fr = np.roll(fr, -int(ease(u) * W * 0.6), axis=1); fr = motion_blur(fr, 9 + 120 * u)
        if not first and t < tail:
            u = 1 - t / tail
            fr = np.roll(fr, int(ease(u) * W * 0.6), axis=1); fr = motion_blur(fr, 9 + 120 * u)
        return fr
    return f


def grid_shot(imgs, beat):
    cols, rows = 2, 3; g = 10
    cw, ch = (W - g * (cols + 1)) // cols, (H - g * (rows + 1)) // rows
    cells = []
    for k, im in enumerate(imgs[:cols * rows]):
        r, c = divmod(k, cols)
        cells.append((im, g + c * (cw + g), g + r * (ch + g)))
    tiles = [im.view(im.box(0.5, 0.5, 1.0, cw / ch), cw, ch) for im, _, _ in cells]
    def f(t, d):
        out = np.full((H, W, 3), BG, np.uint8)
        grow_t = d - 4 * beat
        for k, ((im, x, y), tile) in enumerate(zip(cells, tiles)):
            u = ease_out((t - k * beat) / (beat * 0.6))
            if u <= 0:
                continue
            s = 0.85 + 0.15 * u
            tw, th = int(cw * s), int(ch * s)
            tt = cv2.resize(tile, (tw, th), interpolation=cv2.INTER_AREA)
            ox, oy = x + (cw - tw) // 2, y + (ch - th) // 2
            a = min(1.0, u)
            out[oy:oy + th, ox:ox + tw] = (tt * a + out[oy:oy + th, ox:ox + tw] * (1 - a)).astype(np.uint8)
        if t > grow_t:   # first cell grows to full screen
            u = ease((t - grow_t) / (4 * beat))
            im, x, y = cells[0]
            x0, y0 = x * (1 - u), y * (1 - u); x1 = (x + cw) * (1 - u) + W * u; y1 = (y + ch) * (1 - u) + H * u
            ww, hh = int(x1 - x0), int(y1 - y0)
            if ww > 4 and hh > 4:
                out[int(y0):int(y0) + hh, int(x0):int(x0) + ww] = im.view(im.box(0.5, 0.5, 1.0, ww / hh), ww, hh)
        return out
    return f


def swipe_shot(imgs, step):
    pages = [im.fit(1.0, BG) for im in imgs]
    n = len(pages)
    def f(t, d):
        k = min(int(t // step), n - 1)
        u = (t - k * step) / step
        cur = pages[k]
        if k + 1 < n and u > 0.72:
            v = ease((u - 0.72) / 0.28)
            off = int(v * W)
            out = np.empty_like(cur)
            out[:, :W - off] = cur[:, off:]
            out[:, W - off:] = pages[k + 1][:, :off]
            return out
        return cur
    return f


def mirror_shot(im):
    full = im.fit(1.0)
    def f(t, d):
        u = ease_out(t / (d * 0.5))
        out = np.full((H, W, 3), BG, np.uint8)
        half = int(u * W / 2)
        if half > 0:
            out[:, W // 2 - half:W // 2 + half] = full[:, W // 2 - half:W // 2 + half]
            cv2.line(out, (W // 2 - half, 0), (W // 2 - half, H), (227, 229, 229), 2)
            cv2.line(out, (W // 2 + half - 1, 0), (W // 2 + half - 1, H), (227, 229, 229), 2)
        if u >= 1:
            out = full
        return out
    return f


def beforeafter_shot(before, final, pan, beat, flip=False):
    """Viewport → final, same camera (reports/<p>/before/<stem>.jpg, see align_before.py): 2 beats viewport, the line crosses in 2, then the final."""
    k = before.w / final.w
    a, b = [final.box(*c) for c in pan]
    lab_b, lab_a = pill_layer("3ds Max viewport", 44, 250), pill_layer("Final image", 44, 250)
    def f(t, d):
        bx = lerp(a, b, ease(t / d))
        u = ease((t - 2 * beat) / (2 * beat))
        x = int(round(u * W))
        if x <= 0:
            return over(before.view(tuple(v * k for v in bx)), lab_b, 1.0)
        fr = over(final.view(bx), lab_a, ease((u - 0.6) / 0.4))
        if x >= W:
            return fr
        old = over(before.view(tuple(v * k for v in bx)), lab_b, 1 - ease(u / 0.4))
        if flip:
            fr[:, :W - x] = old[:, :W - x]; c = W - x
        else:
            fr[:, x:] = old[:, x:]; c = x
        fr[:, max(c - 3, 0):c + 3] = (240, 245, 245)
        return fr
    return f


def stack_shot(before, final):
    """Both whole images, never cropped, one above the other."""
    def f(t, d):
        out = np.full((H, W, 3), BG, np.uint8); g = 16
        h = int(W * final.h / final.w); y = (H - 2 * h - g) // 2
        out[y:y + h] = before.view((0, 0, before.w, before.h), W, h)
        fin = final.view((0, 0, final.w, final.h), W, h); u = ease(t / 0.4)
        out[y + h + g:y + 2 * h + g] = (fin * u + np.array(BG) * (1 - u)).astype(np.uint8)
        return out
    return f


# ---------------- text ----------------
def text_layer(lines, size, y, font=FONT):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    ft = ImageFont.truetype(str(font), size)
    if font == FONT:   # soft dark band behind the hook so it reads on bright images
        bh = int(size * 1.18 * len(lines) + size * 0.9)
        band = Image.new("L", (W, bh), 0); bd = ImageDraw.Draw(band)
        for r in range(bh):
            bd.line([(0, r), (W, r)], fill=int(120 * math.sin(math.pi * r / bh)))
        img.paste((0, 0, 0, 255), (0, y - int(size * 0.45)), band)
    yy = y
    for ln in lines:
        w = d.textlength(ln, font=ft)
        d.text(((W - w) / 2 + 2, yy + 2), ln, font=ft, fill=(0, 0, 0, 140))
        d.text(((W - w) / 2, yy), ln, font=ft, fill=(240, 240, 236, 255))
        yy += int(size * 1.18)
    a = np.array(img)
    return cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR), a[:, :, 3:4].astype(np.float32) / 255.0


def pill_layer(text, size, y):
    """Small label on a dark pill, readable on any image."""
    img = Image.new("RGBA", (W, H), (11, 12, 12, 0)); d = ImageDraw.Draw(img)
    ft = ImageFont.truetype(str(FONT_L), size); w = d.textlength(text, font=ft)
    d.rounded_rectangle([(W - w) / 2 - 34, y - 16, (W + w) / 2 + 34, y + size + 24], radius=(size + 40) // 2, fill=(11, 12, 12, 205))
    d.text(((W - w) / 2, y), text, font=ft, fill=(240, 240, 236, 255))
    a = np.array(img)
    return cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR), a[:, :, 3:4].astype(np.float32) / 255.0


def wrap(text, n=18):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def over(fr, layer, alpha):
    rgb, a = layer
    a = a * alpha
    return (fr * (1 - a) + rgb * a).astype(np.uint8)


# ---------------- render ----------------
def render(e, out, hook=None):
    total = e.total(); n = int(round(total * FPS))
    starts = np.cumsum([0] + e.dur)
    hook_l = text_layer(wrap(hook), 104, int(H * 0.40)) if hook else None
    tag_l = text_layer(["Vítor Hugo · Bound Visuals"], 34, H - 150, FONT_L)
    tmp = str(out) + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-threads", "2", tmp], stdin=subprocess.PIPE)
    cover = None
    hook_end = min(8 * e.beat, 3.2)
    for i in range(n):
        t = i / FPS
        k = min(int(np.searchsorted(starts, t, side="right")) - 1, len(e.frames) - 1)
        fr = e.frames[k](t - starts[k], e.dur[k])
        if hook_l is not None and t < hook_end:
            a = ease(t / 0.35) * (1 - ease((t - (hook_end - 0.4)) / 0.4))
            fr = over(fr, hook_l, a)
        if t > total - 4 * e.beat:
            fr = over(fr, tag_l, ease((t - (total - 4 * e.beat)) / 0.5))
        if cover is None and t >= min(total * 0.5, 2.5) and hook_l is not None:
            cover = over(fr, hook_l, 1.0)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    pathlib.Path(tmp).rename(out)
    if cover is None:
        cover = e.frames[0](e.dur[0] * 0.5, e.dur[0])
    cv2.imwrite(str(out)[:-4] + "-cover.jpg", cover, [cv2.IMWRITE_JPEG_QUALITY, 92])
    return total


def main():
    src, pid = pathlib.Path(sys.argv[1]), sys.argv[2]
    only = set(sys.argv[3:])
    plan = (yaml.safe_load(open("config/reels_plan.yml")) or {}).get("reels", [])
    pc = (yaml.safe_load(open("config/crops.yml")) or {}).get("crops", {})
    sc = (yaml.safe_load(open("config/story_crops.yml")) or {}).get("story_crops", {})
    files = {"_".join(p.relative_to(src).with_suffix("").parts).replace(" ", "_"): p
             for p in src.rglob("*") if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff"}}
    od = pathlib.Path(f"reports/{pid}/reel"); od.mkdir(parents=True, exist_ok=True)
    cache = {}
    for r in plan:
        if r["project"] != pid or (only and str(r["date"]) not in only):
            continue
        out = od / f"trend-{r['date']}.mp4"
        imgs, crops = [], []
        for stem in r["images"]:
            if stem not in files:
                print("missing", stem); continue
            if stem not in cache:
                cache[stem] = Img(files[stem])
            imgs.append(cache[stem])
            crops.append([tuple(c) for c in (sc.get(stem) or [])] or [(c[0], c[1], c[2]) for c in (pc.get(stem) or [])] or [(0.5, 0.5, 1.0)])
        if r["style"] == "beforeafter":
            crops = r["pan"]          # per image: [start box, end box]
            for im, stem in zip(imgs, r["images"]):
                im.before = Img(f"reports/{pid}/before/{stem}.jpg")
        e = build(r["style"], imgs, crops, float(r["bpm"]), None)
        d = render(e, out, r.get("hook"))
        print(f"{out}  {r['style']}  {d:.1f}s  {r['song']}")


if __name__ == "__main__":
    main()
