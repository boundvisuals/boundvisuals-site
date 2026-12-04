"""Device mockups for website case studies (no stock assets: drawn with PIL).
browser(shot, out, url_text): screenshot inside a clean browser window on a soft background.
phone(shots, out): one or more mobile screenshots inside phone frames, side by side.
"""
from PIL import Image, ImageDraw, ImageFilter

BG = (236, 234, 229)


def _shadow(canvas, box, r, blur=40, alpha=70, dy=24):
    sh = Image.new("L", canvas.size, 0)
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + dy, x1, y1 + dy), r, fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste((40, 38, 34), (0, 0), sh)


def browser(shot, out, url_text="doarq.pt", W=2400, crop_h=None):
    im = Image.open(shot).convert("RGB")
    if crop_h:
        im = im.crop((0, 0, im.width, min(im.height, crop_h)))
    sw = int(W * 0.84); im = im.resize((sw, round(im.height * sw / im.width)), Image.LANCZOS)
    bar = 64; pad = int(W * 0.08)
    H = im.height + bar + pad * 2
    c = Image.new("RGB", (W, H), BG)
    x0, y0 = (W - sw) // 2, pad
    box = (x0, y0, x0 + sw, y0 + bar + im.height)
    _shadow(c, box, 18)
    win = Image.new("RGB", (sw, bar + im.height), (250, 250, 249))
    d = ImageDraw.Draw(win)
    for i, col in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse((26 + i * 30, bar // 2 - 9, 44 + i * 30, bar // 2 + 9), fill=col)
    d.rounded_rectangle((sw // 2 - 260, 14, sw // 2 + 260, bar - 14), 12, fill=(236, 236, 234))
    try:
        from PIL import ImageFont
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
        d.text((sw // 2, bar // 2), url_text, fill=(90, 90, 90), font=f, anchor="mm")
    except Exception:
        d.text((sw // 2 - 40, bar // 2 - 8), url_text, fill=(90, 90, 90))
    d.line((0, bar - 1, sw, bar - 1), fill=(225, 225, 222))
    win.paste(im, (0, bar))
    m = Image.new("L", win.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, win.width - 1, win.height - 1), 18, fill=255)
    c.paste(win, (x0, y0), m)
    c.save(out, "JPEG", quality=90, optimize=True, progressive=True)


def phone(shots, out, H=2200, view_h=None):
    ims = []
    for s in shots:
        im = Image.open(s).convert("RGB")
        if view_h:
            im = im.crop((0, 0, im.width, min(im.height, int(im.width * view_h))))
        ims.append(im)
    ph = int(H * 0.78); pw = int(ph * 390 / 844)
    gap = int(pw * 0.16); pad = int(H * 0.11)
    W = len(ims) * pw + (len(ims) - 1) * gap + pad * 2
    c = Image.new("RGB", (W, H), BG)
    for k, im in enumerate(ims):
        x0 = pad + k * (pw + gap); y0 = (H - ph) // 2
        bez = int(pw * 0.035); r = int(pw * 0.14)
        _shadow(c, (x0, y0, x0 + pw, y0 + ph), r, blur=36, alpha=80, dy=20)
        frame = Image.new("RGB", (pw, ph), (18, 18, 18))
        sw, shh = pw - 2 * bez, ph - 2 * bez
        top = int(pw * 0.11)
        body = im.resize((sw, round(im.height * sw / im.width)), Image.LANCZOS).crop((0, 0, sw, shh - top))
        scr = Image.new("RGB", (sw, shh), (255, 255, 255)); scr.paste(body, (0, top))
        sm = Image.new("L", (sw, shh), 0); ImageDraw.Draw(sm).rounded_rectangle((0, 0, sw - 1, shh - 1), r - bez, fill=255)
        frame.paste(scr, (bez, bez), sm)
        d = ImageDraw.Draw(frame)
        d.rounded_rectangle((pw // 2 - pw // 7, bez + 14, pw // 2 + pw // 7, bez + 14 + pw // 13), pw // 26, fill=(10, 10, 10))
        fm = Image.new("L", (pw, ph), 0); ImageDraw.Draw(fm).rounded_rectangle((0, 0, pw - 1, ph - 1), r, fill=255)
        c.paste(frame, (x0, y0), fm)
    c.save(out, "JPEG", quality=90, optimize=True, progressive=True)
