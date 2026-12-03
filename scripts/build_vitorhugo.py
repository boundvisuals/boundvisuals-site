#!/usr/bin/env python3
"""Vítor Hugo's personal site (boundvisuals.com/vitorhugo) — static, lean, print-white editorial.
Everything 3D Architecture links to boundvisuals.com; this site holds AI, Ads, Design, Video, Lab, CV.
Two languages: EN at /vitorhugo/ and PT at /vitorhugo/pt/ (texts in docs/vitorhugo-pt.yml; missing PT keys fall back to EN).
usage: build_vitorhugo.py <out_dir> <assets_dir>     (deployed by .github/workflows/portfolio.yml)
"""
import sys, pathlib, shutil, html, yaml, glob, os
from PIL import Image

OUT = pathlib.Path(sys.argv[1]); A = pathlib.Path(sys.argv[2])
(OUT / "i").mkdir(parents=True, exist_ok=True); (OUT / "f").mkdir(exist_ok=True); (OUT / "pt").mkdir(exist_ok=True)
M = pathlib.Path("docs/cv-source/media")
CV = yaml.safe_load(open("docs/cv.yml", encoding="utf-8"))
AI = yaml.safe_load(open("docs/ai-portfolio.yml", encoding="utf-8"))
PT = yaml.safe_load(open("docs/vitorhugo-pt.yml", encoding="utf-8")) if os.path.exists("docs/vitorhugo-pt.yml") else {}
reg = yaml.safe_load(open("projects/registry.yml")) or {}
reg = reg.get("projects", reg) if isinstance(reg, dict) else reg
e = lambda s: html.escape(str(s or ""))
BV = "https://www.boundvisuals.com"
TEL = "tel:" + CV["phone"].replace(" ", "")
_cache = {}


def pic(src, w=1600):
    """Whole image (never cropped), resized, progressive JPEG. Returns (url, w, h). Each file is written once."""
    key = (str(src), w)
    if key in _cache:
        return _cache[key]
    src = pathlib.Path(src); name = src.stem[:60] + ".jpg"
    im = Image.open(src).convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / "i" / name, "JPEG", quality=84, optimize=True, progressive=True)
    _cache[key] = (f"i/{name}", im.width, im.height)
    return _cache[key]


def tag(src, alt, w=1600, cls=""):
    u, W, H = pic(src, w)
    return f'<img src="{u}" width="{W}" height="{H}" alt="{e(alt)}" loading="lazy" decoding="async" class="{cls}">'


for f in ["Light", "Medium", "DemiBold", "Bold"]:
    s = A / f"brand/fontes/FONTES/Visby CF/VisbyCF-{f}.woff2"
    if s.exists():
        shutil.copy(s, OUT / "f" / s.name)

EN = {
    "title": "Vítor Hugo — AI Image & Video · 3D Artist · Performance Ads",
    "description": "Vítor Hugo — 3D artist and AI image & video specialist in Portugal. AI characters, products and spaces, performance ads, design and video. 3D architecture at Bound Visuals.",
    "nav": {"work": "Work", "ai": "AI", "about": "About", "contact": "Contact"},
    "where": "Portugal · available worldwide",
    "lead": "I make images and films with 3D, AI and a designer’s eye.",
    "ticker": "AI Image & Video · 3D Architecture · Performance Ads · Design · Video · ComfyUI · Seedance · Kling · Veo · Nano Banana · Unreal · Corona",
    "cats": [["3D", ["Static", "Film"]], ["AI", ["Film", "Advertising", "Animation", "Ads", "Image", "Video", "Audio"]], ["Multimedia", ["Design", "Performance ads design", "Image", "Video", "Web", "App", "Software"]]],
    "work_k": "What I do", "work_h": "One person,<br>five disciplines.",
    "disc": [["AI Image & Video", "Photoreal characters, products and spaces. Lip-sync, motion, consistency across shots. ComfyUI · Seedance · Kling · Veo · Nano Banana."],
             ["3D Architecture", "Photoreal archviz — exteriors, interiors, animation. Lives at my 3D studio, Bound Visuals."],
             ["Performance Ads", "Multi-format ad creative (1:1, 9:16, 16:9), UGC and AI avatars, speed-to-creative, data-guided iteration."],
             ["Design & Video", "Brand, layout, motion, editing and sound. From the idea to the delivered file."],
             ["Lab", "Daily Study — a small 3D + AI piece, three times a week, in public."]],
    "ai_k": "AI Image & Video", "ai_h": "From text, image<br>and 3D to final.",
    "before": "Before", "after": "After", "reference": "Reference", "ai_sections": {},
    "arch_k": "3D Architecture · Bound Visuals", "arch_h": "Architecture lives<br>at my 3D studio.", "arch_btn": "See all 3D work at boundvisuals.com ↗",
    "ads_k": "Performance Ads · Design · Video", "ads_h": "Creative that<br>performs.", "deliver": CV["deliver"],
    "lab_h": "Daily Study.", "lab_p": "A real mini 3D project, three times a week: a near-ready model, my cameras and light, a basic render — then AI and edit. Simple, beautiful, in public.",
    "lab_btn": "Follow on Instagram ↗", "about_k": "About", "about_h": "Hello —<br>I’m Vítor.",
    "presentation": CV["presentation"][0], "how_i_work": CV["how_i_work"], "exp_k": "Experience",
    "experience": [[x["dates"], x["role"], x["org"]] for x in CV["experience"][:6]],
    "docs_k": "CV & portfolios", "docs": ["CV — long", "CV — short", "Portfolio — All", "Portfolio — 3D Architecture", "Portfolio — AI"],
    "recos_k": "Recommendations · {n} on LinkedIn", "recos_h": "What people say.",
    "contact_k": "Contact", "contact_big": "Let’s make<br>something new.",
    "contact_labels": ["Phone", "Email", "LinkedIn", "Behance", "Instagram", "3D studio"],
    "footer_bv": "3D studio → Bound Visuals ↗",
}
DOC_FILES = ["CV_Vitor_Hugo_Long.pdf", "CV_Vitor_Hugo_Short.pdf", "Portfolio_All.pdf", "Portfolio_3D_Architecture_Visualization.pdf", "Portfolio_AI.pdf"]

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
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", reels[0], "-t", "30", "-vf", "scale=720:-2", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "24",
                            "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", str(tmp)], check=False)
        if r.returncode == 0 and tmp.exists():
            tmp.replace(out)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "3", str(poster)], check=False)
        else:
            tmp.unlink(missing_ok=True); print("  reel skipped (bad source):", reels[0])
    return (f"v/{pid}.mp4", f"v/{pid}.jpg") if out.exists() else None


import re as _re
STUDIES = _re.findall(r"^## (#\d{3}) · ([^(\n]+)", open("docs/daily-study-briefings.md", encoding="utf-8").read(), _re.M)[:8] if os.path.exists("docs/daily-study-briefings.md") else []
PROJ = []
for p in reg:
    prev = [x for x in sorted(glob.glob(f"reports/{p['id']}/preview/*.jpg")) if not os.path.basename(x).startswith("2026_-_FINAIS")]
    if not prev:
        continue
    prev.sort(key=lambda x: (CROPORDER.index(pathlib.Path(x).stem) if pathlib.Path(x).stem in CROPORDER else 999, x))
    land = [x for x in prev if Image.open(x).width / Image.open(x).height > 1.2]
    if land:
        prev.remove(land[0]); prev.insert(0, land[0])
    PROJ.append({"id": p["id"], "title": p.get("title", p["id"]), "client": p.get("client"), "year": p.get("year"),
                 "imgs": [best_src(x, p["id"]) for x in prev], "reel": None})

archi_src = []
for p in reg:
    prev = [x for x in sorted(glob.glob(f"reports/{p['id']}/preview/*.jpg")) if not os.path.basename(x).startswith("2026_-_FINAIS")]
    land = [x for x in prev if Image.open(x).width / Image.open(x).height > 1.2]
    if land:
        archi_src.append((land[0], p.get("title", p["id"])))


def build(lang):
    T = dict(EN)
    if lang == "pt":
        T.update({k: v for k, v in PT.items() if v})
    pre = "../" if lang == "pt" else ""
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
    recos = "".join(f'<blockquote>{"".join("<p>" + e(x.strip()) + "</p>" for x in ("“" + str(r["text"]).strip() + "”").split(chr(10)) if x.strip())}<cite><b>{e(r["who"])}</b> {e(r["role"])}</cite></blockquote>' for r in CV["recommendations"])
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
    portrait = tag(M / "portrait.jpg", "Vítor Hugo", 600, "portrait")
    hrefs = ["#projects", BV, "#ads", "#ads", "#lab"]
    dhtml = "".join(f'<a class="disc" href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}><span class="n">0{i+1}</span><b>{e(t)}{" ↗" if h.startswith("http") else ""}</b><p>{e(d)}</p></a>'
                    for i, ((t, d), h) in enumerate(zip(T["disc"], hrefs)))
    ads_list = "".join(f"<li>{e(x)}</li>" for x in T["deliver"])
    N = T["nav"]
    ig = CV["instagram"].lstrip("@")
    other = ("PT", "pt/", "pt-PT") if lang == "en" else ("EN", "../", "en")
    tick = (T["ticker"] + " · &nbsp;") * 2
    cats = "".join(
        f'<div class="cat"><a class="ct" href="{h}"{" target=_blank rel=noopener" if h.startswith("http") else ""}>{e(n)}{" ↗" if h.startswith("http") else ""}</a><ul>{"".join("<li>" + e(x) + "</li>" for x in subs)}</ul></div>'
        for (n, subs), h in zip(T["cats"], ["#work", "#work", "#about"][:0] or [BV, "#work", "#contact"]))
    projs2 = []
    for P in PROJ:
        meta = " · ".join(x for x in [str(P["client"] or ""), str(P["year"] or "")] if x)
        strip = "".join(tag(x, P["title"], 2400) for x in P["imgs"])
        projs2.append(f'<article class="proj"><p class="cap"><b>{e(P["title"])}</b> <span>{e(meta)}</span></p><div class="strip">{strip}</div></article>')
    page = f'''<!doctype html><html lang="{"pt-PT" if lang == "pt" else "en"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(T["title"])}</title>
<meta name="description" content="{e(T["description"])}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{BV}/vitorhugo/{"pt/" if lang == "pt" else ""}">
<link rel="alternate" hreflang="en" href="{BV}/vitorhugo/"><link rel="alternate" hreflang="pt-PT" href="{BV}/vitorhugo/pt/"><link rel="alternate" hreflang="x-default" href="{BV}/vitorhugo/">
<meta property="og:title" content="{e(T["title"])}"><meta property="og:image" content="{BV}/vitorhugo/{pic(hero_src, 2800)[0]}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"Vítor Hugo","jobTitle":"3D Artist · AI Image & Video Specialist","url":"{BV}/vitorhugo/","email":"{CV["email"]}","telephone":"{CV["phone"]}","sameAs":["https://www.linkedin.com/in/{CV["linkedin"]}","https://www.behance.net/{CV["behance"]}","https://www.instagram.com/{ig}","{BV}"]}}</script>
<style>
@font-face{{font-family:V;src:url(f/VisbyCF-Light.woff2) format("woff2");font-weight:300;font-display:swap}}
@font-face{{font-family:V;src:url(f/VisbyCF-Medium.woff2) format("woff2");font-weight:500;font-display:swap}}
@font-face{{font-family:V;src:url(f/VisbyCF-DemiBold.woff2) format("woff2");font-weight:600;font-display:swap}}
:root{{--ink:#0b0c0c;--mute:#9a968d;--line:#e7e5e0;--g:max(22px,5vw)}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:#fff;color:var(--ink);font:300 16px/1.65 V,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}img{{display:block;max-width:100%;height:auto}}
.w{{padding-inline:var(--g);max-width:1400px;margin:0 auto}}
header .w{{display:flex;justify-content:space-between;align-items:center;padding-block:28px;font-size:14px}}
header b{{font-weight:600}}nav{{display:flex;gap:28px}}nav a{{color:var(--mute);transition:color .2s}}nav a:hover{{color:var(--ink)}}
.intro{{padding-block:16vh 12vh}}.lead{{font-weight:300;font-size:clamp(28px,4.2vw,60px);line-height:1.12;letter-spacing:-.025em;max-width:26ch;margin:0 0 7vh}}
.small{{font-size:13px;color:var(--mute)}}
.cats{{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}}@media(max-width:760px){{.cats{{grid-template-columns:1fr;gap:34px}}}}
.ct{{font-weight:500;font-size:15px;display:inline-block;margin-bottom:10px}}.cat ul{{list-style:none;margin:0;padding:0;color:var(--mute);font-size:14px;line-height:1.9}}
.proj{{margin-top:12vh}}.cap{{margin:0 0 14px;font-size:14px}}.cap b{{font-weight:500}}.cap span{{color:var(--mute);margin-left:12px}}
.strip{{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x proximity;padding-bottom:8px;scrollbar-width:none}}.strip::-webkit-scrollbar{{display:none}}
.strip img{{height:min(78vh,820px);width:auto;max-width:none;flex:none;scroll-snap-align:start}}@media(max-width:760px){{.strip img{{height:56vh}}}}
section{{padding-top:20vh}}.k{{font-size:12px;color:var(--mute);margin-bottom:26px;letter-spacing:.12em;text-transform:uppercase}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:6vw}}@media(max-width:860px){{.cols{{grid-template-columns:1fr}}}}
p{{margin:0 0 1.1em;max-width:58ch}}.row{{display:grid;grid-template-columns:150px 1fr;gap:2px 20px;padding:10px 0}}.row i{{font-style:normal;color:var(--mute);font-size:13px;grid-row:span 2}}.row span{{color:var(--mute);font-size:14px}}
.l a{{display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid var(--line);transition:color .2s}}.l a:hover{{color:var(--mute)}}.l a span{{color:var(--mute)}}
.q{{display:flex;gap:40px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px;scrollbar-width:none}}.q::-webkit-scrollbar{{display:none}}
blockquote{{flex:0 0 min(400px,82vw);margin:0;scroll-snap-align:start;font-size:15px}}blockquote p{{margin:0 0 12px}}cite{{font-style:normal;font-size:13px;color:var(--mute)}}cite b{{display:block;font-weight:500;color:var(--ink)}}
.mail{{font-weight:300;font-size:clamp(26px,4vw,56px);letter-spacing:-.025em;line-height:1.1;display:inline-block;margin-bottom:5vh;border-bottom:1px solid var(--ink)}}
footer .w{{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;padding-block:18vh 36px;font-size:13px;color:var(--mute)}}footer a:hover{{color:var(--ink)}}
.portrait{{width:96px;filter:grayscale(1);margin-bottom:26px}}</style></head><body>
<header><div class="w"><b>Vítor Hugo</b><nav><a href="#work">{N["work"]}</a><a href="#about">{N["about"]}</a><a href="#contact">{N["contact"]}</a><a href="{other[1]}" hreflang="{other[2]}" lang="{other[2]}">{other[0]}</a></nav></div></header>
<main>
<div class="w intro"><p class="lead">{e(T["lead"])}</p><div class="cats">{cats}</div></div>
<div class="w" id="work">{"".join(projs2)}</div>
<section class="w" id="about"><div class="cols"><div>{portrait}<div class="k">{e(T["about_k"])}</div><p>{e(T["presentation"])}</p><p>{e(T["how_i_work"])}</p></div><div><div class="k">{e(T["exp_k"])}</div>{"".join(f'<div class="row"><i>{e(d)}</i><b style="font-weight:500">{e(r)}</b><span>{e(o)}</span></div>' for d, r, o in T["experience"])}<div class="k" style="margin-top:8vh">{e(T["docs_k"])}</div><div class="l">{"".join(f'<a href="files/{f}" target="_blank" rel="noopener">{e(t)} <span>PDF</span></a>' for t, f in zip(T["docs"], DOC_FILES))}</div></div></div></section>
<section class="w"><div class="k">{e(T["recos_k"].format(n=len(CV["recommendations"])))}</div><div class="q">{recos}</div></section>
<section class="w" id="contact"><div class="k">{e(T["contact_k"])}</div><a class="mail" href="mailto:{CV["email"]}">{e(CV["email"])}</a><div class="l">{contact_l}</div></section>
</main>
<footer><div class="w"><span>© 2026 Vítor Hugo</span><a href="{BV}" target="_blank" rel="noopener">{e(T["footer_bv"])}</a></div></footer>
</body></html>'''
    if pre:
        page = page.replace('src="i/', f'src="{pre}i/').replace('url(f/', f'url({pre}f/').replace('href="files/', f'href="{pre}files/')
    return page


(OUT / "index.html").write_text(build("en"), encoding="utf-8")
(OUT / "pt" / "index.html").write_text(build("pt"), encoding="utf-8")
print("site ok (en + pt)", len(list((OUT / "i").iterdir())), "images")
