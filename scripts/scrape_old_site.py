#!/usr/bin/env python3
"""Reads Vítor's current public site (boundvisuals.com) and saves the whole old portfolio:
grid items (title, categories, link, loop video / image) + every image/video of each project page.
usage: scrape_old_site.py <out_dir>"""
import sys, re, json, pathlib, urllib.request, urllib.parse, html
from bs4 import BeautifulSoup
OUT = pathlib.Path(sys.argv[1]); (OUT / "media").mkdir(parents=True, exist_ok=True)
BASE = "https://www.boundvisuals.com"
UA = {"User-Agent": "Mozilla/5.0 (compatible; bv-archiver)"}
def get(u, binary=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
    return r if binary else r.decode("utf-8", "replace")
def full(u):  # strip WordPress size suffix
    return re.sub(r"-\d{2,4}x\d{2,4}(\.\w+)$", r"\1", u.split("?")[0])
def media_of(node):
    imgs, vids = [], []
    for im in node.find_all("img"):
        cands = [im.get("data-src") or im.get("src") or ""]
        ss = im.get("srcset") or im.get("data-srcset")
        if ss:
            cands += [p.strip().split(" ")[0] for p in ss.split(",")]
        for c in cands:
            if "/uploads/" in c:
                imgs.append(full(urllib.parse.urljoin(BASE, c)))
    for v in node.find_all(["video", "source"]):
        s = v.get("src") or ""
        if s.endswith((".mp4", ".webm", ".mov")):
            vids.append(urllib.parse.urljoin(BASE, s.split("?")[0]))
    for f in node.find_all("iframe"):
        s = f.get("src") or f.get("data-src") or ""
        if "youtube" in s or "vimeo" in s:
            vids.append(s)
    for d in node.find_all(attrs={"data-video-url": True}):
        vids.append(d["data-video-url"])
    return list(dict.fromkeys(imgs)), list(dict.fromkeys(vids))
home = BeautifulSoup(get(BASE + "/"), "html.parser")
(OUT / "home.html").write_text(str(home), encoding="utf-8")
items, seen = [], set()
for a in home.select("a[href*='/portfolio_page/'], article, .mix, .portfolio_item"):
    pass
for art in home.find_all(["article", "div"], class_=re.compile(r"portfolio|mix|elementor-post|qodef")):
    link = art.find("a", href=True)
    if not link:
        continue
    href = urllib.parse.urljoin(BASE, link["href"])
    classes = " ".join(art.get("class", []))
    cats = re.findall(r"(?:portfolio[-_]category[-_]|category-)([\w-]+)", classes)
    imgs, vids = media_of(art)
    if not (imgs or vids):
        continue
    key = (href, tuple(imgs[:1]), tuple(vids[:1]))
    if key in seen:
        continue
    seen.add(key)
    items.append({"href": href, "title": (art.get_text(" ", strip=True) or "")[:80], "cats": cats, "imgs": imgs, "vids": vids})
pages = sorted({i["href"] for i in items if "/portfolio_page/" in i["href"]})
projects = {}
for p in pages:
    try:
        soup = BeautifulSoup(get(p), "html.parser")
    except Exception as ex:
        projects[p] = {"error": str(ex)}; continue
    imgs, vids = media_of(soup.find("main") or soup)
    t = soup.find("title")
    projects[p] = {"title": t.get_text() if t else p, "imgs": imgs, "vids": vids}
man = {"grid": items, "projects": projects}
(OUT / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
# download videos (grid loops) + one image per grid item + project images (first 40 each)
todo = []
for i in items:
    todo += i["vids"][:1] + i["imgs"][:1]
for pr in projects.values():
    todo += (pr.get("vids") or [])[:3] + (pr.get("imgs") or [])[:40]
n = 0
for u in dict.fromkeys(todo):
    if not u.startswith(BASE) or "/uploads/" not in u:
        continue
    dest = OUT / "media" / re.sub(r"[^\w.\-]", "_", u.split("/uploads/")[1])
    if dest.exists():
        continue
    try:
        dest.write_bytes(get(u, True)); n += 1
    except Exception as ex:
        print("skip", u, ex)
print("grid items", len(items), "projects", len(projects), "downloaded", n)
