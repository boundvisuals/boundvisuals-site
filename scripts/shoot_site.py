"""Screenshots + short screen recordings of a website for a case study.
Usage: python3 scripts/shoot_site.py <start_url> <out_dir>
Desktop 1920x1080 (viewport + full page), mobile 390x844, hover/interaction video, G-key grid.
"""
import os, sys, re, json, time, subprocess
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright

start, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
host = urlparse(start).netloc.replace("www.", "")
log = []


def slug(u):
    p = urlparse(u).path.strip("/") or "home"
    return re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-")[:60]


def settle(page, t=2500):
    try:
        page.wait_for_load_state("networkidle", timeout=20000)
    except Exception:
        pass
    page.wait_for_timeout(t)


def scroll_all(page):
    h = page.evaluate("document.body.scrollHeight")
    y = 0
    while y < h:
        y += 700
        page.evaluate(f"window.scrollTo(0,{y})")
        page.wait_for_timeout(250)
        h = page.evaluate("document.body.scrollHeight")
    page.evaluate("window.scrollTo(0,0)")
    page.wait_for_timeout(800)


with sync_playwright() as p:
    b = p.chromium.launch()
    # ---------- desktop
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1,
                        record_video_dir=f"{out}/_vid", record_video_size={"width": 1920, "height": 1080})
    page = ctx.new_page()
    page.goto(start, timeout=60000)
    settle(page, 3500)
    for t in ("Aceitar", "Accept", "Aceito"):
        try:
            page.get_by_text(t, exact=True).first.click(timeout=1500); break
        except Exception:
            pass
    links = page.eval_on_selector_all("a[href]", "as => as.map(a => a.href)")
    log.append({"raw": links[:80]})
    menu = []
    for u in links:
        pu = urlparse(u)
        if pu.netloc.replace("www.", "") != host or "wp-" in pu.path or pu.path.endswith((".pdf", ".jpg", ".png", ".webp")):
            continue
        clean = f"{pu.scheme}://{pu.netloc}{pu.path}"
        if clean not in menu:
            menu.append(clean)
    menu = [start.split("?")[0]] + [m for m in menu if m.rstrip("/") != start.split("?")[0].rstrip("/")]
    menu = menu[:12]
    log.append({"menu": menu})
    # mouse movement on home (pencil trail)
    for i in range(40):
        page.mouse.move(300 + i * 35, 300 + 200 * ((i % 10) / 10), steps=4)
        page.wait_for_timeout(40)
    page.screenshot(path=f"{out}/d-00-home-trail.png")
    page.keyboard.press("g"); page.wait_for_timeout(900)
    page.screenshot(path=f"{out}/d-00-home-grid.png")
    page.keyboard.press("g"); page.wait_for_timeout(600)
    projects = []
    for n, u in enumerate(menu):
        try:
            page.goto(u, timeout=60000); settle(page)
            page.mouse.move(960, 540, steps=10)
            page.screenshot(path=f"{out}/d-{n:02d}-{slug(u)}.png")
            scroll_all(page)
            page.screenshot(path=f"{out}/d-{n:02d}-{slug(u)}-full.png", full_page=True)
            ls = page.eval_on_selector_all("a[href]", "as => as.map(a => a.href)")
            for l in ls:
                pl = urlparse(l)
                if pl.netloc.replace("www.", "") == host and ("portfolio" in pl.path or "projeto" in pl.path) and l not in projects:
                    projects.append(l)
        except Exception as e:
            log.append({"err": u, "e": str(e)})
    log.append({"projects": projects[:20]})
    # hover a project tile on an area page (zoom effect)
    for n, u in enumerate(menu):
        if any(k in u for k in ("arquitetura", "arquitectura")):
            page.goto(u); settle(page)
            tiles = page.query_selector_all("a[href*='portfolio']")
            if tiles:
                bb = tiles[0].bounding_box()
                if bb:
                    page.mouse.move(bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2, steps=20)
                    page.wait_for_timeout(1600)
                    page.screenshot(path=f"{out}/d-hover-project.png")
            break
    for k, u in enumerate(projects[:3]):
        try:
            page.goto(u); settle(page)
            page.screenshot(path=f"{out}/d-project-{k}.png")
            scroll_all(page)
            page.screenshot(path=f"{out}/d-project-{k}-full.png", full_page=True)
        except Exception as e:
            log.append({"err": u, "e": str(e)})
    # a calm tour for the video: area switching
    for u in menu[:7]:
        page.goto(u); settle(page, 1200)
        for i in range(25):
            page.mouse.move(400 + i * 40, 500 + (i % 5) * 30, steps=3)
            page.wait_for_timeout(30)
        page.mouse.wheel(0, 500); page.wait_for_timeout(900)
    vid = page.video.path() if page.video else None
    ctx.close()
    if vid:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-vf", "scale=1280:-2,fps=30",
                        "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-an",
                        "-movflags", "+faststart", f"{out}/tour-desktop.mp4"])
    # ---------- mobile
    m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True,
                      user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1")
    mp = m.new_page()
    mp.goto(start, timeout=60000); settle(mp, 3000)
    for t in ("Aceitar", "Accept"):
        try:
            mp.get_by_text(t, exact=True).first.click(timeout=1500); break
        except Exception:
            pass
    for n, u in enumerate(menu[:8] + projects[:1]):
        try:
            mp.goto(u, timeout=60000); settle(mp)
            mp.screenshot(path=f"{out}/m-{n:02d}-{slug(u)}.png")
            if n == 0 or "portfolio" in u:
                mp.screenshot(path=f"{out}/m-{n:02d}-{slug(u)}-full.png", full_page=True)
        except Exception as e:
            log.append({"err": u, "e": str(e)})
    m.close(); b.close()
json.dump(log, open(f"{out}/_log.json", "w"), indent=1)
subprocess.run(["rm", "-rf", f"{out}/_vid"])
print(json.dumps(log, indent=1))
