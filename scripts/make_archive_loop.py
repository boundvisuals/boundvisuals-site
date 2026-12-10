"""Animated thumbnail for a multi-image archive project (Vítor Hugo 10/12: animated thumbnails first, everywhere).
Every image is shown WHOLE (never cropped), centred on a soft blurred copy of itself, with a slow breathing scale and crossfades.
make(images, out_mp4, ratio) -> out_mp4. Frames are piped to ffmpeg (H.264 CRF 19, 24 fps, no audio)."""
import subprocess, pathlib
from PIL import Image, ImageFilter, ImageEnhance

Image.MAX_IMAGE_PIXELS = None
W = 1280; FPS = 24; HOLD = 1.5; FADE = 0.5; MAXN = 8


def _prep(p, fw, fh):
    im = Image.open(p).convert("RGB")
    k = max(fw / im.width, fh / im.height)
    bg = im.resize((max(1, round(im.width * k / 8)), max(1, round(im.height * k / 8))), Image.BILINEAR)
    bg = bg.filter(ImageFilter.GaussianBlur(6)).resize((round(im.width * k), round(im.height * k)), Image.BILINEAR)
    bg = bg.crop(((bg.width - fw) // 2, (bg.height - fh) // 2, (bg.width - fw) // 2 + fw, (bg.height - fh) // 2 + fh))
    bg = ImageEnhance.Brightness(bg).enhance(0.82)
    s = min(fw * 0.9 / im.width, fh * 0.9 / im.height)
    fg = im.resize((round(im.width * s * 1.05), round(im.height * s * 1.05)), Image.LANCZOS)  # max size, scaled down per frame
    return bg, fg, s


def make(images, out, ratio):
    images = [pathlib.Path(x) for x in images][:MAXN]
    fw = W; fh = int(round(W / ratio / 2) * 2)
    seq = [_prep(p, fw, fh) for p in images]
    nh, nf = int(HOLD * FPS), int(FADE * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{fw}x{fh}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", str(out)], stdin=subprocess.PIPE)

    def frame(i, t):  # t in 0..1 across this image's life
        bg, fg, s = seq[i]
        z = 1.0 + 0.05 * t
        w, h = round(fg.width / 1.05 * z), round(fg.height / 1.05 * z)
        f = bg.copy(); f.paste(fg.resize((w, h), Image.BILINEAR), ((fw - w) // 2, (fh - h) // 2))
        return f

    n = len(seq); life = nh + nf
    for i in range(n):
        for k in range(nh):
            ff.stdin.write(frame(i, k / life).tobytes())
        j = (i + 1) % n
        for k in range(nf):
            a = frame(i, (nh + k) / life); b = frame(j, k / life)
            ff.stdin.write(Image.blend(a, b, (k + 1) / (nf + 1)).tobytes())
    ff.stdin.close(); ff.wait()
    return out
