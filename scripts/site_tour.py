"""High-quality screen 'tour' of a website for a case-study loop (replaces Playwright's low-bitrate recorder).
Frame by frame: smooth scroll + mouse moves, one PNG screenshot per frame at 1920x1080, then x264 CRF 16 (slow) —
crisp text at a small size. usage: site_tour.py <start_url_b64> <out.mp4> [seconds_per_page]"""
import sys, base64, subprocess, os, shutil, tempfile
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
start = base64.b64decode(sys.argv[1]).decode().strip(); out = sys.argv[2]; per = float(sys.argv[3]) if len(sys.argv) > 3 else 4
FPS = 30; tmp = tempfile.mkdtemp(); n = 0
host = urlparse(start).netloc.replace("www.", "")

def shot(page, k=1):
    global n
    page.screenshot(path=f"{tmp}/f{n:05d}.png")
    for _ in range(k - 1):  # hold the same frame
        shutil.copy(f"{tmp}/f{n:05d}.png", f"{tmp}/f{n+1:05d}.png"); n += 1
    n += 1

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    page = ctx.new_page(); page.goto(start, timeout=60000); page.wait_for_timeout(3500)
    for t in ("Aceitar", "Accept", "Aceito"):
        try: page.get_by_text(t, exact=True).first.click(timeout=1500); break
        except Exception: pass
    page.add_style_tag(content="html{scroll-behavior:auto!important}")
    links = []
    for u in page.eval_on_selector_all("header a[href], nav a[href]", "as=>as.map(a=>a.href)"):
        pu = urlparse(u)
        if pu.netloc.replace("www.", "") == host and pu.path not in ("", "/") and f"{pu.scheme}://{pu.netloc}{pu.path}" not in links:
            links.append(f"{pu.scheme}://{pu.netloc}{pu.path}")
    pages = [None] + links[:4]
    for i, u in enumerate(pages):
        if u:
            page.goto(u, timeout=60000); page.wait_for_timeout(2200)
        frames = int(per * FPS)
        H = page.evaluate("document.documentElement.scrollHeight") - 1080
        dist = min(max(H, 0), 1600)
        shot(page, 12)                                   # hold first view
        for f in range(frames):                          # ease-in-out scroll + a drifting cursor
            t = f / max(frames - 1, 1); e = t * t * (3 - 2 * t)
            page.evaluate(f"window.scrollTo(0,{int(dist * e)})")
            page.mouse.move(500 + 900 * t, 420 + 160 * (1 - abs(2 * t - 1)))
            page.wait_for_timeout(15); shot(page)
        if i == 0:                                       # show the hidden 7-column grid (key G) on the home page
            page.evaluate("window.scrollTo(0,0)"); page.keyboard.press("g"); page.wait_for_timeout(500); shot(page, 30)
            page.keyboard.press("g"); page.wait_for_timeout(300)
        shot(page, 10)
    b.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%05d.png", "-c:v", "libx264",
                "-preset", "slow", "-crf", "16", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", out], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-frames:v", "1", "-q:v", "2", out.rsplit("/", 1)[0] + "/poster.jpg"], check=True)
shutil.rmtree(tmp); print(out, os.path.getsize(out) // 1024, "KB,", n, "frames")
