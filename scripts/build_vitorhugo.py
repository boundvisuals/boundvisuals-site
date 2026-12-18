#!/usr/bin/env python3
"""Vítor Hugo's personal site (boundvisuals.com/vitorhugo) — static, lean, print-white editorial.
Everything 3D Architecture links to boundvisuals.com; this site holds AI, Ads, Design, Video, Lab, CV.
Two languages: EN at /vitorhugo/ and PT at /vitorhugo/pt/ (texts in docs/vitorhugo-pt.yml; missing PT keys fall back to EN).
usage: build_vitorhugo.py <out_dir> <assets_dir>     (deployed by .github/workflows/portfolio.yml)
"""
import re, os, subprocess
import sys, pathlib, shutil, html, yaml, glob, os, json
from PIL import Image

OUT = pathlib.Path(sys.argv[1]); A = pathlib.Path(sys.argv[2])
(OUT / "i").mkdir(parents=True, exist_ok=True); (OUT / "f").mkdir(exist_ok=True); (OUT / "pt").mkdir(exist_ok=True)
shutil.copy("scripts/fonts/inter-latin-wght-normal.woff2", OUT / "f" / "inter.woff2")
shutil.copy("scripts/fonts/inter-latin-wght-normal.woff2", OUT / "f" / "inter.woff2")
M = pathlib.Path("docs/cv-source/media")
CV = yaml.safe_load(open("docs/cv.yml", encoding="utf-8"))
AI = yaml.safe_load(open("docs/ai-portfolio.yml", encoding="utf-8"))
PT = yaml.safe_load(open("docs/vitorhugo-pt.yml", encoding="utf-8")) if os.path.exists("docs/vitorhugo-pt.yml") else {}
VH = (yaml.safe_load(open("config/vitorhugo.yml", encoding="utf-8")) or {}) if os.path.exists("config/vitorhugo.yml") else {}
HIDE = set(VH.get("hide") or [])
CASES = (yaml.safe_load(open("docs/cases.yml", encoding="utf-8")) or {}).get("cases", []) if os.path.exists("docs/cases.yml") else []
CD = pathlib.Path("docs/cases")
BEH = pathlib.Path("behance")
_CAPPT = [("Social content design", "Design de conteúdo social"), ("Digital content", "Conteúdo digital"), ("Product animation", "Animação de produto"),
          ("Promotional", "Promocional"), ("Institutional", "Institucional"), ("Documentary", "Documentário"), ("Animation", "Animação"),
          ("Product", "Produto"), ("Interior", "Interiores"), ("Sports", "Desporto"), ("Video", "Vídeo"), ("Personal training", "Treino personalizado"),
          ("National downhill", "Downhill nacional"), ("with Maionese Design", "com Maionese Design"), ("Fashion", "Moda")]
def tcap(cap, lang):
    if lang != "pt":
        return cap
    for a, b in _CAPPT:
        cap = cap.replace(a, b)
    return cap


def _slug(t):
    import unicodedata
    return re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()).strip("-")
if BEH.exists() and os.path.exists("config/behance_archive.yml"):
    for _bp in yaml.safe_load(open("config/behance_archive.yml", encoding="utf-8"))["projects"]:
        _bdir = BEH / _bp["id"]
        if _bp.get("extra_ids"):
            _bdir = pathlib.Path("/tmp/beh_merged") / _bp["id"]; _bdir.mkdir(parents=True, exist_ok=True)
            for _i in [_bp["id"]] + _bp["extra_ids"]:
                for _f in (BEH / _i).glob("*"):
                    if not (_bdir / _f.name).exists():
                        os.symlink(_f.resolve(), _bdir / _f.name)
        _fl = [f for f in _bp["files"] if (_bdir / f).exists() and not f.lower().endswith(".gif")]
        if not _fl:
            continue
        _still = [f for f in _fl if not f.endswith(".gif")] or _fl
        _kind = {"design": ("Design", "Design"), "web": ("Web design", "Web design"), "3d": ("3D", "3D")}[_bp["cat"]]
        _lk = [["Behance", _bp["url"]]] + [[a, b] for a, b in _bp.get("extra_urls", [])] + ([["Visit the website", _bp["site"], "Ver o site"]] if _bp.get("site") else [])
        CASES.append({"id": "b-" + _slug(_bp.get("title_pt", _bp["title"])), "dir": str(_bdir.resolve()), "title": _bp["title"], "title_pt": _bp.get("title_pt", _bp["title"]),
                      "year": _bp.get("year", ""), "type": _kind[0] + " · " + str(len(_fl)) + " images", "type_pt": _kind[1] + " · " + str(len(_fl)) + " imagens",
                      "summary": _bp.get("summary", ""), "summary_pt": _bp.get("summary_pt", _bp.get("summary", "")), "cat": {"design": "design", "web": "web", "3d": "a3d"}[_bp["cat"]], "also": _bp.get("also", ""),
                      "archive": True, "poster": _still[0], "client": "Maionese Design" if "Maionese Design" in (_bp.get("credits") or []) else "",
                      "note": ("Credits: team project with " + ", ".join(_bp["credits"]) + ". Vítor Hugo was part of the team.") if _bp.get("credits") else "Credits: Vítor Hugo.",
                      "note_pt": ("Créditos: projeto de equipa com " + ", ".join(_bp["credits"]) + ". O Vítor Hugo fez parte da equipa.") if _bp.get("credits") else "Créditos: Vítor Hugo.", "finals": _fl, "finals_label": "Project images", "finals_label_pt": "Imagens do projeto", "links": _lk, "_n": len(_fl),
                      **({"videos": [["", str(pathlib.Path(_bp["tour"]).resolve()) if _bp.get("tour") and pathlib.Path(_bp["tour"]).exists() else str((M / "mm" / (_bp["loop"] + ".mp4")).resolve())]]} if (_bp.get("tour") and pathlib.Path(_bp["tour"]).exists()) or _bp.get("loop") else {}),
                      **({"_hide": [_bp["loop"] + ".jpg"]} if _bp.get("loop") else {}),
                      **({"_tour": str(pathlib.Path(_bp["tour"]).resolve())} if _bp.get("tour") and pathlib.Path(_bp["tour"]).exists() else {})})
# Archive originals (branch archive-hi, checked out by site.yml into ./archive_hi): same stem as the catalog file, full resolution.
AHI = pathlib.Path("archive_hi")
def mmsrc(fname):
    st = pathlib.Path(fname).stem
    for ext in (".jpg", ".webp", ".png"):
        if (AHI / (st + ext)).exists():
            return (AHI / (st + ext)).resolve()
    return (M / "mm" / fname).resolve()
# Archive groups: catalog images with the same caption (type · client) become ONE project page (Vítor Hugo 10/12: e.g. Aveleda product photos).
_GROUPED = set(f for c in CASES for f in c.get("_hide", []))
_HIDE0 = set((yaml.safe_load(open("config/vitorhugo.yml")) or {}).get("hide", [])) if os.path.exists("config/vitorhugo.yml") else set()
_cat0 = json.loads((M / "mm" / "catalog.json").read_text(encoding="utf-8"))
_grp = {}
for _it in _cat0:
    if _it["file"] in _HIDE0 or _it.get("video") or _it.get("url") or _it["cat"] not in ("photo", "design"):
        continue
    _grp.setdefault(_it["cap"], []).append(_it["file"])
_TPT = {"Product": "Produto", "Interior": "Interiores", "Sports": "Desporto", "Editorial": "Editorial", "Digital content": "Conteúdo digital", "Social content design": "Design de conteúdo social"}
if os.path.exists("config/archive_extra.yml"):
    for _x in (yaml.safe_load(open("config/archive_extra.yml", encoding="utf-8")) or {}).get("projects", []):
        _d = AHI / _x["dir"]
        _fl = sorted(f.name for f in _d.glob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")) if _d.exists() else []
        if len(_fl) < 1:
            continue
        CASES.append({"id": "x-" + _x["id"], "dir": str(_d.resolve()), "title": _x["title"], "title_pt": _x["title_pt"], "year": _x.get("year", ""),
                      "type": "Design · " + str(len(_fl)) + " images", "type_pt": "Design · " + str(len(_fl)) + " imagens", "summary": _x.get("summary", ""),
                      "summary_pt": _x.get("summary_pt", ""), "cat": _x.get("cat", "design"), "archive": True, "poster": _fl[0], "finals": _fl,
                      "finals_label": "Project images", "finals_label_pt": "Imagens do projeto", "links": [], "_n": len(_fl),
                      **({"note": _x["note"], "note_pt": _x.get("note_pt", _x["note"])} if _x.get("note") else {})})
_MX = pathlib.Path("/tmp/mm_merged"); _MX.mkdir(parents=True, exist_ok=True)
def _mx(fname):
    src = mmsrc(fname); dst = _MX / (pathlib.Path(fname).stem + src.suffix)
    if not dst.exists():
        os.symlink(src, dst)
    return dst.name
if (AHI / "mm-070.webp").exists() or (AHI / "mm-070.jpg").exists():
    _cat0.append({"file": "mm-070.jpg", "cat": "photo", "cap": "Sports · National downhill"})
    _grp.setdefault("Sports · National downhill", []).append("mm-070.jpg")
for _cap, _fs in _grp.items():
    if len(_fs) < 2:
        continue
    _fs = [_mx(f) for f in _fs]
    _kind, _, _cl = _cap.partition(" · ")
    _ttl = f"{_cl} · {_kind}" if _cl else _kind
    _ttl_pt = f"{tcap(_cl, 'pt')} · {_TPT.get(_kind, _kind)}" if _cl else _TPT.get(_kind, _kind)
    _isd = _kind.startswith("Social")
    CASES.append({"id": "a-" + _slug(_ttl), "dir": str((M / "mm").resolve()), "title": _ttl, "title_pt": _ttl_pt, "year": "",
                  "type": ("Design" if _isd else "Photography") + f" · {len(_fs)} images", "type_pt": ("Design" if _isd else "Fotografia") + f" · {len(_fs)} imagens",
                  "summary": "", "cat": "design" if _isd else "photo", "archive": True, "poster": _fs[0], "finals": _fs, "dir": str(_MX),
                  "finals_label": "Project images", "finals_label_pt": "Imagens do projeto", "links": [], "_n": len(_fs),
                  "note": "Credits: made at Anca Design Studio, where I created this work.", "note_pt": "Créditos: feito na Anca Design Studio, onde criei este trabalho."})
    _GROUPED.update(pathlib.Path(f).stem + ".jpg" for f in _fs)
reg = yaml.safe_load(open("projects/registry.yml")) or {}
reg = reg.get("projects", reg) if isinstance(reg, dict) else reg
e = lambda s: html.escape(str(s or ""))
BV = "https://www.boundvisuals.com"
TEL = "tel:" + CV["phone"].replace(" ", "")
_cache = {}


def pic(src, w=None, name=None, q=None, fmt="webp"):
    """ORIGINAL resolution and ORIGINAL quality, smallest file possible (Vítor Hugo 10/12: no thumbnails).
    JPEG -> the original pixels, re-packed losslessly by jpegtran when that is smaller (identical image).
    WebP/GIF -> the original file, untouched. PNG/TIFF masters -> WebP quality 92 at the original resolution.
    The same file serves the grid and the lightbox. w/q are ignored (kept for old calls).
    fmt="jpg" is only the og:image for social previews (1200 px JPEG)."""
    src = pathlib.Path(src)
    stem = pathlib.Path(name).stem if name else src.stem[:60]
    if stem.endswith("-f"):
        stem = stem[:-2]
    key = (str(src), stem, fmt)
    if key in _cache:
        return _cache[key]
    im = Image.open(src)
    W, H = im.size
    try:
        if im.getexif().get(0x0112, 1) in (5, 6, 7, 8):
            W, H = H, W
    except Exception:
        pass
    if fmt == "jpg":
        rgb = im.convert("RGB")
        if rgb.width > 1200:
            rgb = rgb.resize((1200, round(rgb.height * 1200 / rgb.width)), Image.LANCZOS)
        rgb.save(OUT / "i" / (stem + ".jpg"), "JPEG", quality=90, optimize=True, progressive=True, subsampling=0)
        _cache[key] = (f"i/{stem}.jpg", rgb.width, rgb.height)
        return _cache[key]
    ext = src.suffix.lower()
    # already built in a previous run (site.yml caches site/i): reuse it, never re-encode
    prev = [OUT / "i" / (stem + x) for x in ((".jpg",) if ext in (".jpg", ".jpeg") else (ext,) if ext in (".webp", ".gif") else (".webp", ".png"))]
    prev = [x for x in prev if x.exists() and x.stat().st_size > 0 and x.stat().st_mtime >= src.stat().st_mtime]
    if prev:
        dst = prev[0]
    elif ext in (".jpg", ".jpeg"):
        dst = OUT / "i" / (stem + ".jpg")
        shutil.copyfile(src, dst)
        if shutil.which("jpegtran"):
            tmp = dst.with_suffix(".opt.jpg")
            r = subprocess.run(["jpegtran", "-copy", "all", "-optimize", "-progressive", "-outfile", str(tmp), str(src)], capture_output=True)
            if r.returncode == 0 and tmp.exists() and tmp.stat().st_size < dst.stat().st_size:
                tmp.replace(dst)
            else:
                tmp.unlink(missing_ok=True)
    elif ext in (".webp", ".gif"):
        dst = OUT / "i" / (stem + ext)
        shutil.copyfile(src, dst)
    else:
        # PNG/TIFF masters (e.g. 3D renders, upscales): WebP "high" at the ORIGINAL resolution
        # (Vítor Hugo's own export habit) — quality 92, slowest/best method, sharp colour edges.
        dst = OUT / "i" / (stem + ".webp")
        done = False
        if shutil.which("cwebp") and ext in (".png", ".tif", ".tiff"):
            r = subprocess.run(["cwebp", "-quiet", "-q", "92", "-m", "6", "-sharp_yuv", "-metadata", "icc", str(src), "-o", str(dst)], capture_output=True)
            done = r.returncode == 0 and dst.exists()
        if not done:
            mode = "RGBA" if (im.mode in ("RGBA", "LA") or "transparency" in im.info) else "RGB"
            im.convert(mode).save(dst, "WEBP", quality=92, method=6, icc_profile=im.info.get("icc_profile"))
        if ext == ".png" and src.stat().st_size < dst.stat().st_size:
            dst.unlink(); dst = OUT / "i" / (stem + ".png"); shutil.copyfile(src, dst)
    # light preview shown first (progressive): the ORIGINAL replaces it as soon as it is near the screen
    if max(W, H) > 1800:
        pv = OUT / "i" / "p" / (stem + ".webp"); pv.parent.mkdir(exist_ok=True)
        if not pv.exists():
            from PIL import ImageOps
            sm = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
            sm.thumbnail((1400, 10 ** 6) if W >= H else (10 ** 6, 1800), Image.LANCZOS)
            sm.save(pv, "WEBP", quality=86, method=4)
        PREV[f"i/{dst.name}"] = f"i/p/{pv.name}"
    _cache[key] = (f"i/{dst.name}", W, H)
    return _cache[key]


PREV = {}


def progressive(html):
    """<img src="…i/X"> → src = light preview, data-o = ORIGINAL (swapped in by the page script)."""
    def rep(m):
        pre, path = m.group(1), m.group(2)
        pv = PREV.get(path)
        return f'<img data-o="{pre}{path}" src="{pre}{pv}"' if pv else m.group(0)
    return re.sub(r'<img src="((?:\.\./)*)(i/[^"]+)"', rep, html)


def full(src, name=None):
    """Lightbox = the same original-quality file as the grid."""
    return pic(src, None, name)[0]


def tag(src, alt, w=1600, cls=""):
    u, W, H = pic(src, w)
    return f'<img src="{u}" width="{W}" height="{H}" alt="{e(alt)}" loading="lazy" decoding="async" class="{cls}">'


for f in ["Light", "Medium", "DemiBold", "Bold"]:
    s = A / f"brand/fontes/FONTES/Visby CF/VisbyCF-{f}.woff2"
    if s.exists():
        shutil.copy(s, OUT / "f" / s.name)

EN = {
    "title": "Vítor Hugo — 3D · AI · Multimedia | Portugal",
    "description": "Vítor Hugo is a creative in Portugal: 3D architecture and product, AI image and video, design and content. His 3D work lives at Bound Visuals.",
    "nav": {"work": "Work", "ai": "AI", "about": "About", "contact": "Contact"},
    "where": "Portugal · available worldwide",
    "lead": "I make images, films and digital work that people remember.",
    "ticker": "AI Image & Video · 3D Architecture · Performance Ads · Design · Video · ComfyUI · Seedance · Kling · Veo · Nano Banana · Unreal · Corona",
    "cats": [["3D", ["Static", "Film"]], ["AI", ["Film", "Advertising", "Animation", "Image", "Video", "Audio"]], ["Multimedia", ["Design", "Performance ads design", "Image", "Video", "Web", "Web design", "App", "Software"]]],
    "work_k": "What I do", "work_h": "One person,<br>five disciplines.",
    "disc": [["AI Image & Video", "Photoreal characters, products and spaces. Lip-sync, motion, consistency across shots. ComfyUI · Seedance · Kling · Veo · Nano Banana."],
             ["3D Architecture", "Photoreal archviz — exteriors, interiors, animation. Lives at my 3D brand, Bound Visuals."],
             ["Performance Ads", "Multi-format ad creative (1:1, 9:16, 16:9), UGC and AI avatars, speed-to-creative, data-guided iteration."],
             ["Design & Video", "Brand, layout, motion, editing and sound. From the idea to the delivered file."],
             ["Lab", "Daily Study — a small 3D + AI piece, three times a week, in public."]],
    "ai_k": "AI Image & Video", "ai_h": "From text, image<br>and 3D to final.",
    "before": "Before", "after": "After", "reference": "Reference", "ai_sections": {},
    "arch_k": "3D Architecture · Bound Visuals", "arch_h": "Architecture lives<br>at my 3D brand.", "arch_btn": "See all 3D work at boundvisuals.com ↗",
    "ads_k": "Performance Ads · Design · Video", "ads_h": "Creative that<br>performs.", "deliver": CV["deliver"],
    "lab_h": "Daily Study.", "lab_p": "A real mini 3D project, three times a week: a near-ready model, my cameras and light, a basic render — then AI and edit. Simple, beautiful, in public.",
    "lab_btn": "Follow on Instagram ↗", "about_k": "About me", "about_h": "Hello —<br>I’m Vítor Hugo.",
    "presentation": "I make images that feel like photographs, and films that feel like cinema. 3D for architecture and product, AI for everything it makes faster, a designer’s eye over all of it. One person, three disciplines, and no loss of craft.", "how_i_work": "Brief, prototype, iterate, deliver. Open to art tests and proofs of concept. Based in Portugal, working with teams worldwide.", "exp_k": "Experience",
    "experience": [[x["dates"], x["role"], x["org"]] for x in CV["experience"]],
    "docs_k": "CV & portfolios", "docs": ["CV — long", "CV — short", "Portfolio — All work", "Portfolio — 3D", "Portfolio — AI", "Portfolio — Multimedia", "Portfolio — Design"],
    "recos_k": "Recommendations · {n} on LinkedIn", "recos_h": "What they say about me.",
    "contact_k": "Contact", "contact_big": "Got a brief that scares you?<br>Bring me the hard one.", "contact_sub": "I’ll sweat the details nobody else will see.",
    "contact_labels": ["Phone", "Email", "LinkedIn", "Behance", "Instagram", "3D brand"],
    "footer_bv": "My 3D brand → Bound Visuals ↗",
}
VHCFG = (yaml.safe_load(open("config/vitorhugo.yml", encoding="utf-8")) or {}) if os.path.exists("config/vitorhugo.yml") else {}
DOC_FILES = ["CV_Vitor_Hugo_Long.pdf", "CV_Vitor_Hugo_Short.pdf", "Portfolio_All.pdf", "Portfolio_3D.pdf", "Portfolio_AI.pdf", "Portfolio_Multimedia.pdf", "Portfolio_Design.pdf"]

HIRES = pathlib.Path(os.environ.get("HIRES_DIR", "hires"))
(OUT / "v").mkdir(exist_ok=True)


def _stem(rel):
    return "_".join(pathlib.Path(rel).with_suffix("").parts).replace(" ", "_")


def best_src(prev, pid):
    root = HIRES / pid
    if root.exists():
        for f in root.rglob("*"):
            if f.is_file() and _stem(f.relative_to(root)) == pathlib.Path(prev).stem:
                return f
    return pathlib.Path(prev)


try:
    CROPORDER = list(((yaml.safe_load(open("config/crops.yml")) or {}).get("crops") or {}).keys())
except Exception:
    CROPORDER = []


def web_reel(pid):
    import subprocess
    reels = sorted(glob.glob(f"reports/{pid}/reel/*.mp4"))
    if not reels or not shutil.which("ffmpeg"):
        return None
    out = OUT / "v" / f"{pid}.mp4"; poster = OUT / "v" / f"{pid}.jpg"
    if not out.exists() or out.stat().st_size < 10000:
        tmp = out.with_suffix(".tmp.mp4")
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", reels[0], "-t", "30", "-c", "copy", "-an", "-movflags", "+faststart", str(tmp)], check=False)
        if r.returncode == 0 and tmp.exists():
            tmp.replace(out)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "1", str(poster)], check=False)
        else:
            tmp.unlink(missing_ok=True); print("  reel skipped (bad source):", reels[0])
    return (f"v/{pid}.mp4", f"v/{pid}.jpg") if out.exists() else None


import re as _re
STUDIES = _re.findall(r"^## (#\d{3}) · ([^(\n]+)", open("docs/daily-study-briefings.md", encoding="utf-8").read(), _re.M)[:8] if os.path.exists("docs/daily-study-briefings.md") else []
try:
    BV_TILES = (yaml.safe_load(open("config/bv_tiles.yml")) or {}).get("projects") or {}
except Exception:
    BV_TILES = {}
PROJ = []
for p in reg:
    prev = [x for x in sorted(glob.glob(f"reports/{p['id']}/preview/*.jpg")) if not os.path.basename(x).startswith("2026_-_FINAIS")]
    _bvt = (BV_TILES.get(p["id"]) or None)   # tiles chosen on boundvisuals.com (config/bv_tiles.yml, read from the BV grid 18/12)
    if _bvt:
        prev = [x for x in prev if pathlib.Path(x).stem in _bvt] or prev
    if not prev:
        continue
    prev.sort(key=lambda x: (CROPORDER.index(pathlib.Path(x).stem) if pathlib.Path(x).stem in CROPORDER else 999, x))
    land = [x for x in prev if Image.open(x).width / Image.open(x).height > 1.2]
    if land:
        prev.remove(land[0]); prev.insert(0, land[0])
    PROJ.append({"id": p["id"], "title": p.get("title", p["id"]), "client": p.get("client"), "year": p.get("year"),
                 "imgs": [best_src(x, p["id"]) for x in prev], "reel": None, "bv_url": p.get("bv_url")})

archi_src = []
for p in reg:
    prev = [x for x in sorted(glob.glob(f"reports/{p['id']}/preview/*.jpg")) if not os.path.basename(x).startswith("2026_-_FINAIS")]
    land = [x for x in prev if Image.open(x).width / Image.open(x).height > 1.2]
    if land:
        archi_src.append((land[0], p.get("title", p["id"])))


TOOLS = [("3D", ["3ds Max", "Chaos Corona", "Unreal Engine", "Blender", "Bridge", "Fab"]),
     ("AI", ["ComfyUI", "Flora AI", "Nano Banana", "GPT Image", "Seedream", "Flux", "Midjourney", "Qwen Image", "Ideogram", "Krea", "Magnific", "Topaz Labs",
             "Seedance", "Kling", "Veo", "Sora", "Wan", "LTX", "MiniMax Hailuo", "Runway", "Higgsfield", "Arcads AI", "ElevenLabs", "Suno", "Claude", "ChatGPT", "Gemini"]),
     ("Adobe & editing", ["Adobe Photoshop", "Adobe Illustrator", "Adobe InDesign", "Adobe Premiere Pro", "Adobe After Effects", "Adobe Lightroom", "Adobe Media Encoder", "Figma"]),
     ("Ads & web", ["Meta Ads", "Google Ads", "LinkedIn Ads", "Reddit Ads", "WordPress", "Elementor", "HTML · CSS · JS"])]
BIO = yaml.safe_load(open("docs/bio.yml", encoding="utf-8"))
LAB = (yaml.safe_load(open("config/lab.yml", encoding="utf-8")) or {}) if os.path.exists("config/lab.yml") else {}
TX = {
 "en": dict(role_short="3D · AI · Multimedia", avail="Available for work", see="See the work", talk="Let’s talk", see_all="See all work",
   sub="<b>3D</b> images and films. <b>AI</b> image, video and audio, directed like a real production, never generic. <b>Multimedia</b>: image, video, design, performance ads design, web, apps and software, for brands that need to sell and perform.",
   k_sel="Selected work", h_sel="Work across 3D, AI and Multimedia.", work_sub="3D projects open on Bound Visuals, my 3D brand. Design, photography, video and websites are in the archive below.",
   k_what="What I do", h_what="Three disciplines, one eye.", k_tools="Some tools that I work with",
   what_d=["3D for still and moving images, with maximum attention to detail and an experience built on emotion. Published under my 3D brand, Bound Visuals.",
           "Image, video and audio made with AI. Always directed and art-directed, never generic.",
           "Image, video, design, performance ads design, web, apps and software. Often hybrid work, built faster with AI, for brands that need to sell and perform."],
   bv_go="See the 3D work on Bound Visuals",
   tools=TOOLS,
   h_about="Hello, I’m Vítor Hugo.", k_recos="What they say about me", recos_n="{n} recommendations on LinkedIn · drag or scroll sideways", flora="Open the Flora AI canvas", flora_s="See every node of this project in Flora AI, view only.", flora_t="Flora AI canvas", k_method="My method", method_sub="Behind this work there is a written method: production bibles, pipeline notes, plans and decision logs I built and keep improving. These documents stay private. This is what each one covers; I am happy to walk through them in an interview.", method_lock="Private · walkthrough on request", case="Case study", c_for="For", c_year="Year", c_type="Format", c_tools="Tools", c_brief="Brief", c_approach="Approach", c_result="Result", c_tested="What I tested", c_prompt="Prompt", c_settings="Settings", lab_k="Lab", lab_hh="Tests, experiments and work in progress.", lab_hs="Where I work freely: model tests, workflows and unfinished projects, shown as they are.", lab_go="Enter the Lab", c_finals="Frames from the film", c_process="Process", soon="soon", fcats=[("3d", "3D Architecture"), ("p3d", "3D Product"), ("aiimg", "AI Image"), ("aivid", "AI Film & Video"), ("anim", "Animation"), ("app", "Web & Apps")], acats=[("design", "Design"), ("photo", "Photography"), ("video", "Video"), ("web", "Web design"), ("a3d", "3D")], k_arc="Archive", h_arc="Design, photography, video and websites.", arc_sub="Not my focus today, but proof of the craft behind everything I make now. Made at Anca Design Studio and Maionese Design, with credits on every project.", h_docs="Download my CV and portfolios.", tabs=[("story", "My story"), ("exp", "Experience"), ("recos", "Recommendations"), ("docs", "CV & portfolios")], what_n="What I do", about_n="About me",
   jump="Jump to the archive ↓", more_l="Show more ({n})", legal_t="Legal", privacy_t="Privacy", cookies_t="Cookies", lre="Livro de Reclamações", phone_note="Call to a national mobile network", lab_link="Lab",
   lab_t="Lab", lab_sub="This is my lab: the place where I work freely. Making-ofs, behind the scenes, drafts, experiments, tests and unfinished projects, shown as they are. It’s how I learn, and where new ideas start.", lab_cats={}),
 "pt": dict(role_short="3D · AI · Multimédia", avail="Disponível para trabalhar", see="Ver o trabalho", talk="Vamos falar", see_all="Ver todo o trabalho",
   sub="Imagens e filmes <b>3D</b>. Imagem, vídeo e áudio com <b>AI</b>, dirigidos como uma produção a sério, nunca genéricos. <b>Multimédia</b>: imagem, vídeo, design, design de anúncios de performance, web, apps e software, para marcas que precisam de vender e de render.",
   k_sel="Trabalho selecionado", h_sel="Trabalho em 3D, AI e Multimédia.", work_sub="Os projetos 3D abrem na Bound Visuals, a minha marca 3D. Design, fotografia, vídeo e sites estão no arquivo, mais abaixo.",
   k_what="O que faço", h_what="Três disciplinas, um só olhar.", k_tools="Algumas ferramentas com que trabalho",
   what_d=["3D para imagem fixa e em movimento, com atenção máxima ao detalhe e uma experiência construída sobre a emoção. Publicado na minha marca 3D, a Bound Visuals.",
           "Imagem, vídeo e áudio feitos com AI. Sempre com direção e direção de arte, nunca genéricos.",
           "Imagem, vídeo, design, design de anúncios de performance, web, apps e software. Muitas vezes trabalho híbrido, feito mais depressa com AI, para marcas que precisam de vender e de render."],
   bv_go="Ver o trabalho 3D na Bound Visuals",
   tools=TOOLS,
   h_about="Olá, sou o Vítor Hugo.", k_recos="O que dizem sobre mim", recos_n="{n} recomendações no LinkedIn · arrasta ou desliza para o lado", flora="Abrir o canvas no Flora AI", flora_s="Vê todos os nós deste projeto no Flora AI, só para visualizar.", flora_t="Canvas Flora AI", k_method="O meu método", method_sub="Por trás deste trabalho há um método escrito: bíblias de produção, notas de pipeline, planos e registos de decisões que construí e continuo a melhorar. Estes documentos ficam privados. Isto é o que cada um cobre; mostro-os com gosto numa entrevista.", method_lock="Privado · mostro a pedido", case="Case study", c_for="Para", c_year="Ano", c_type="Formato", c_tools="Ferramentas", c_brief="Brief", c_approach="Abordagem", c_result="Resultado", c_tested="O que testei", c_prompt="Prompt", c_settings="Definições", lab_k="Lab", lab_hh="Testes, experiências e trabalho em curso.", lab_hs="Onde trabalho em liberdade: testes de modelos, fluxos de trabalho e projetos por acabar, mostrados tal como estão.", lab_go="Entrar no Lab", c_finals="Fotogramas do filme", c_process="Processo", soon="em breve", fcats=[("3d", "3D Arquitetura"), ("p3d", "3D Produto"), ("aiimg", "Imagem AI"), ("aivid", "Filme e vídeo AI"), ("anim", "Animação"), ("app", "Web e apps")], acats=[("design", "Design"), ("photo", "Fotografia"), ("video", "Vídeo"), ("web", "Web design"), ("a3d", "3D")], k_arc="Arquivo", h_arc="Design, fotografia, vídeo e sites.", arc_sub="Hoje não é o meu foco, mas é a prova do ofício por trás de tudo o que faço agora. Feito na Anca Design Studio e na Maionese Design, com créditos em cada projeto.", h_docs="Descarrega o meu CV e portfólios.", tabs=[("story", "A minha história"), ("exp", "Experiência"), ("recos", "Recomendações"), ("docs", "CV e portfólios")], what_n="O que faço", about_n="Sobre mim",
   jump="Ir para o arquivo ↓", more_l="Ver mais ({n})", legal_t="Informação legal", privacy_t="Privacidade", cookies_t="Cookies", lre="Livro de Reclamações", phone_note="Chamada para rede móvel nacional", lab_link="Lab",
   lab_t="Lab", lab_sub="Este é o meu laboratório: o sítio onde trabalho em liberdade. Making-ofs, bastidores, rascunhos, experiências, testes e projetos por acabar, mostrados tal como estão. É assim que aprendo, e é aqui que nascem as ideias novas.", lab_cats={}),
}

def cfld(c, k, lang):
    return (c.get(k + "_pt") if lang == "pt" else None) or c.get(k, "")


def case_docs(c, lang, d):
    """Documentation: each entry [label, pdf, label_pt]; pages pre-rendered in <pdf stem>-pages/*.jpg. PDF offered for download."""
    if not c.get("docs"):
        return ""
    k = "Documentation" if lang == "en" else "Documentação"
    sub = ("The short note I delivered with the work. Click a page to read it, or download the PDF."
           if lang == "en" else "A nota curta que entreguei com o trabalho. Clica numa página para a ler, ou descarrega o PDF.")
    h = f'<div class="sh cs-s"><div><div class="k"><i>{"04" if c.get("method") else "03"}</i>{k}</div><p class="wsub">{sub}</p></div></div>'
    (OUT / "files" / "cases").mkdir(parents=True, exist_ok=True)
    for D in c["docs"]:
        lab = D[2] if lang == "pt" and len(D) > 2 else D[0]
        pdf = d / D[1]
        if not pdf.exists():
            continue
        fn = f"{c['id']}-{pdf.stem}.pdf".replace(" ", "_")
        shutil.copy(pdf, OUT / "files" / "cases" / fn)
        pages = sorted((d / (str(pathlib.Path(D[1]).with_suffix("")) + "-pages")).glob("*.jpg"))
        tl = ""
        for i, pg in enumerate(pages):
            u, W, H = pic(pg, 1800, f"case-{c['id']}-{pdf.stem[:30]}-{i:02d}".replace(" ", "_"), 90)
            tl += f'<figure class="t" data-c="doc" data-p="doc" data-name="{e(lab)} · {i + 1}/{len(pages)}" data-full="{u}"><div class="im"><img src="{u}" width="{W}" height="{H}" alt="{e(lab)} p. {i + 1}" loading="lazy" decoding="async"></div></figure>'
        h += (f'<div class="doc-h"><b>{e(lab)}</b><a class="btn" href="files/cases/{fn}" target="_blank" rel="noopener">PDF ↓</a></div>'
              f'<div class="grid all docg">{tl}</div>')
    return h


def case_method(c, lang, X):
    if not c.get("method"):
        return ""
    d = CD / c["dir"]; h = ""
    for i, m in enumerate(c["method"]):
        t = m[1] if lang == "pt" else m[0]; tz = m[4] if lang == "pt" else m[3]
        im = ""
        if (d / m[5]).exists():
            u, W, H = pic(d / m[5], 640, f"case-{c['id']}-m{i:02d}")
            im = f'<div class="mc-im"><img src="{u}" width="{W}" height="{H}" alt="" loading="lazy" decoding="async"><span>🔒</span></div>'
        h += f'<article class="mc">{im}<div><b>{e(t)}</b><i>{e(m[2])}</i><p>{e(tz)}</p></div></article>'
    return (f'<div class="sh cs-s"><div><div class="k"><i>03</i>{e(X["k_method"])}</div><p class="wsub">{e(X["method_sub"])}</p></div></div>'
            f'<div class="mg">{h}</div><p class="lock">{e(X["method_lock"])}</p>')


def flora_btn(c, X, cls="btn pri"):
    return f'<a class="{cls} fb" href="{e(c["flora"])}" target="_blank" rel="noopener"><span class="fdot"></span>{e(X["flora"])} ↗</a>' if c.get("flora") else ""


def next_case(c, lang):
    live = [x for x in CASES if (CD / x["dir"] / x.get("poster", "x")).exists() and not x.get("lab_only") and not x.get("archive")]
    if c not in live or len(live) < 2:
        return ""
    n = live[(live.index(c) + 1) % len(live)]
    return f'<a class="nxc" href="../{n["id"]}/"><span>{"Next case" if lang == "en" else "Próximo case"}</span><b>{e(cfld(n, "title", lang))} →</b></a>'


def case_html(c, lang, X, UI):
    d = CD / c["dir"]
    vid = ""
    vl = c.get("videos") or ([["", c["video"]]] if c.get("video") else [])
    pu = pic(d / c["poster"], 1920, f"case-{c['id']}-poster", 92)[0] if c.get("poster") else ""
    for k, vv in enumerate(vl):
        lab, f = vv[0], vv[1]
        if lang == "pt" and len(vv) > 2:
            lab = vv[2]
        if not (d / f).exists():
            continue
        fn = f"case-{c['id']}{'' if k == 0 else '-' + str(k)}.mp4"
        shutil.copy(d / f, OUT / "i" / fn)
        vert = "9x16" in f or "vertical" in f
        cap = f'<p class="vc">{e(lab)}</p>' if lab else ""
        vid += f'<div class="cs-v{" vt" if vert else ""}"><video{" style=view-transition-name:hero" if k == 0 else ""} muted loop autoplay playsinline preload="metadata"{" poster=" + chr(34) + pu + chr(34) if k == 0 else ""} src="i/{fn}"></video>{cap}</div>'
    facts = [(X["c_for"], cfld(c, "client", lang)), (X["c_year"], c.get("year", "")), (X["c_type"], cfld(c, "type", lang)), (X["c_tools"], c.get("tools", ""))]
    fx = "".join(f'<div><span>{e(k)}</span>{e(v)}</div>' for k, v in facts if v)
    row = lambda lab, body: f'<div class="cs-r"><div class="k">{e(lab)}</div>{body}</div>'
    txt = row(X["c_brief"], f'<p>{e(cfld(c, "brief", lang))}</p>') if c.get("brief") else ""
    tl = c.get("tested_" + lang) or c.get("tested")
    if tl:
        txt += row(X["c_tested"], '<ul class="cs-l">' + "".join(f"<li>{e(x)}</li>" for x in tl) + "</ul>")
    if c.get("prompt"):
        txt += row(X["c_prompt"], f'<pre class="cs-pr">{e(c["prompt"].strip())}</pre>')
    if c.get("settings"):
        txt += row(X["c_settings"], f'<p>{e(cfld(c, "settings", lang))}</p>')
    txt += "".join(row(lab, f'<p>{e(cfld(c, key, lang))}</p>') for key, lab in (("approach", X["c_approach"]), ("result", X["c_result"])) if c.get(key))
    def figs(pats, group, caps):
        h = ""
        for pat in pats:
            for f in sorted(d.glob(pat)):
                u, W, H = pic(f, 1400, f"case-{c['id']}-{f.parent.name}-{f.stem}"); uf = full(f, f"case-{c['id']}-{f.parent.name}-{f.stem}")
                cap = re.sub(r"^\d+_", "", f.stem).replace("-", " ").capitalize() if caps else cfld(c, "title", lang)
                cap = cap.replace("Floraai", "Flora AI").replace("floraai", "Flora AI")
                h += f'<figure class="t" data-c="{group}" data-p="{group}" data-name="{e(cap)}" data-full="{uf}" data-cur="{e(UI["view"])}"><div class="im"><img src="{u}" width="{W}" height="{H}" alt="{e(cap)}" loading="lazy" decoding="async"></div>{"<figcaption><b>" + e(cap) + "</b></figcaption>" if caps else ""}</figure>'
        return h
    lk = "".join(f'<a class="btn" href="{e(L[1])}" target="_blank" rel="noopener">{e(L[2] if lang == "pt" and len(L) > 2 else L[0])} ↗</a>' for L in c.get("links", []))
    return (f'<div class="cs-h"><a class="bk" href="{"../#archive" if c.get("archive") else "../"}">← {e(("Archive" if lang == "en" else "Arquivo") if c.get("archive") else UI["work"])}</a><div class="k">{e(X["case"])} · {e(cfld(c, "type", lang))}</div>'
            f'<h1 class="wh">{e(cfld(c, "title", lang))}</h1><p class="wsub">{e(cfld(c, "summary", lang))}</p>'
            f'{"<div class=cta style=margin-top:18px>" + flora_btn(c, X) + "<span class=fs>" + e(X["flora_s"]) + "</span></div>" if c.get("flora") else ""}<div class="cs-f">{fx}</div>'
            f'{"<p class=cs-n>" + e(cfld(c, "note", lang)) + "</p>" if c.get("note") else ""}</div>{vid}'
            f'<div class="cs-t">{txt}</div>'
            f'<div class="sh cs-s"><div><div class="k"><i>01</i>{e(cfld(c, "finals_label", lang) or X["c_finals"])}</div></div></div><div class="grid all">{figs(c.get("finals", []), "fin", False)}</div>'
            + (f'<div class="sh cs-s"><div><div class="k"><i>02</i>{e(cfld(c, "process_label", lang) or X["c_process"])}</div></div>{flora_btn(c, X, "btn")}</div><div class="grid all g4">{figs(c.get("process", []), "proc", True)}</div>' if c.get("process") else "") +
            f'{case_method(c, lang, X)}{case_docs(c, lang, d)}'
            f'<div class="cta" style="margin-top:clamp(40px,8vh,90px)">{flora_btn(c, X)}{lk}</div>' + next_case(c, lang))


def lab_tiles(lang, cpre="../work/"):
    """Lab items from config/lab.yml (only publish: true). Files live in docs/lab/. Returns (tiles, [(cat, label)])."""
    tiles, cats = [], []
    for it in LAB.get("items") or []:
        if not it.get("publish"):
            continue
        cat = it.get("cat", "lab"); lab = (it.get("cat_pt") if lang == "pt" else None) or it.get("cat_label") or cat
        if (cat, lab) not in cats:
            cats.append((cat, lab))
        title = (it.get("title_pt") if lang == "pt" else None) or it.get("title", "")
        note = (it.get("note_pt") if lang == "pt" else None) or it.get("note", "")
        if it.get("case"):
            c = next((x for x in CASES if x["id"] == it["case"]), None)
            if c:
                d = CD / c["dir"]
                pu, PW_, PH_ = pic(d / c["poster"], 1400, f"case-{c['id']}")
                shutil.copy(d / c["loop"], OUT / "i" / f"case-{c['id']}-loop.mp4")
                tiles.append(f'<a class="t cs{" w2" if PW_ / PH_ > 1.3 else ""}" data-c="{cat}" data-p="lab" data-g="case-{c['id']}" href="{cpre}{c["id"]}/"><div class="im"><video src="i/case-{c["id"]}-loop.mp4" poster="{pu}" width="{PW_}" height="{PH_}" muted loop playsinline preload="none" disablepictureinpicture></video><span class="pl">{e(TX[lang]["case"])}</span></div><figcaption><b>{e(cfld(c, "title", lang))}</b><span>{e(cfld(c, "type", lang))} · {e(c.get("year", ""))}</span></figcaption></a>')
            continue
        for f in it.get("files", []):
            f = pathlib.Path("docs/lab") / f
            if not f.exists():
                continue
            nm = "lab-" + re.sub(r"[^a-z0-9]+", "-", str(f.relative_to("docs/lab")).lower()).strip("-")
            if f.suffix.lower() == ".mp4":
                shutil.copy(f, OUT / "i" / (nm + ".mp4"))
                post = f.with_suffix(".jpg")
                u, W, H = pic(post, 1400, nm) if post.exists() else ("", 16, 9)
                snd = ' data-sound="1"' if it.get("sound") else ""
                media = f'<video src="i/{nm}.mp4" poster="{u}" width="{W}" height="{H}" muted loop playsinline preload="none" disablepictureinpicture></video>'
                tiles.append(f'<figure class="t{" w2" if W / H > 1.3 else ""}" data-c="{cat}" data-p="lab" data-g="lab-{it.get('id', title)}" data-name="{e(title)}" data-full="i/{nm}.mp4" data-poster="{u}"{snd}><div class="im">{media}{"<span class=pl>🔊</span>" if snd else ""}</div><figcaption><b>{e(title)}</b><span>{e(note or lab)}</span></figcaption></figure>')
            else:
                u, W, H = pic(f, 1400, nm); uf = full(f, nm)
                tiles.append(f'<figure class="t{" w2" if W / H > 1.3 else ""}" data-c="{cat}" data-p="lab" data-g="lab-{it.get('id', title)}" data-name="{e(title)}" data-full="{uf}"><div class="im"><img src="{u}" width="{W}" height="{H}" alt="{e(title)}" loading="lazy" decoding="async"></div><figcaption><b>{e(title)}</b><span>{e(note or lab)}</span></figcaption></figure>')
    return tiles, cats


def marquee(groups):
    """Tools as two slow rows that never end (second copy hidden from screen readers). Pauses on hover."""
    items = [(g, ts) for g, ts in groups]
    rows = [items[:1] + items[2:], items[1:2]] if len(items) > 2 else [items]
    out = ""
    for k, row in enumerate(rows):
        one = "".join(f'<b>{e(g)}</b>' + "".join(f"<span>{e(t)}</span>" for t in ts) for g, ts in row)
        out += f'<div class="mq{" r" if k else ""}"><div class="mq-t"><div style="display:flex">{one}</div><div style="display:flex" aria-hidden="true">{one}</div></div></div>'
    return out


LEGAL = {"name": "Vítor Hugo Barros da Silva", "nif": "237 021 153",
         "addr": "Largo Santa Maria de Coreixas nº 76, 4560-173 Irivo, Penafiel, Portugal",
         "mails": ["info@boundvisuals.com", "vitorhugobs@hotmail.com"], "updated": "08/12/2026"}


def footer(lang, base, X, T):
    lg = base + "legal/"
    return (f'<span>© 2026 Vítor Hugo · Portugal</span>'
            f'<span class="fo"><a href="{lg}">{e(X["legal_t"])}</a><a href="{lg}#privacy">{e(X["privacy_t"])}</a><a href="{lg}#cookies">{e(X["cookies_t"])}</a>'
            f'<a class="lre" href="https://www.livroreclamacoes.pt/Inicio/" target="_blank" rel="noopener">{e(X["lre"])}</a></span>'
            f'<a href="{BV}" target="_blank" rel="noopener">{e(T["footer_bv"])}</a>')


def legal_html(lang, X):
    L = LEGAL; ph = CV["phone"]; mails = " · ".join(f'<a href="mailto:{m}">{m}</a>' for m in L["mails"])
    note = "Chamada para rede móvel nacional"
    if lang == "pt":
        body = f"""
<h2 id="legal">Identificação</h2>
<dl><dt>Prestador de serviços</dt><dd>{L["name"]}, trabalhador independente (Vítor Hugo · Bound Visuals)</dd>
<dt>NIF</dt><dd>{L["nif"]}</dd><dt>Morada</dt><dd>{L["addr"]}</dd><dt>Email</dt><dd>{mails}</dd>
<dt>Telefone</dt><dd><a href="{TEL}">{ph}</a> <small>({note})</small></dd></dl>
<h2 id="complaints">Reclamações e resolução de litígios</h2>
<p>Pode apresentar uma reclamação no <a href="https://www.livroreclamacoes.pt/Inicio/" target="_blank" rel="noopener">Livro de Reclamações Eletrónico</a>.</p>
<p>Em caso de litígio de consumo, o consumidor pode recorrer a uma entidade de Resolução Alternativa de Litígios (RAL): o <a href="https://www.triave.pt" target="_blank" rel="noopener">TRIAVE · Centro de Arbitragem de Conflitos de Consumo do Ave, Tâmega e Sousa</a>, competente para Penafiel, ou o <a href="https://www.cniacc.pt" target="_blank" rel="noopener">CNIACC · Centro Nacional de Informação e Arbitragem de Conflitos de Consumo</a>. Mais informação no <a href="https://www.consumidor.gov.pt" target="_blank" rel="noopener">Portal do Consumidor</a>.</p>
<h2 id="privacy">Política de privacidade</h2>
<p>O responsável pelo tratamento dos dados é {L["name"]} (contactos acima).</p>
<p><b>Que dados recolho.</b> Este site não tem formulários, contas, publicidade nem ferramentas de estatística ou rastreio. Só recebo os dados que me envia por iniciativa própria: por email, telefone ou redes sociais (normalmente nome, contacto e o conteúdo da mensagem).</p>
<p><b>Para quê.</b> Para responder ao seu contacto e, se trabalharmos juntos, para preparar propostas, cumprir o contrato e emitir faturas.</p>
<p><b>Fundamento.</b> As suas diligências pré-contratuais e o contrato; o cumprimento de obrigações legais (faturação e contabilidade).</p>
<p><b>Durante quanto tempo.</b> As mensagens são guardadas enquanto forem necessárias para o contacto ou para o projeto. Os documentos de faturação são guardados durante o prazo exigido pela lei fiscal.</p>
<p><b>Partilha.</b> Não vendo nem cedo dados a ninguém. O alojamento do site (PTServidor) regista dados técnicos de acesso (como o endereço IP, a data e a página pedida) por razões de segurança e funcionamento. Os links para LinkedIn, Behance, Instagram, YouTube, Flora AI e outros levam a sites com políticas próprias.</p>
<p><b>Os seus direitos.</b> Pode pedir acesso, retificação, apagamento, limitação, portabilidade dos seus dados ou opor-se ao tratamento, escrevendo para {mails}. Pode também apresentar queixa à <a href="https://www.cnpd.pt" target="_blank" rel="noopener">CNPD · Comissão Nacional de Proteção de Dados</a>.</p>
<h2 id="cookies">Cookies</h2>
<p>Este site não usa cookies. Guarda apenas, no seu próprio navegador, a escolha entre modo claro e escuro (chave <code>vh-theme</code>). Essa informação nunca sai do seu dispositivo e pode apagá-la a qualquer momento nas definições do navegador. Por isso não é pedido consentimento.</p>
<h2 id="copyright">Direitos de autor</h2>
<p>Imagens, filmes e textos deste site são de Vítor Hugo, salvo indicação em contrário. Nos trabalhos para clientes, marcas e testes de emprego, os direitos são partilhados ou pertencem a essas entidades, como indicado em cada projeto. Não é permitido reutilizar este conteúdo sem autorização escrita.</p>
<p><small>Última atualização: {L["updated"]}</small></p>"""
        head = "Informação legal"; sub = "Identificação, reclamações, privacidade, cookies e direitos de autor."
    else:
        body = f"""
<h2 id="legal">Legal notice</h2>
<dl><dt>Service provider</dt><dd>{L["name"]}, self-employed (Vítor Hugo · Bound Visuals)</dd>
<dt>Tax number (NIF)</dt><dd>PT {L["nif"]}</dd><dt>Address</dt><dd>{L["addr"]}</dd><dt>Email</dt><dd>{mails}</dd>
<dt>Phone</dt><dd><a href="{TEL}">{ph}</a> <small>(Call to a national mobile network)</small></dd></dl>
<h2 id="complaints">Complaints and dispute resolution</h2>
<p>You can file a complaint in the Portuguese <a href="https://www.livroreclamacoes.pt/Inicio/" target="_blank" rel="noopener">Electronic Complaints Book (Livro de Reclamações)</a>.</p>
<p>In a consumer dispute, consumers may turn to an Alternative Dispute Resolution entity: <a href="https://www.triave.pt" target="_blank" rel="noopener">TRIAVE · Consumer Arbitration Centre of Ave, Tâmega and Sousa</a>, competent for Penafiel, or <a href="https://www.cniacc.pt" target="_blank" rel="noopener">CNIACC · National Consumer Arbitration Centre</a>. More at the <a href="https://www.consumidor.gov.pt" target="_blank" rel="noopener">Portuguese Consumer Portal</a>.</p>
<h2 id="privacy">Privacy policy</h2>
<p>The data controller is {L["name"]} (contacts above).</p>
<p><b>What I collect.</b> This site has no forms, accounts, ads, analytics or tracking tools. I only receive the data you choose to send me by email, phone or social media (usually your name, contact details and your message).</p>
<p><b>Why.</b> To reply to you and, if we work together, to prepare proposals, carry out the contract and issue invoices.</p>
<p><b>Legal basis.</b> Steps you ask for before a contract, and the contract itself; legal obligations (invoicing and accounting).</p>
<p><b>How long.</b> Messages are kept for as long as the conversation or the project needs them. Invoicing records are kept for the period required by Portuguese tax law.</p>
<p><b>Sharing.</b> I never sell or hand over your data. The hosting provider (PTServidor) logs technical access data (such as IP address, date and page requested) for security and operation. Links to LinkedIn, Behance, Instagram, YouTube, Flora AI and others lead to sites with their own policies.</p>
<p><b>Your rights.</b> You can ask to access, correct, erase, restrict or port your data, or object to its use, by writing to {mails}. You can also complain to the Portuguese data protection authority, <a href="https://www.cnpd.pt" target="_blank" rel="noopener">CNPD</a>.</p>
<h2 id="cookies">Cookies</h2>
<p>This site uses no cookies. It only stores, in your own browser, your light or dark mode choice (key <code>vh-theme</code>). It never leaves your device and you can clear it any time in your browser settings, so no consent banner is needed.</p>
<h2 id="copyright">Copyright</h2>
<p>Images, films and texts on this site are by Vítor Hugo unless stated otherwise. For client work, brand work and job tests, rights are shared with or belong to those parties, as stated on each project. Please do not reuse this content without written permission.</p>
<p><small>Last updated: {L["updated"]}</small></p>"""
        head = "Legal"; sub = "Legal notice, complaints, privacy, cookies and copyright."
    return f'<h1 class="wh">{head}</h1><p class="wsub">{sub}</p><div class="lg-b">{body}</div>'


def arch_loop(c, ratio):
    """Animated thumbnail of an archive project (all its images, whole, crossfading). Built once, reused (site/i cache)."""
    imgs = [CD / c["dir"] / f for f in c.get("finals", []) if not str(f).lower().endswith(".gif")]
    imgs = [x for x in imgs if x.exists()]
    if len(imgs) < 2:
        return ""
    fn = OUT / "i" / f"arch-{c['id']}.mp4"
    if not fn.exists():
        try:
            sys.path.insert(0, "scripts"); import make_archive_loop
            make_archive_loop.make(imgs, fn, ratio)
        except Exception as ex:
            print("archive loop failed", c["id"], ex); return ""
    return f"i/{fn.name}"


def _build(lang, pk="home", case=None):
    T = dict(EN)
    if lang == "pt":
        T.update({k: v for k, v in PT.items() if v})
    pre = ("../" if lang == "pt" else "") + ("../" if pk in ("work", "lab", "legal") else "") + ("../../" if pk == "case" else "")
    base = {"home": "", "work": "../", "lab": "../", "legal": "../", "case": "../../"}[pk]
    projs = []
    for P in PROJ:
        meta = " · ".join(x for x in [str(P["client"] or ""), str(P["year"] or ""), "3D + AI", f'{len(P["imgs"])} {T.get("images", "images")}'] if x)
        strip = ""
        if P["reel"]:
            strip += f'<video src="{pre}{P["reel"][0]}" poster="{pre}{P["reel"][1]}" muted loop playsinline autoplay preload="none" aria-label="Reel {e(P["title"])}"></video>'
        strip += "".join(tag(x, P["title"], 2400) for x in P["imgs"])
        projs.append(f'<article class="proj"><div class="ph"><h3>{e(P["title"])}</h3><span>{e(meta)}</span></div><div class="strip">{strip}</div></article>')
    hero_src = PROJ[0]["imgs"][0] if PROJ else M / "portrait.jpg"
    archi = "".join(f'<a class="tile" href="{BV}" target="_blank" rel="noopener">{tag(src, t, 1000)}<span>{e(t)} ↗</span></a>' for src, t in archi_src)
    exp = "".join(f'<li><span class="d">{e(d)}</span><b>{e(r)}</b><span class="o">{e(o)}</span></li>' for d, r, o in T["experience"])
    recos = "".join(f'<blockquote>{"".join("<p>" + e(x.strip()) + "</p>" for x in ("“" + str(r.get("text_" + lang) or r["text"]).strip() + "”").split(chr(10)) if x.strip())}<cite><b>{e(r["who"])}</b> {e(r.get("role_" + lang) or r["role"])}</cite></blockquote>' for r in CV["recommendations"])
    dl = "".join(f'<a href="files/{f}" target="_blank" rel="noopener">{e(t)} <i>PDF ↓</i></a>' for t, f in zip(T["docs"], DOC_FILES))
    lab = T["contact_labels"]
    links = [(lab[0], CV["phone"], TEL), (lab[1], CV["email"], "mailto:" + CV["email"]),
             (lab[2], "criativovitorhugo", "https://www.linkedin.com/in/" + CV["linkedin"]),
             (lab[3], "criativovitorhugo", "https://www.behance.net/" + CV["behance"]),
             (lab[4], CV["instagram"], "https://www.instagram.com/" + CV["instagram"].lstrip("@")),
             (lab[5], "boundvisuals.com", BV)]
    contact = ""
    contact_l = "".join(f'<a href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}>{l} <span>{e(t)}</span></a>' for l, t, h in links[:1] + links[2:])
    hero_img = tag(hero_src, "Vítor Hugo — 3D + AI", 2800, "heroimg").replace("loading=\"lazy\"", "fetchpriority=\"high\"")
    portrait = tag(M / "portrait.webp", "Vítor Hugo", 900, "portrait")
    hrefs = ["#projects", BV, "#ads", "#ads", "#lab"]
    dhtml = "".join(f'<a class="disc" href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}><span class="n">0{i+1}</span><b>{e(t)}{" ↗" if h.startswith("http") else ""}</b><p>{e(d)}</p></a>'
                    for i, ((t, d), h) in enumerate(zip(T["disc"], hrefs)))
    ads_list = "".join(f"<li>{e(x)}</li>" for x in T["deliver"])
    N = T["nav"]
    ig = CV["instagram"].lstrip("@")
    other = ("PT", "pt/", "pt-PT") if lang == "en" else ("EN", "../", "en")
    tick = (T["ticker"] + " · &nbsp;") * 2
    UI = {"en": dict(all_work="All work", disc="Disciplines", work="Work", about="About", contact="Contact", light="Light", dark="Dark", scroll="Scroll", view="View", close="Close", k_disc="What I do", k_work="Selected work", imgs="images", all="All", photo="Photo", video="Video", web="Web", design="Design", note="3D work lives at Bound Visuals — click a 3D thumbnail to open it there."),
          "pt": dict(all_work="Todo o trabalho", disc="Disciplinas", work="Trabalho", about="Sobre", contact="Contacto", light="Claro", dark="Escuro", scroll="Scroll", view="Ver", close="Fechar", k_disc="O que faço", k_work="Trabalho selecionado", imgs="imagens", all="Tudo", photo="Foto", video="Vídeo", web="Web", design="Design", note="O trabalho 3D vive na Bound Visuals — clica numa miniatura 3D para a abrir lá.")}[lang]
    ig = CV["instagram"].lstrip("@")
    other = (("PT", "pt/", "pt-PT") if lang == "en" else ("EN", "../", "en")) if pk == "home" else (("PT", "../pt/work/", "pt-PT") if lang == "en" else ("EN", "../../work/", "en"))
    if pk == "case":
        other = ("PT", f"../../pt/work/{case['id']}/", "pt-PT") if lang == "en" else ("EN", f"../../../work/{case['id']}/", "en")
    if pk == "lab":
        other = ("PT", "../pt/lab/", "pt-PT") if lang == "en" else ("EN", "../../lab/", "en")
    if pk == "legal":
        other = ("PT", "../pt/legal/", "pt-PT") if lang == "en" else ("EN", "../../legal/", "en")
    nn = lambda i: f"{i + 1:02d}"
    cats = "".join(f'<div>{"<a href=" + BV + " target=_blank rel=noopener>" if i == 0 else ""}<b>{e(n)}{" ↗" if i == 0 else ""}</b>{"</a>" if i == 0 else ""}<ul>{"".join("<li>" + e(x) + "</li>" for x in subs)}</ul></div>' for i, (n, subs) in enumerate(T["cats"]))
    tiles3, tilesA = [], []
    for P in PROJ:
        meta = " · ".join(x for x in [str(P["client"] or ""), str(P["year"] or "")] if x)
        for k, src in enumerate(P["imgs"]):
            u, W, H = pic(src, 1400)
            tiles3.append((k, P, u, W, H, meta))
    tiles3.sort(key=lambda x: (x[0], [q["id"] for q in PROJ].index(x[1]["id"])))
    secmap = {}
    for sec in AI.get("sections", []):
        sn = (PT.get("ai_sections", {}).get(sec["name"]) or [sec["name"]])[0] if lang == "pt" else sec["name"]
        for it in sec.get("items", []):
            for im in (it.get("img") or []):
                secmap[im] = sn
    for f in (sorted(M.glob("ai-*.jpg")) if VH.get("ai_tiles", True) else []):
        if secmap.get(f.name, "x") == "Workflows" or "workflow" in secmap.get(f.name, "").lower():
            continue
        u, W, H = pic(f, 1400)
        tilesA.append((u, W, H, secmap.get(f.name, "AI")))
    MMD = M / "mm"
    MM = json.loads((MMD / "catalog.json").read_text(encoding="utf-8"))
    tilesM = {c: [] for c in ("photo", "web", "video", "design")}
    for it in MM:
        if it["file"] in HIDE or it["file"] in _GROUPED:
            continue
        u, W, H = pic(mmsrc(it["file"]), 1400); it["_full"] = full(mmsrc(it["file"]))
        vid = ""
        if it.get("video"):
            shutil.copy(MMD / it["video"], OUT / "i" / it["video"]); vid = f"i/{it['video']}"
        tilesM[it["cat"]].append((u, W, H, it["cap"], vid, it.get("url", ""), it["_full"]))
    out = []
    from itertools import zip_longest
    lists = [("3d", tiles3), ("ai", tilesA)] + [(c, tilesM[c]) for c in ("photo", "web", "video", "design")]
    seq = []
    for kind, l in lists:
        for i, x in enumerate(l):
            seq.append(((i + 0.5) / len(l), [k for k, _ in lists].index(kind), kind, x))
    seq.sort(key=lambda z: (z[0], z[1]))
    for _, _, kind, x in seq:
        if True:
            if kind == "3d":
                k, P, u, W, H, meta = x
                href = P.get("bv_url") or BV
                out.append(f'<a class="t" data-c="3d" data-g="{P["id"]}" data-cur="↗" href="{e(href)}" target="_blank" rel="noopener"><div class="im"><img src="{u}" width="{W}" height="{H}" alt="{e(P["title"])}" loading="lazy" decoding="async"></div><figcaption><b>{e(P["title"])}</b><span>{e(meta)} · Bound Visuals ↗</span></figcaption></a>')
            elif kind == "ai":
                u, W, H, sname = x
                out.append(f'<figure class="t" data-c="ai" data-p="ai" data-name="AI · {e(sname)}" data-full="{u}" data-cur="{e(UI["view"])}"><div class="im"><img src="{u}" width="{W}" height="{H}" alt="AI · {e(sname)}" loading="lazy" decoding="async"></div><figcaption><b>AI</b><span>{e(sname)}</span></figcaption></figure>')
            else:
                u, W, H, cap, vid, url, uf = x
                cap = tcap(cap, lang)
                head, _, rest = cap.partition(" · ")
                if url and not vid:
                    host = url.split("/")[2].replace("www.", "")
                    tagname = "Facebook" if "fb.watch" in host or "facebook" in host else ("YouTube" if "youtube" in host else host)
                    out.append(f'<a class="t lk" data-c="{kind}" href="{e(url)}" target="_blank" rel="noopener"><div class="im"><img src="{u}" width="{W}" height="{H}" alt="{e(cap)}" loading="lazy" decoding="async"><span class="pl">{"▶ " if kind == "video" else ""}{e(tagname)} ↗</span></div><figcaption><b>{e(head)}</b><span>{e(rest)}</span></figcaption></a>')
                    continue
                media = (f'<video src="{vid}" poster="{u}" width="{W}" height="{H}" muted loop playsinline preload="none" disablepictureinpicture></video>' if vid
                         else f'<img src="{u}" width="{W}" height="{H}" alt="{e(cap)}" loading="lazy" decoding="async">')
                fl = vid or uf
                out.append(f'<figure class="t" data-c="{kind}" data-p="{kind}" data-name="{e(cap)}" data-url="{e(url)}" data-full="{fl}" data-poster="{u}" data-cur="{e(UI["view"])}"><div class="im">{media}</div><figcaption><b>{e(head)}</b><span>{e(rest)}</span></figcaption></figure>')
    SEL = 12
    cof = lambda h: re.search(r'data-c="(\w+)', h).group(1)
    cofs = lambda h: re.search(r'data-c="([\w ]+)"', h).group(1).split()
    ctiles = []
    for c in CASES:
        d = CD / c["dir"]
        if not (d / c.get("poster", "x")).exists() or c.get("lab_only") or c.get("archive"):
            continue
        pu, PW_, PH_ = pic(d / c["poster"], 1400, f"case-{c['id']}")
        lp = ""
        if c.get("loop") and (d / c["loop"]).exists():
            shutil.copy(d / c["loop"], OUT / "i" / f"case-{c['id']}-loop.mp4"); lp = f"i/case-{c['id']}-loop.mp4"
        media = (f'<video src="{lp}" poster="{pu}" width="{PW_}" height="{PH_}" muted loop playsinline preload="none" disablepictureinpicture></video>' if lp
                 else f'<img src="{pu}" width="{PW_}" height="{PH_}" alt="{e(cfld(c, "title", lang))}" loading="lazy">')
        href = (f"work/{c['id']}/" if pk == "home" else f"{c['id']}/")
        ctiles.append(f'<a class="t cs" data-c="{c.get("cat", "aivid")}" data-g="case-{c['id']}" href="{href}"><div class="im">{media}<span class="pl">{e(TX[lang]["case"])}</span></div><figcaption><b>{e(cfld(c, "title", lang))}</b><span>{e(cfld(c, "type", lang))} · {e(c.get("year", ""))}</span></figcaption></a>')
    FOCUS_C = ("3d", "ai", "p3d", "aiimg", "aivid", "anim", "app")
    focus = ctiles + [h for h in out if cof(h) in FOCUS_C]
    arch = [h for h in out if cof(h) not in FOCUS_C]
    for c in CASES:
        if c.get("archive"):
            pu_, PW2, PH2 = pic(CD / c["dir"] / c["poster"], 1400, f"case-{c['id']}")
            if c.get("_tour"):
                shutil.copy(c["_tour"], OUT / "i" / f"tour-{c['id']}.mp4"); lp_ = f"i/tour-{c['id']}.mp4"; PW2, PH2 = 1920, 1080
            else:
                lp_ = arch_loop(c, PW2 / PH2)
            med_ = (f'<video src="{lp_}" poster="{pu_}" width="{PW2}" height="{PH2}" muted loop playsinline preload="none" disablepictureinpicture></video>' if lp_
                    else f'<img src="{pu_}" width="{PW2}" height="{PH2}" alt="{e(cfld(c, "title", lang))}" loading="lazy" decoding="async">')
            arch.append(f'<a class="t cs" data-c="{c["cat"]}{(" " + c["also"]) if c.get("also") else ""}" data-g="case-{c["id"]}" href="{("work/" if pk == "home" else "")}{c["id"]}/"><div class="im">{med_}<span class="pl">{c["_n"]} ↗</span></div><figcaption><b>{e(cfld(c, "title", lang))}</b><span>{e(cfld(c, "type", lang))}{(" · " + ("with " if lang == "en" else "com ") + e(c["client"])) if c.get("client") else ""}</span></figcaption></a>')
    if pk == "home":
        pick, per = [], {}
        for h in focus:
            cl = re.search(r"<figcaption><b>(.*?)</b>", h)
            key = (cl.group(1) if cl else h[:80]) + ("·case" if 'class="t cs"' in h else "")
            if per.get(key, 0) >= 3:
                continue
            per[key] = per.get(key, 0) + 1; pick.append(h)
        grid = "".join(focus)
    else:
        grid = "".join(focus)
    FC = TX[lang]["fcats"]; AC = TX[lang]["acats"]; soon = TX[lang]["soon"]
    def bar(items, pool):
        h = f'<button class="on" data-c="all">{UI["all"]}<sup>{len(pool)}</sup></button>'
        for c, lab in items:
            n = sum(c in cofs(x) for x in pool)
            h += f'<button data-c="{c}">{e(lab)}<sup>{n}</sup></button>' if n else f'<button data-c="{c}" disabled>{e(lab)}<sup>{soon}</sup></button>'
        return h
    filters = bar(FC, focus)
    afl = bar([(c, l) for c, l in AC if any(c in cofs(x) for x in arch)], arch)
    archive = f'<section class="w sec arc" id="archive"><div class="sh"><div><div class="k"><i>+</i>{e(TX[lang]["k_arc"])}</div><h2 class="h2">{e(TX[lang]["h_arc"])}</h2><p class="wsub">{e(TX[lang]["arc_sub"])}</p></div></div><div class="fl">{afl}</div><div class="grid all" data-lim="12" data-shuffle>{"".join(arch)}</div></section>' 
    cats = "".join(f'<div>{"<a href=" + BV + " target=_blank rel=noopener>" if i == 0 else ""}<b>{e(n)}{" ↗" if i == 0 else ""}</b>{"</a>" if i == 0 else ""}<ul>{"".join("<li>" + e(x) + "</li>" for x in subs)}</ul></div>' for i, (n, subs) in enumerate(T["cats"]))
    words = "".join(f'<span class="aw">{e(w)}</span> ' for w in str(T["presentation"]).split())
    exp = "".join(f'<div class="row"><i>{e(d)}</i><b>{e(r)}</b><span>{e(o)}</span></div>' for d, r, o in T["experience"])
    recos = "".join(f'<blockquote><cite><b>{e(r["who"])}</b><span>{e(r.get("role_" + lang) or r["role"])}</span></cite>{"".join("<p>" + e(x.strip()) + "</p>" for x in ("“" + str(r.get("text_" + lang) or r["text"]).strip() + "”").split(chr(10)) if x.strip())}</blockquote>' for r in CV["recommendations"])
    # CV + portfolios are being redone (Vítor Hugo 11/12): "Coming soon" until docs_live: true in config/vitorhugo.yml
    if VHCFG.get("docs_live"):
        dl = "".join(f'<a class="btn" href="files/{f if f.startswith("CV_") else f.replace(".pdf", "_light.pdf")}" target="_blank" rel="noopener">{e(t)} <span>PDF ↓</span></a>' for t, f in zip(T["docs"], DOC_FILES))
    else:
        dl = f'<span class="btn soonb" aria-disabled="true">{"CV e portfólios novos" if lang == "pt" else "New CV and portfolios"} <span>{"Em breve" if lang == "pt" else "Coming soon"}</span></span>'
    lab = T["contact_labels"]
    links = [(lab[0], CV["phone"], TEL), (lab[2], "criativovitorhugo", "https://www.linkedin.com/in/" + CV["linkedin"]),
             (lab[3], "criativovitorhugo", "https://www.behance.net/" + CV["behance"]),
             (lab[4], CV["instagram"], "https://www.instagram.com/" + ig), (lab[5], "boundvisuals.com", BV)]
    contact = "".join(f'<a href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}><span>{l}</span>{e(t)}{("<small>" + e(TX[lang]["phone_note"]) + "</small>") if h.startswith("tel:") else ""}</a>' for l, t, h in links)
    cat_names = [n for n, _ in T["cats"]]
    mq = "".join(f'<span class="{"o" if i % 2 else ""}">{e(n)}</span><i>/</i>' for i, n in enumerate(cat_names * 4))
    mq = mq * 2
    hero_src = PROJ[0]["imgs"][0] if PROJ else M / "portrait.jpg"
    lead = "".join(f'<span class="wd"><span style="--i:{i}">{e(w)}</span></span> ' for i, w in enumerate(str(T["lead"]).split()))
    jsonld = ('{"@context":"https://schema.org","@type":"Person","name":"Vítor Hugo","jobTitle":"3D Artist · AI Image & Video Specialist","url":"%s/vitorhugo/","email":"%s","telephone":"%s","sameAs":["https://www.linkedin.com/in/%s","https://www.behance.net/%s","https://www.instagram.com/%s","%s"]}'
              % (BV, CV["email"], CV["phone"], CV["linkedin"], CV["behance"], ig, BV))
    pic(M / "portrait.webp", None, "portrait")
    page = open("scripts/vitorhugo_template.html", encoding="utf-8").read()
    workurl = ("work/" if lang == "en" else "work/")
    homeurl = ("../" if lang == "en" else "../")
    X = TX[lang]
    if pk == "case":
        page = re.sub(r"<!--H-->.*?<!--/H-->", "", page, flags=re.S).replace('class="grid" id="grid"', 'class="grid all" id="grid"')
        workhead, grid = case_html(case, lang, X, UI), ""
        filters_h, more = "", ""
        about_href, contact_href, top_href, work_href = "../../#about", "#contact", "../../", "../"
    elif pk == "work":
        page = re.sub(r"<!--H-->.*?<!--/H-->", "", page, flags=re.S).replace('class="grid" id="grid"', 'class="grid all" id="grid"')
        filters_h = filters
        workhead = f'<h1 class="wh">{e(UI["work"])}<sup>{len(focus)}</sup></h1><p class="wsub">{e(X["work_sub"])}</p><a class="jmp" href="#archive">{e(X["jump"])}</a>'
        page = page.replace('class="grid all" id="grid"', 'class="grid all" id="grid" data-lim="12" data-shuffle')
        more = "</section>" + archive + "<section hidden>"
        about_href, contact_href, top_href = homeurl + "#about", "#contact", homeurl
        work_href = "#top"
    elif pk == "lab":
        page = re.sub(r"<!--H-->.*?<!--/H-->", "", page, flags=re.S).replace('class="grid" id="grid"', 'class="grid all" id="grid"')
        lt, lcats = lab_tiles(lang)
        filters_h = bar(lcats, lt) if lt else ""
        grid = "".join(lt)
        workhead = f'<h1 class="wh">Lab<sup>{len(lt)}</sup></h1><p class="wsub">{e(X["lab_sub"])}</p>'
        page = page.replace('class="grid all" id="grid"', 'class="grid all lab" id="grid" data-lim="12" data-shuffle')
        more = "" if lt else f'<p class="wsub" style="margin-top:6vh">{e(X["soon"])}…</p>'
        about_href, contact_href, top_href, work_href = "../#about", "#contact", "../", "../work/"
    elif pk == "legal":
        page = re.sub(r"<!--H-->.*?<!--/H-->", "", page, flags=re.S).replace('content="index,follow,max-image-preview:large"', 'content="noindex,nofollow"')
        workhead, grid, filters_h, more = legal_html(lang, X), "", "", ""
        about_href, contact_href, top_href, work_href = "../#about", "#contact", "../", "../work/"
    if pk == "home":
        page = page.replace("<!--H-->", "").replace("<!--/H-->", "").replace('class="grid" id="grid"', f'class="grid" id="grid" data-shuffle data-pick="{SEL}"')
        filters_h = ""
        workhead = f'<div class="sh sec rv" style="padding-top:clamp(22px,4vh,48px)"><div><div class="k"><i>01</i>{e(X["k_sel"])}</div><h2 class="h2">{e(X["h_sel"])}</h2></div><a href="{workurl}">{e(UI["all_work"])} →</a></div>'
        more = f'<div class="more"><a class="btn pri" href="{workurl}">{e(X["see_all"])} →</a></div>'
        hl, _ = lab_tiles(lang, "work/")
        if hl:
            more += ('</section><section class="w sec" id="lab"><div class="sh rv lab-h"><div>'
                     f'<div class="k"><i>02</i>{e(X["lab_k"])}</div><h2 class="wh">Lab<sup>{len(hl)}</sup></h2><p class="wsub">{e(X["lab_sub"])}</p></div>'
                     f'<a class="btn lab-go" href="lab/">{e(X["lab_go"])} →</a></div><div class="grid all lab lab3" data-shuffle data-pick="6">{"".join(hl)}</div>'
                     f'<div class="more"><a class="btn lab-go" href="lab/">{e(X["lab_go"])} →</a></div></section><section hidden>')
        about_href, contact_href, top_href, work_href = "#about", "#contact", "#top", workurl
    what = "".join(f'<article class="card"><span class="n">0{i+1}</span><h3>{e(n)}</h3><p>{e(X["what_d"][i])}</p><div class="chips">{"".join("<span>" + e(x) + "</span>" for x in subs)}</div>{(chr(60) + "a class=go href=" + BV + " target=_blank rel=noopener>" + e(X["bv_go"]) + " ↗</a>") if i == 0 else ""}</article>' for i, (n, subs) in enumerate(T["cats"]))
    feat = ""
    page = page.replace('href="#top" class="sc"', f'href="{top_href}" class="sc"').replace('href="#work"', f'href="{work_href}"').replace('href="#about"', f'href="{about_href}"').replace('href="#contact"', f'href="{contact_href}"')
    tabs = "".join(f'<button role="tab" data-p="{k}"{" class=on" if i == 0 else ""}>{e(l)}</button>' for i, (k, l) in enumerate(X["tabs"]))
    portrait = f'<img class="pt" src="i/portrait.webp" alt="Vítor Hugo" width="1200" height="1200" loading="lazy" decoding="async">'
    nav = {"HOME": base or "./", "WORK_HREF": "#top" if pk == "work" else base + "work/", "LAB_HREF": "#top" if pk == "lab" else base + "lab/",
           "WHAT_HREF": "#what" if pk == "home" else base + "#what", "ABOUT_HREF": "#about" if pk == "home" else base + "#about",
           "ON_WORK": ' class="on"' if pk in ("work", "case") else "", "ON_LAB": ' class="on"' if pk == "lab" else "", "N_WHAT": e(X["what_n"]), "TABS": tabs, "PORTRAIT": portrait}
    rep = {**nav, "LANG": "pt-PT" if lang == "pt" else "en", "TITLE": e(f"{cfld(case, "title", lang)} — Vítor Hugo" if pk == "case" else ("Lab — Vítor Hugo" if pk == "lab" else (X["legal_t"] + " — Vítor Hugo" if pk == "legal" else T["title"]))), "DESC": e(cfld(case, "summary", lang) if pk == "case" else T["description"]), "CANON": f"{BV}/vitorhugo/{'pt/' if lang == 'pt' else ''}{'work/' if pk == 'work' else ''}{'lab/' if pk == 'lab' else ''}{'legal/' if pk == 'legal' else ''}{('work/' + case['id'] + '/') if pk == 'case' else ''}", "BV": BV,
           "OGIMG": f"{BV}/vitorhugo/{pic(hero_src, 1600, 'og', 90, 'jpg')[0]}", "JSONLD": jsonld, "VIEW": UI["view"], "N_DISC": UI["disc"], "N_WORK": UI["work"], "N_ABOUT": e(X["about_n"]),
           "N_CONTACT": UI["contact"], "N_LIGHT": UI["light"], "N_DARK": UI["dark"], "OTHER_HREF": other[1], "OTHER_LANG": other[2], "OTHER": other[0],
           "LEAD": lead, "MQ": "", "WHERE": e(T["where"]), "SCROLL": UI["scroll"], "CATS": cats, "FILTERS": filters_h, "GRID": grid, "WORKHEAD": workhead, "MORE": more,
           "ABOUT_K": e(T["about_k"]), "ABOUT_WORDS": words, "HOW": e(T["how_i_work"]), "EXP_K": e(T["exp_k"]), "EXP": exp, "DOCS_K": e(T["docs_k"]), "DOCS": dl,
           "RECOS_K": e(T["recos_k"].format(n=len(CV["recommendations"]))), "RECOS_H": e(T["recos_h"]), "RECOS": recos, "CONTACT_K": e(T["contact_k"]), "EMAIL": CV["email"], "CONTACT": contact,
           "FOOTER_BV": e(T["footer_bv"]), "CLOSE": UI["close"],
           "ROLE_SHORT": e(X["role_short"]), "AVAIL": e(X["avail"]), "SUB": X["sub"], "SEE": e(X["see"]), "TALK": e(X["talk"]), "FEAT": feat,
           "K_WHAT": e(X["k_what"]), "H_WHAT": e(X["h_what"]), "WHAT": what, "K_TOOLS": e(X["k_tools"]), "TOOLS": marquee(X["tools"]),
           "H_ABOUT": e(X["h_about"]), "ABOUT": "".join(f"<p>{e(x)}</p>" for x in BIO[lang]).replace(" Lab:", f' <a href="{base}lab/">Lab</a>:', 1), "K_RECOS": e(X["k_recos"]), "RECOS_N": e(X["recos_n"].format(n=len(CV["recommendations"]))), "H_DOCS": e(X["h_docs"]), "CONTACT_BIG": T["contact_big"], "CONTACT_SUB": e(T.get("contact_sub", "")), "MORE_L": e(X["more_l"]), "FOOT": footer(lang, base, X, T), "N_CT": "05" if pk == "home" else ""}
    for k, v in rep.items():
        page = page.replace(f"__{k}__", str(v))
    if pk in ("work", "case", "lab", "legal"):
        sub_ = {"work": "work/", "lab": "lab/", "legal": "legal/"}.get(pk) or f"work/{case['id']}/"
        for hl, u in (("en", "vitorhugo/"), ("pt-PT", "vitorhugo/pt/"), ("x-default", "vitorhugo/")):
            page = page.replace(f'hreflang="{hl}" href="{BV}/{u}"', f'hreflang="{hl}" href="{BV}/{u}{sub_}"')
    if pre:
        for a_ in ['src="i/', 'data-img="i/', 'data-full="i/', 'data-poster="i/', 'poster="i/', "url(f/", 'href="f/', 'href="files/']:
            page = page.replace(a_, a_[:-2] + pre + a_[-2:] if a_.endswith("i/") or a_.endswith("f/") else a_)
        page = page.replace('href="files/', f'href="{pre}files/')
    return page


def build(lang, *a, **k):
    html = progressive(_build(lang, *a, **k))
    if lang == "pt":  # Bound Visuals is bilingual too (TranslatePress, /pt/): send Portuguese visitors to its Portuguese pages
        html = re.sub(r'href="https://www\.boundvisuals\.com/(?!vitorhugo|pt/|wp-content)', 'href="https://www.boundvisuals.com/pt/', html)
        html = html.replace('href="https://www.boundvisuals.com"', 'href="https://www.boundvisuals.com/pt/"')
    return html

(OUT / "index.html").write_text(build("en"), encoding="utf-8")
(OUT / "pt" / "index.html").write_text(build("pt"), encoding="utf-8")
_pf = Image.open(M / "portrait.jpg").convert("RGB")
_w = _pf.size[0]; _pf = _pf.crop((int(_w * .2), int(_w * .1), int(_w * .8), int(_w * .7)))
from PIL import ImageDraw
for _n, _s in (("favicon-32.png", 32), ("favicon-192.png", 192), ("apple-touch-icon.png", 180)):
    _im = _pf.resize((_s * 4, _s * 4), Image.LANCZOS)
    if _n != "apple-touch-icon.png":
        _m = Image.new("L", _im.size, 0); ImageDraw.Draw(_m).ellipse((0, 0, _im.size[0] - 1, _im.size[1] - 1), fill=255)
        _im = _im.convert("RGBA"); _im.putalpha(_m)
    _im.resize((_s, _s), Image.LANCZOS).save(OUT / _n)
for _l, _d in (("en", OUT / "work"), ("pt", OUT / "pt" / "work")):
    _d.mkdir(parents=True, exist_ok=True)
    (_d / "index.html").write_text(build(_l, "work"), encoding="utf-8")
    for _c in CASES:
        if (CD / _c["dir"] / _c.get("poster", "x")).exists():
            (_d / _c["id"]).mkdir(parents=True, exist_ok=True)
            (_d / _c["id"] / "index.html").write_text(build(_l, "case", _c), encoding="utf-8")
for _l, _d in (("en", OUT / "lab"), ("pt", OUT / "pt" / "lab")):
    _d.mkdir(parents=True, exist_ok=True)
    (_d / "index.html").write_text(build(_l, "lab"), encoding="utf-8")
for _l, _d in (("en", OUT / "legal"), ("pt", OUT / "pt" / "legal")):
    _d.mkdir(parents=True, exist_ok=True)
    (_d / "index.html").write_text(build(_l, "legal"), encoding="utf-8")
print("site ok (en + pt)", len(list((OUT / "i").iterdir())), "images")

import datetime as _dt
_today = _dt.date.today().isoformat()
_urls = ["", "work/", "lab/", "pt/", "pt/work/", "pt/lab/"] + [f"{l}work/{c['id']}/" for c in CASES for l in ("", "pt/")]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + "".join(
    f'<url><loc>{BV}/vitorhugo/{u}</loc><lastmod>{_today}</lastmod>'
    f'<xhtml:link rel="alternate" hreflang="en" href="{BV}/vitorhugo/{u.replace("pt/", "")}"/>'
    f'<xhtml:link rel="alternate" hreflang="pt-PT" href="{BV}/vitorhugo/pt/{u.replace("pt/", "")}"/></url>' for u in _urls) + "</urlset>\n", encoding="utf-8")
