#!/usr/bin/env python3
"""Vítor's CV + portfolio PDFs (design 2026-12: Inter, white, editorial, images never cropped).

usage: build_portfolio.py <out_dir> <assets_dir>
CV (A4 portrait, flowing): CV_Vitor_Hugo_Long.pdf · CV_Vitor_Hugo_Short.pdf · cover letters from docs/profile.yml
Portfolios (A4 landscape): Portfolio_All.pdf · Portfolio_3D.pdf · Portfolio_AI.pdf · Portfolio_Multimedia.pdf · Portfolio_Design.pdf
Sources: docs/cv.yml (CV), projects/registry.yml + reports/<p>/preview (3D, originals from hires/<p>), docs/projects-archive.yml,
docs/cases.yml + cases/<name>/ (AI case studies), docs/cv-source/media/mm/catalog.json (multimedia + design).
Env: HIRES_DIR, PDF_MAXPX, PDF_JPGQ, PDF_SUFFIX, CASES_DIR (default cases), CHROME_PATH (local tests), ONLY (comma list of outputs).
"""
import sys, os, glob, html, json, pathlib, re, hashlib, yaml
from PIL import Image

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
A = pathlib.Path(sys.argv[2])
M = pathlib.Path("docs/cv-source/media")
MM = M / "mm"
FONTS = {w: pathlib.Path(f"scripts/fonts/inter-latin-{w}-normal.woff2").resolve() for w in (400, 500, 600, 700)}
CV = yaml.safe_load(open("docs/cv.yml", encoding="utf-8"))
ARCH = yaml.safe_load(open("docs/projects-archive.yml", encoding="utf-8")) or []
CASES = (yaml.safe_load(open("docs/cases.yml", encoding="utf-8")) or {}).get("cases", []) if os.path.exists("docs/cases.yml") else []
CASES_DIR = pathlib.Path(os.environ.get("CASES_DIR", "docs/cases"))
CAT = json.load(open(MM / "catalog.json", encoding="utf-8")) if (MM / "catalog.json").exists() else []
HIDE = set((yaml.safe_load(open("config/vitorhugo.yml")) or {}).get("hide", [])) if os.path.exists("config/vitorhugo.yml") else set()
reg = yaml.safe_load(open("projects/registry.yml")) or {}
reg = reg.get("projects", reg) if isinstance(reg, dict) else reg
crops = list((yaml.safe_load(open("config/crops.yml")) or {}).get("crops", {}))
e = lambda s: html.escape(str(s or ""))
YEAR = "2026"

Image.MAX_IMAGE_PIXELS = None
HIRES = pathlib.Path(os.environ.get("HIRES_DIR", "hires"))
QMAX = int(os.environ.get("PDF_MAXPX", "3600"))
SUFFIX = os.environ.get("PDF_SUFFIX", "")
QJPG = int(os.environ.get("PDF_JPGQ", "95"))
ONLY = set(x for x in os.environ.get("ONLY", "").split(",") if x)


# ------------------------------------------------------------------ images
def _stem(rel):
    return "_".join(pathlib.Path(rel).with_suffix("").parts).replace(" ", "_")


_ORIG = {}


def original(p):
    """Full-resolution source of a 3D preview (MEGA finals in hires/<project>/); everything else is used as is."""
    p = pathlib.Path(p)
    if p in _ORIG:
        return _ORIG[p]
    best = p
    parts = p.parts
    if "reports" in parts and "preview" in parts:
        root = HIRES / parts[parts.index("reports") + 1]
        if root.exists():
            for f in root.rglob("*"):
                if f.is_file() and _stem(f.relative_to(root)) == p.stem:
                    best = f; break
    _ORIG[p] = best
    return best


_RATIO = {}


def ratio(p):
    if p not in _RATIO:
        w, h = Image.open(p).size
        _RATIO[p] = w / h
    return _RATIO[p]


def img(p, maxw=None):
    """Image as a sized JPEG next to the HTML (file URL). Never cropped."""
    src = original(p)
    lim = QMAX if maxw is None else min(QMAX, max(int(maxw), 1200))
    d = OUT / "_img"; d.mkdir(exist_ok=True)
    fn = d / (hashlib.sha1(f"{src}|{lim}|{QJPG}".encode()).hexdigest()[:16] + ".jpg")
    if not fn.exists():
        im = Image.open(src)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1]); im = bg
        im = im.convert("RGB")
        if max(im.size) > lim:
            s = lim / max(im.size); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im.save(fn, "JPEG", quality=QJPG, subsampling=0, optimize=True)
    return fn.resolve().as_uri()


# ------------------------------------------------------------------ shared bits
TEL = "tel:" + CV["phone"].replace(" ", "")
SITE = "https://www.boundvisuals.com/vitorhugo/"
LINKS = [("Email", CV["email"], "mailto:" + CV["email"]), ("Phone", CV["phone"], TEL),
         ("Portfolio", "boundvisuals.com/vitorhugo", SITE), ("3D brand", "boundvisuals.com", "https://www.boundvisuals.com/"),
         ("LinkedIn", "linkedin.com/in/" + CV["linkedin"], "https://www.linkedin.com/in/" + CV["linkedin"]),
         ("Behance", "behance.net/" + CV["behance"], "https://www.behance.net/" + CV["behance"]),
         ("Instagram", CV["instagram"], "https://www.instagram.com/" + CV["instagram"].lstrip("@"))]
a_ = lambda t, h: f'<a href="{e(h)}">{e(t)}</a>'
TOOLS = [("3D", "3ds Max · Chaos Corona · Unreal Engine · Blender · Bridge · Fab"),
         ("AI image", "Nano Banana · GPT Image · Seedream · Flux · Midjourney · Qwen Image · Ideogram · Krea · Higgsfield · Magnific · Topaz · ComfyUI · Flora AI"),
         ("AI video & audio", "Seedance · Kling · Veo · Sora · Wan · LTX · MiniMax · Runway · Higgsfield · Arcads · ElevenLabs · Suno"),
         ("Design & edit", "Photoshop · Illustrator · InDesign · Premiere Pro · After Effects · Lightroom · Media Encoder · Figma"),
         ("Ads, web & assistants", "Meta Ads · Google Ads · LinkedIn Ads · WordPress · HTML · CSS · JS · Claude · ChatGPT · Gemini")]
DISC = [("3D", "3D for still and moving images, with maximum attention to detail and an experience built on emotion. Published under my 3D brand, Bound Visuals."),
        ("AI", "Image, video and audio made with AI. Always directed and art-directed, never generic. No AI slop."),
        ("Multimedia", "Image, video, design, performance design, ads, web, apps and software. Often hybrid work, built faster with AI, for brands that need to sell and perform.")]
SELECT = []   # filled later: best images for the CV strip


# ------------------------------------------------------------------ CV (A4 portrait, flowing)
def chip_links(n):
    return "".join(f'<a href="{e(h)}"><i>{e(l)}</i>{e(t)}</a>' for l, t, h in LINKS[:n])


def cv_doc(short):
    head = (f'<header class="cvh"><div class="cvh-l"><div class="k">Curriculum Vitae · {YEAR}</div><h1>{e(CV["short_name"])}</h1>'
            f'<p class="ti">{e(CV["title"])}</p><p class="loc">{e(CV["location"])} · open to remote and relocation</p></div>'
            f'<img class="ph" src="{img(M / "portrait.jpg", 900)}" alt=""></header><div class="cvl">{chip_links(7)}</div>')
    strip = ""
    if SELECT:
        strip = '<div class="strip">' + "".join(f'<a href="{e(u)}"><img src="{img(sx, 900)}" alt=""></a>' for sx, u in SELECT[:5]) + f'</div><p class="stc">Selected work · every image opens the project · full portfolio at {a_("boundvisuals.com/vitorhugo", SITE)}</p>'
    pres = CV["presentation"][:2] if short else CV["presentation"]
    prof = f'<section><h2><i>01</i>Profile</h2>{"".join(f"<p>{e(x)}</p>" for x in pres)}</section>'
    deliver = "" if short else f'<section><h2><i>02</i>What I deliver</h2><ul class="dl">{"".join(f"<li>{e(x)}</li>" for x in CV["deliver"])}</ul></section>'
    items = CV["experience"]
    jobs = ""
    tech = [x for x in items if "tech" in x.get("tags", [])]
    for x in items:
        if short and x in tech:
            continue
        bl = x["bullets"][:3] if short else x["bullets"]
        jobs += (f'<div class="job"><div class="jd">{e(x["dates"])}<span>{e(x["place"])}</span></div><div class="jx"><b>{e(x["role"])}</b>'
                 f'<div class="org">{e(x["org"])}</div><ul>{"".join(f"<li>{e(b)}</li>" for b in bl)}</ul></div></div>')
    if short and tech:
        jobs += (f'<div class="job"><div class="jd">2011 – 2017<span>Portugal · On-site</span></div><div class="jx"><b>HVAC Technician</b>'
                 f'<div class="org">Climafiel and freelance</div><ul><li>Installation, maintenance and repair of air conditioning, ventilation and heating systems: the technical rigour and on-site discipline I still work with.</li></ul></div></div>')
    n = "02" if short else "03"
    exp = f'<section><h2><i>{n}</i>Experience</h2><div class="tline">{jobs}</div></section>'
    tools = "".join(f'<div class="tl"><b>{e(k)}</b><div class="chs">{"".join("<span>" + e(t.strip()) + "</span>" for t in v.split("·"))}</div></div>' for k, v in TOOLS)
    n2 = "03" if short else "04"
    skills = f'<section class="nb"><h2><i>{n2}</i>Tools</h2><div class="tls">{tools}</div></section>'
    edu = "".join(f'<div class="ed"><b>{e(x["course"])}</b><span>{e(x["school"])} · {e(x["dates"])} · {e(x["grade"])}</span></div>' for x in CV["education"])
    lang = "".join(f"<li>{e(x)}</li>" for x in CV["languages"])
    two = f'<section class="two nb"><div><h2>Education</h2>{edu}</div><div><h2>Languages</h2><ul class="lg">{lang}</ul><h2 class="mt">Mobility</h2><p>{e(CV["mobility"])}</p></div></section>'
    body = head + strip + prof + deliver + exp + skills + two
    if not short:
        if CV.get("skills"):
            sk = "".join(f'<div class="tl"><b>{e(k)}</b><p>{e(v)}</p></div>' for k, v in CV["skills"].items())
            body += f'<section><h2><i>05</i>Skills</h2><div class="tls">{sk}</div></section>'
        ce = "".join(f'<div class="ce"><b>{e(c["name"])}</b><span>{e(c["by"])} · {e(c["date"])}</span></div>' for c in CV["certifications"])
        pj = "".join(f'<div class="ed"><b>{e(p["name"])}</b><span>{e(p["dates"])} · {e(p["what"])}</span></div>' for p in CV["projects"])
        body += f'<section><h2><i>06</i>Courses & certifications</h2><div class="ces">{ce}</div></section><section class="nb"><h2><i>07</i>Projects & organisations</h2>{pj}</section>'
        rc = "".join(f'<div class="rc">{"".join(f"<p>{e(t)}</p>" for t in str(r["text"]).split(chr(10) + chr(10)))}<b>{e(r["who"])}</b><span>{e(r["role"])}</span></div>'
                     for r in CV["recommendations"])
        body += f'<section class="rcs-s"><h2><i>08</i>Recommendations · {len(CV["recommendations"])} on LinkedIn, full text</h2><div class="rcs">{rc}</div></section>'
    else:
        sel = "".join(f'<li>{a_(p.get("title", p["id"]), p["bv_url"])} · {e(p.get("client") or "")} {e(p.get("year") or "")}</li>' for p in reg if p.get("bv_url"))
        cs = "".join(f'<li>{a_(c["title"], SITE + "work/" + c["id"] + "/")} · {e(c.get("type", ""))}</li>' for c in CASES)
        if sel or cs:
            body += f'<section class="nb"><h2><i>04</i>Selected projects</h2><ul class="sel">{cs}{sel}</ul></section>'
        body += (f'<section class="nb"><h2>Portfolio & recommendations</h2><p>Selected work, process, documentation and {len(CV["recommendations"])} full LinkedIn recommendations: '
                 f'{a_("boundvisuals.com/vitorhugo", SITE)}. 3D work: {a_("boundvisuals.com", "https://www.boundvisuals.com/")}.</p></section>')
    return f'<main class="cv">{body}</main>'


# ------------------------------------------------------------------ portfolio pages (A4 landscape, fixed)
W_MM, H_MM = 297, 210
PAD = 14
CW, CH = W_MM - 2 * PAD, H_MM - 2 * PAD - 8   # content box


def P(cls, body, sid="", foot=True):
    ida = f' id="{sid}"' if sid else ""
    ft = f'<div class="ft"><a href="{SITE}">Vítor Hugo</a><span class="pn"></span></div>' if foot else ""
    return f'<section class="pg {cls}"{ida}>{body}{ft}</section>'


def rows(items, width=CW, target=62.0, gap=4.0, cap=False, maxh=None):
    """Justified rows (Flickr style): every image whole, same height per row, rows fill the width."""
    out, cur = [], []
    for it in items:
        cur.append(it)
        r = sum(ratio(x["src"]) for x in cur)
        if r * target + gap * (len(cur) - 1) >= width:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    res = []
    for k, row in enumerate(out):
        r = sum(ratio(x["src"]) for x in row)
        h = (width - gap * (len(row) - 1)) / r
        last = k == len(out) - 1 and len(out) > 1
        if last and h > target * 1.25:
            h = target
        if maxh and h > maxh:
            h = maxh
        res.append((h, row))
    return res


def pack(rws, avail=CH - 2, gap=4.0, capH=0.0):
    pages, cur, used = [], [], 0.0
    for h, row in rws:
        need = h + capH + (gap if cur else 0)
        if cur and used + need > avail:
            pages.append(cur); cur, used = [], 0.0; need = h + capH
        cur.append((h, row)); used += need
    if cur:
        pages.append(cur)
    if len(pages) > 1:
        lastH = sum(h + capH for h, _ in pages[-1]) + gap * (len(pages[-1]) - 1)
        if lastH < avail * 0.4:
            merged = pages[-2] + pages[-1]
            tot = sum(h + capH for h, _ in merged) + gap * (len(merged) - 1)
            f = (avail - capH * len(merged) - gap * (len(merged) - 1)) / sum(h for h, _ in merged)
            if f >= 0.62:
                pages[-2:] = [[(h * min(f, 1.0), r) for h, r in merged]]
    return pages


def row_html(h, row, gap=4.0, caps=False):
    cells = ""
    for x in row:
        w = h * ratio(x["src"])
        im = f'<img src="{img(x["src"], w * 14)}" style="width:{w:.2f}mm;height:{h:.2f}mm" alt="">'
        if x.get("url"):
            im = f'<a href="{e(x["url"])}">{im}<i class="lk">↗</i></a>'
        cap = f'<figcaption>{e(x.get("cap", ""))}</figcaption>' if caps else ""
        cells += f'<figure style="width:{w:.2f}mm">{im}{cap}</figure>'
    return f'<div class="row" style="gap:{gap}mm">{cells}</div>'


def gallery(head, items, caps=False, target=62.0):
    capH = 5.0 if caps else 0.0
    out = []
    pages = pack(rows(items, target=target, maxh=CH - 12 - capH), avail=CH - 10, capH=capH)
    for g in pages:
        out.append(P("gal", f'<div class="top">{head}</div><div class="rows">{"".join(row_html(h, r, caps=caps) for h, r in g)}</div>'))
    return out


def full(src, cap="", url=None):
    """One image per page on black, whole (never cropped), as large as the page allows."""
    im = f'<img src="{img(src, 3600)}" alt="">'
    if url:
        im = f'<a href="{e(url)}">{im}</a>'
    return P("full", f'<div class="fim">{im}</div><div class="fcap">{cap}</div>')


def pair(a, b, cap=""):
    return P("full two", f'<div class="fim2"><img src="{img(a, 2400)}" alt=""><img src="{img(b, 2400)}" alt=""></div><div class="fcap">{cap}</div>')


def showcase(images, cap, url=None):
    """Landscape → one per page; two portraits share a page."""
    out, wait = [], None
    for x in images:
        if ratio(x) >= 1.0:
            out.append(full(x, cap, url))
        elif wait is None:
            wait = x
        else:
            out.append(pair(wait, x, cap)); wait = None
    if wait is not None:
        out.append(full(wait, cap, url))
    return out


def cover(kind, hero, lead):
    con = " ".join(f'<span>{a_(t, h)}</span>' for l, t, h in LINKS[:4])
    im = f'<div class="cim"><img src="{img(hero, 3000)}" alt=""></div>' if hero else ""
    return (f'<section class="pg cover" id="top"><div class="cl"><div class="k">Portfolio · {e(kind)} · {YEAR}</div><h1>Vítor<br>Hugo</h1>'
            f'<p class="ti">{e(lead)}</p><div class="con">{con}</div></div>{im}</section>')


def index_page(entries):
    li = "".join(f'<li><a href="#{sid}"><i>{k + 1:02d}</i>{e(t)}</a><span>@@{sid}@@</span></li>' for k, (t, sid) in enumerate(entries))
    return P("idx", f'<div class="k">Contents</div><ol>{li}</ol>')


def about_page():
    pres = "".join(f"<p>{e(x)}</p>" for x in CV["presentation"][:3])
    disc = "".join(f'<div class="dc"><b>{e(t)}</b><p>{e(d)}</p></div>' for t, d in DISC)
    return P("about", f'<div class="ab-l"><img src="{img(M / "portrait.jpg", 1400)}" alt=""></div>'
                      f'<div class="ab-r"><div class="k">About</div><h2>{e(CV.get("headline", ""))}</h2>{pres}<div class="dcs">{disc}</div></div>', sid="about")


def cv_page():
    items = CV["experience"]
    jobs = "".join(f'<div class="jb"><span>{e(x["dates"])}</span><b>{e(x["role"])}</b><em>{e(x["org"])}</em></div>' for x in items)
    tools = "".join(f'<div class="tl"><b>{e(k)}</b><p>{e(v)}</p></div>' for k, v in TOOLS)
    edu = "".join(f'<div class="jb"><span>{e(x["dates"])}</span><b>{e(x["course"])}</b><em>{e(x["school"])}</em></div>' for x in CV["education"])
    lang = " · ".join(e(x) for x in CV["languages"])
    return P("cvp", f'<div class="c1"><div class="k">Experience</div>{jobs}<div class="k mt">Education</div>{edu}</div>'
                    f'<div class="c2"><div class="k">Tools</div>{tools}<div class="k mt">Languages</div><p class="sm">{lang}</p>'
                    f'<p class="sm">Full CV: {a_("boundvisuals.com/vitorhugo", SITE)}</p></div>', sid="cv")


def reco_pages():
    """ALL recommendations, full text, 3 columns; paginated by length so nothing overflows."""
    cards = []
    for r in CV["recommendations"]:
        t = "".join(f"<p>{e(x)}</p>" for x in str(r["text"]).split("\n\n"))
        cards.append((len(r["text"]) + 300, f'<div class="rc">{t}<b>{e(r["who"])}</b><span>{e(r["role"])}</span></div>'))
    import math
    tot = sum(x for x, _ in cards); n = max(1, math.ceil(tot / 5200)); per = tot / n
    pages, cur, acc = [[]], 0, 0
    for sz, c in cards:
        if pages[-1] and acc + sz / 2 > per * len(pages) and len(pages) < n:
            pages.append([])
        pages[-1].append(c); acc += sz
    out = []
    for i, g in enumerate(pages):
        h = f'<div class="k">Recommendations · {len(CV["recommendations"])} on LinkedIn</div><h2>What people I worked with say.</h2>' if i == 0 else '<div class="k">Recommendations (cont.)</div>'
        out.append(P("reco", f'{h}<div class="rcs">{"".join(g)}</div>', sid="recommendations" if i == 0 else ""))
    return out


def divider(num, title, lead, sid, hero=None):
    im = f'<div class="dim"><img src="{img(hero, 2600)}" alt=""></div>' if hero else ""
    return P("div", f'<div class="dl"><div class="num">{e(num)}</div><h1>{e(title)}</h1><p>{e(lead)}</p></div>{im}', sid=sid)


def project_pages(title, facts, text, images, sid="", url=None):
    first = max(images, key=lambda x: ratio(x)) if images and ratio(images[0]) < 1.2 else images[0]
    fx = "".join(f'<div><span>{e(k)}</span>{v}</div>' for k, v in facts)
    link = f'<p class="go">{a_("Watch / see the full project ↗" if "/work/" in (url or "") else "See the full project ↗", url)}</p>' if url else ""
    head = (f'<div class="pm"><div class="k">Project</div><h2>{e(title)}</h2><div class="fx">{fx}</div><p>{e(text)}</p>{link}</div>'
            f'<div class="pi"><img src="{img(first, 3200)}" alt=""></div>')
    rest = [x for x in images if x != first]
    cap = f'<b>{e(title)}</b>' + (f' · {a_("see the project ↗", url)}' if url else "")
    return [P("proj", head, sid=sid)] + showcase(rest, cap, url)


# ------------------------------------------------------------------ sections
def three_d():
    pages = []
    for p in reg:
        prev = [x for x in sorted(glob.glob(f"reports/{p['id']}/preview/*.jpg")) if not os.path.basename(x).startswith("2026_-_FINAIS")]
        if not prev:
            continue
        prev.sort(key=lambda x: (crops.index(os.path.basename(x)[:-4]) if os.path.basename(x)[:-4] in crops else 999, x))
        ext = sum(1 for x in prev if ratio(x) >= 1.15)
        kinds = "exteriors & interiors" if 0 < ext < len(prev) else ("exteriors" if ext else "interiors")
        facts = [("Client", e(p.get("client") or "—")), ("Year", e(p.get("year", YEAR))), ("Images", f"{len(prev)} · {kinds}"),
                 ("Role", "Modelling, lighting, render, AI finishing, post"), ("Tools", "3ds Max · Corona · ComfyUI · Nano Banana · SeedVR2")]
        pages += project_pages(p.get("title", p["id"]), facts, "Built in 3D, then finished with AI while keeping every angle of the project coherent: same architecture, materials, vegetation and light in every image.",
                               prev[:10], url=p.get("bv_url"))
    for a in ARCH:
        ims = [M / x for x in a["images"]]
        facts = [("Client", e(a.get("client") or "—")), ("Year", e(a.get("year"))), ("Images", str(len(ims))), ("Role", "Modelling, lighting, render, post")]
        pages += project_pages(a["title"], facts, "Architectural visualisation produced in 3ds Max and Corona.", ims)
    if not pages:
        return []
    heroes = []
    for p in reg:
        prev = sorted(glob.glob(f"reports/{p['id']}/preview/*.jpg"))
        prev = [x for x in prev if ratio(x) > 1.3]
        if prev:
            prev.sort(key=lambda x: crops.index(os.path.basename(x)[:-4]) if os.path.basename(x)[:-4] in crops else 999); heroes.append(prev[0])
    hero = heroes[1] if len(heroes) > 1 else (heroes[0] if heroes else None)
    COVER_HERO["3d"] = heroes[0] if heroes else None
    return [("3D · Architecture & product", "s-3d", divider("01", "3D", "Architecture and product visualisation. Photoreal exteriors and interiors built in 3ds Max and Corona, finished with AI, coherent across every angle.", "s-3d", hero))] + [(None, None, x) for x in pages]


def case_files(c, key):
    base = CASES_DIR / c["dir"]
    out = []
    for pat in c.get(key, []):
        out += sorted(x for x in base.glob(pat) if x.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    return out


def case_docs_pages(c):
    base = CASES_DIR / c["dir"]; out = []
    for D in c.get("docs", []):
        pages = sorted((base / (str(pathlib.Path(D[1]).with_suffix("")) + "-pages")).glob("*.jpg"))
        if pages:
            url = f"{SITE}files/cases/{c['id']}-{pathlib.Path(D[1]).stem}.pdf"
            out += gallery(f'<b>{e(c["title"])}</b> · documentation · {e(D[0])} · {a_("open the PDF ↗", url)}', [{"src": x, "url": url} for x in pages[:12]], target=82)
    return out


def ai(cats=("aivid", "aiimg", "anim")):
    pages = []
    for c in [c for c in CASES if c.get("cat", "aivid") in cats]:
        fin, proc = case_files(c, "finals"), case_files(c, "process")
        if not fin:
            continue
        facts = [("For", e(c.get("client", "—"))), ("Year", e(c.get("year", YEAR))), ("Type", e(c.get("type", "AI"))), ("Tools", e(c.get("tools", "")))]
        pages += project_pages(c["title"], facts, c.get("summary", "") + (" " + c["note"] if c.get("note") else ""), fin, url=f"{SITE}work/{c['id']}/")
        if c.get("brief") or c.get("approach"):
            txt = "".join(f'<div class="cs"><div class="k">{e(k)}</div><p>{e(c[k.lower()])}</p></div>' for k in ("Brief", "Approach", "Result") if c.get(k.lower()))
            pages.append(P("case", f'<div class="k">Case study · {e(c["title"])}</div><h2>How I made it.</h2><div class="css">{txt}</div>'))
        if proc:
            pages += gallery(f'<b>{e(c["title"])}</b> · process', [{"src": x, "cap": re.sub(r"^\d+_", "", x.stem).replace("-", " ").capitalize()} for x in proc], caps=True, target=56)
        pages += case_docs_pages(c)
    if not pages:
        return []
    if "app" in cats:
        return [(None, None, x) for x in pages]
    cf = case_files(CASES[0], "finals") if CASES else []
    hero = cf[1] if len(cf) > 1 else (cf[0] if cf else None)
    return [("AI · Image & video", "s-ai", divider("02", "AI", "Image, video and film made with AI, from brief to final. Art-directed, documented, and built on real craft.", "s-ai", hero))] + [(None, None, x) for x in pages]


def mm_items(cats):
    out = []
    for x in CAT:
        if x["cat"] in cats and x["file"] not in HIDE and (MM / x["file"]).exists():
            out.append({"src": MM / x["file"], "cap": x["cap"], "url": x.get("url")})
    return out


def multimedia():
    groups = [("Photography", ["photo"], "Product, interiors, sport and editorial photography for brands and agencies."),
              ("Video", ["video"], "Institutional, documentary and promotional films. Every frame links to the film."),
              ("Websites", ["web"], "Websites designed and built for Portuguese brands. Every frame links to the live site.")]
    pages = []
    for t, cats, lead in groups:
        its = mm_items(cats)
        if its:
            pages += gallery(f'<b>{t}</b> · {e(lead)}', its, caps=True, target=58)
    if not pages:
        return []
    hero = next((x["src"] for x in mm_items(["photo"]) if ratio(x["src"]) > 1.3), None)
    return [("Multimedia · Photo, video, web", "s-mm", divider("03", "Multimedia", "Six years of photography, video and websites for brands (2017–2023). The craft behind the way I direct 3D and AI today.", "s-mm", hero))] + [(None, None, x) for x in pages]


def design():
    pages = [x for _, _, x in ai(("app",))]
    web = [x for x in mm_items(["web"])]
    soc = mm_items(["design"])
    if web:
        pages += gallery("<b>Web & interface design</b> · layouts, UI and responsive design", web, caps=True, target=62)
    if soc:
        pages += gallery("<b>Content design</b> · social and campaign visuals", soc, caps=True, target=70)
    if not pages:
        return []
    hero = next((x["src"] for x in web if ratio(x["src"]) > 1.3), None)
    return [("Design · Web & visual", "s-design", divider("04", "Design", "Interfaces, websites and visual systems: clear hierarchy, strong type and images that do the selling.", "s-design", hero))] + [(None, None, x) for x in pages]


def back():
    rows_ = "".join(f'<div class="cr"><span>{e(l)}</span>{a_(t, h)}</div>' for l, t, h in LINKS)
    return P("end", f'<div class="el"><div class="k">Contact</div><h1>Let’s make<br>something new.</h1><p class="ti">{e(CV["short_name"])} · {e(CV["location"])} · open to remote and relocation</p></div><div class="crs">{rows_}</div>', sid="contact", foot=False)


# ------------------------------------------------------------------ letters (A4 portrait, one page)
def letter_doc(L):
    import datetime
    pt = L.get("lang") == "pt"
    t = L["text"].replace("a [Empresa]", "a sua empresa").replace("[Empresa]", "a sua empresa").replace("[Company]", "your team")
    t = re.sub(r"\[[^\]]+\]", "", t)
    paras = [x.strip() for x in t.split("\n\n") if x.strip()]
    sign = paras.pop() if paras and paras[-1].count("\n") >= 1 else ""
    body = ""
    for x in paras:
        lines = x.split("\n")
        if all(l.startswith("•") for l in lines[1:]) and len(lines) > 1:
            body += f'<p>{e(lines[0])}</p><ul>' + "".join(f"<li>{e(l.lstrip('• '))}</li>" for l in lines[1:]) + "</ul>"
        else:
            body += f"<p>{'<br>'.join(e(l) for l in lines)}</p>"
    close = sign.split("\n")[0] if sign else ""
    d = datetime.date.today()
    mpt = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    date = f"{d.day} de {mpt[d.month - 1]} de {d.year}" if pt else d.strftime("%B %-d, %Y")
    con = " ".join(f'<span>{a_(t_, h)}</span>' for l, t_, h in LINKS[:4])
    subj = re.sub(r" ?\[[^\]]+\]", "", L.get("subject", "")).rstrip(" —")
    return (f'<main class="cv letter"><header class="ch"><div><h1>{e(CV["short_name"])}</h1><p class="ti">{e(CV["title"])}</p><div class="con">{con}</div></div></header>'
            f'<div class="lm"><b>{e(subj)}</b><span>{e(date)}</span></div><div class="lb">{body}</div>'
            f'<div class="sg"><p>{e(close)}</p><div class="s1">{e(CV["short_name"])}</div></div></main>')


# ------------------------------------------------------------------ CSS
CSS = f'''
{"".join(f'@font-face{{{{font-family:I;src:url("{f.as_uri()}") format("woff2");font-weight:{w}}}}}' for w, f in FONTS.items())}
*{{box-sizing:border-box}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;font-family:I,sans-serif;color:#0b0c0c;background:#fff;font-feature-settings:"ss01","cv11";-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}
.k{{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;font-weight:600;color:#8a867e;margin-bottom:3mm}}.k.mt,.mt{{margin-top:7mm}}
/* ---------- CV (portrait, flowing) */
@page cvp{{size:210mm 297mm;margin:16mm 17mm 18mm;@bottom-left{{content:"Vítor Hugo · CV {YEAR}";font:500 7pt I,sans-serif;color:#9a968e}}@bottom-right{{content:counter(page) " / " counter(pages);font:500 7pt I,sans-serif;color:#9a968e}}}}
.cv{{page:cvp}}
.ch{{display:flex;justify-content:space-between;gap:10mm;align-items:flex-start;padding-bottom:7mm;border-bottom:.35mm solid #0b0c0c;margin-bottom:2mm}}
.ch h1{{font-weight:700;font-size:34pt;letter-spacing:-.04em;line-height:1;margin:0}}.ch .ti{{font-size:10.5pt;font-weight:500;margin:3mm 0 1.2mm}}.ch .loc{{font-size:8.4pt;color:#6f6c66;margin:0 0 3.5mm}}
.con{{display:flex;flex-wrap:wrap;gap:1.4mm 5mm;font-size:8.1pt;font-weight:500}}.con a{{border-bottom:.2mm solid #c9c6bf}}
.ph{{width:30mm;height:30mm;object-fit:cover;border-radius:2mm;filter:grayscale(1)}}
.cv section{{padding-top:6mm}}.cv h2{{font-size:7.5pt;letter-spacing:.16em;text-transform:uppercase;font-weight:600;color:#0b0c0c;margin:0 0 3mm;padding-bottom:1.6mm;border-bottom:.2mm solid #e3e0da}}
.cv p,.cv li{{font-size:9.1pt;line-height:1.5;font-weight:400;color:#24231f;margin:0 0 2mm}}.cv ul{{margin:0;padding-left:4mm}}.cv li{{margin:0 0 1mm}}
.dl li{{margin-bottom:1.2mm}}.sel li{{font-size:8.8pt}}.sel a{{font-weight:600;border-bottom:.2mm solid #c9c6bf}}
.job{{display:grid;grid-template-columns:38mm 1fr;gap:5mm;padding:3mm 0 1.5mm;border-bottom:.2mm solid #eeece8}}.cv h2{{break-after:avoid}}.job li{{break-inside:avoid}}.job b,.org{{break-after:avoid}}.job:last-child{{border:0}}
.jd{{font-size:8pt;font-weight:600}}.jd span{{display:block;font-weight:400;color:#77736b;margin-top:.8mm}}.job b{{font-size:10.4pt;font-weight:600;letter-spacing:-.01em}}.org{{font-size:8.4pt;color:#6f6c66;margin:.6mm 0 1.8mm}}.job li{{font-size:8.7pt}}
.tls{{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm 8mm}}.tl b{{font-size:8.4pt;font-weight:600}}.tl p{{font-size:8.3pt;margin:.6mm 0 0;color:#3a3935}}
.two{{display:grid;grid-template-columns:1.25fr 1fr;gap:9mm}}.ed{{padding:1.8mm 0;break-inside:avoid}}.ed b{{font-size:9pt;font-weight:600;display:block}}.ed span{{font-size:8.2pt;color:#6f6c66}}.lg{{list-style:none;padding:0!important}}.lg li{{font-size:8.7pt}}
.ces{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2mm 6mm}}.ce b{{font-size:8.1pt;font-weight:600;display:block}}.ce span{{font-size:7.6pt;color:#77736b}}
.nb{{break-inside:avoid}}
.rcs-s h2{{break-after:avoid}}.rcs-s .rcs{{columns:2;column-gap:8mm}}.rc{{break-inside:avoid;padding:3mm 0 4mm;border-top:.2mm solid #e3e0da}}.rc p{{font-size:8pt;line-height:1.5;margin:0 0 1.6mm;color:#2c2b28}}.rc b{{display:block;font-size:8.6pt;font-weight:600;margin-top:2mm}}.rc span{{font-size:7.5pt;color:#77736b}}
.letter .lm{{display:flex;justify-content:space-between;gap:8mm;margin:8mm 0 6mm;font-size:9pt}}.letter .lm span{{color:#8a867e;white-space:nowrap}}.letter .lm b{{font-weight:600}}
.letter .lb p,.letter .lb li{{font-size:9.6pt;line-height:1.6;margin:0 0 3mm}}.sg{{margin-top:6mm}}.sg .s1{{font-weight:700;font-size:15pt;letter-spacing:-.02em}}
/* ---------- CV show-off */
@page cvp:first{{margin-top:12mm}}
.cvh{{display:flex;justify-content:space-between;align-items:center;gap:10mm;background:#0b0c0c;color:#f2f1ed;border-radius:3mm;padding:9mm 10mm}}
.cvh h1{{font-weight:700;font-size:40pt;letter-spacing:-.045em;line-height:.95;margin:2mm 0 0;color:#fff}}.cvh .k{{color:#8d8a83}}.cvh .ti{{font-size:11pt;font-weight:500;margin:4mm 0 1.5mm;color:#f2f1ed}}.cvh .loc{{font-size:8.4pt;color:#a9a59d;margin:0}}
.cvh .ph{{width:38mm;height:38mm;border-radius:50%;object-fit:cover;filter:grayscale(1);border:.6mm solid #2a2b2b}}
.cvl{{display:flex;flex-wrap:wrap;gap:2mm;margin:4mm 0 0}}.cvl a{{display:inline-flex;gap:2mm;align-items:baseline;font-size:8pt;font-weight:500;padding:1.6mm 3.2mm;border:.25mm solid #d9d6cf;border-radius:5mm}}.cvl i{{font-style:normal;font-size:6.2pt;letter-spacing:.12em;text-transform:uppercase;color:#8a867e}}
.strip{{display:flex;gap:2mm;margin-top:5mm}}.strip a{{flex:1;min-width:0}}.strip img{{width:100%;height:26mm;object-fit:cover;border-radius:1.5mm;display:block}}.stc{{font-size:7pt!important;color:#8a867e!important;margin:1.6mm 0 0!important}}.stc a{{border-bottom:.2mm solid #c9c6bf;color:#0b0c0c}}
.cv h2 i{{font-style:normal;color:#b5b1a9;margin-right:3mm}}
.tline{{border-left:.35mm solid #0b0c0c;margin-left:1mm}}.tline .job{{position:relative;padding-left:5mm;grid-template-columns:34mm 1fr}}.tline .job::before{{content:"";position:absolute;left:-1.35mm;top:4.2mm;width:2.3mm;height:2.3mm;border-radius:50%;background:#0b0c0c}}
.chs{{display:flex;flex-wrap:wrap;gap:1.2mm;margin-top:1.4mm}}.chs span{{font-size:7.4pt;padding:.8mm 2.4mm;border-radius:4mm;background:#f0eee9}}
/* ---------- portfolio (landscape, fixed pages) */
@page pf{{size:297mm 210mm;margin:0}}
.pg{{page:pf;width:297mm;height:210mm;position:relative;overflow:hidden;break-after:page;padding:{PAD}mm {PAD}mm 0;counter-increment:pg}}
body.pfb{{counter-reset:pg}}
.ft{{position:absolute;left:{PAD}mm;right:{PAD}mm;bottom:7mm;display:flex;justify-content:space-between;font-size:6.8pt;font-weight:500;color:#9a968e;letter-spacing:.04em}}.pn::after{{content:counter(pg,decimal-leading-zero)}}
.pg h2{{font-weight:600;font-size:22pt;letter-spacing:-.035em;line-height:1.08;margin:0 0 5mm}}.pg p{{font-size:9.4pt;line-height:1.55;color:#2c2b28;margin:0 0 2.6mm}}
.cover{{display:grid;grid-template-columns:96mm 1fr;gap:10mm;padding-bottom:{PAD}mm;background:#0b0c0c;color:#f2f1ed}}.cover .k{{color:#8d8a83}}.cover .con a{{border-color:#3a3b3b}}
.full{{background:#0b0c0c;padding:8mm 8mm 0}}.full .ft{{color:#6f6c66}}.fim{{height:{H_MM - 30}mm;display:flex;align-items:center;justify-content:center}}.fim img{{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;display:block}}.fim a{{display:contents}}
.fim2{{height:{H_MM - 30}mm;display:flex;gap:6mm;align-items:center;justify-content:center}}.fim2 img{{max-height:100%;max-width:calc(50% - 3mm);width:auto;height:auto;object-fit:contain}}
.fcap{{position:absolute;left:8mm;bottom:6.4mm;font-size:7pt;color:#a9a59d;letter-spacing:.02em}}.fcap b{{color:#f2f1ed;font-weight:600}}.fcap a{{border-bottom:.2mm solid #555}}.full .ft{{left:auto;right:8mm}}.full .ft a{{display:none}}.cover .cl{{display:flex;flex-direction:column}}
.cover h1{{font-weight:700;font-size:56pt;letter-spacing:-.05em;line-height:.92;margin:6mm 0 6mm}}.cover .ti{{font-size:10.5pt;line-height:1.45;font-weight:500;max-width:86mm}}.cover .con{{margin-top:auto;flex-direction:column;gap:1.8mm}}
.cim,.pi,.dim{{display:flex;align-items:center;justify-content:center;min-height:0}}.cim img,.pi img,.dim img{{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;display:block}}
.cim{{height:{H_MM - 2 * PAD}mm}}
.idx ol{{list-style:none;padding:0;margin:4mm 0 0;columns:2;column-gap:14mm}}.idx li{{display:flex;justify-content:space-between;align-items:baseline;font-size:17pt;font-weight:600;letter-spacing:-.025em;padding:4.5mm 0;border-top:.25mm solid #e3e0da;break-inside:avoid}}
.idx li i{{font-style:normal;font-size:8pt;color:#9a968e;margin-right:6mm;font-weight:500;letter-spacing:0}}.idx li span{{font-size:9pt;color:#9a968e;font-weight:500;letter-spacing:0}}
.about{{display:grid;grid-template-columns:84mm 1fr;gap:12mm}}.ab-l img{{width:84mm;height:84mm;object-fit:cover;border-radius:1.5mm;filter:grayscale(1)}}.ab-r h2{{font-size:20pt}}
.dcs{{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;margin-top:6mm;border-top:.25mm solid #0b0c0c;padding-top:4mm}}.dc b{{font-size:12pt;font-weight:600;letter-spacing:-.02em}}.dc p{{font-size:8.4pt;margin-top:1.5mm}}
.cvp{{display:grid;grid-template-columns:1.15fr 1fr;gap:14mm}}.jb{{display:grid;grid-template-columns:40mm 1fr;column-gap:4mm;padding:2.3mm 0;border-top:.2mm solid #e3e0da}}.jb span{{grid-row:span 2;font-size:7.8pt;color:#77736b}}.jb b{{font-size:9.2pt;font-weight:600}}.jb em{{font-style:normal;font-size:8pt;color:#6f6c66}}
.cvp .tl{{padding:2mm 0;border-top:.2mm solid #e3e0da}}.cvp .tl b{{font-size:8.4pt;font-weight:600}}.cvp .tl p{{font-size:8.2pt;margin:.6mm 0 0}}.sm{{font-size:8.4pt!important}}.sm a{{border-bottom:.2mm solid #c9c6bf}}
.reco .rcs{{columns:3;column-gap:8mm;column-fill:auto;height:150mm}}.reco .rc{{padding:2.4mm 0 3mm}}.reco .rc p{{font-size:7.6pt;line-height:1.48}}
.div{{display:grid;grid-template-columns:96mm 1fr;gap:10mm;padding-bottom:{PAD + 6}mm;background:#0b0c0c;color:#f2f1ed}}.div p{{color:#c9c6bf}}.div .ft{{color:#6f6c66}}.dl{{display:flex;flex-direction:column;justify-content:flex-end}}.num{{font-size:10pt;font-weight:600;color:#9a968e;margin-bottom:auto}}
.div h1{{color:#fff;font-weight:700;font-size:72pt;letter-spacing:-.055em;line-height:.9;margin:0 0 5mm}}.div p{{font-size:10pt}}.dim{{height:{H_MM - 2 * PAD - 6}mm}}
.proj{{display:grid;grid-template-columns:72mm 1fr;gap:10mm;padding-bottom:{PAD + 6}mm;background:#0b0c0c;color:#f2f1ed}}.proj p{{color:#c9c6bf}}.proj .fx{{border-color:#f2f1ed}}.proj .fx div{{border-color:#2a2b2b}}.proj .go a{{border-color:#f2f1ed}}.proj .ft{{color:#6f6c66}}.proj .k{{color:#8d8a83}}.pm h2{{font-size:20pt}}.pi{{height:{H_MM - 2 * PAD - 6}mm}}
.fx{{display:grid;gap:0;margin:0 0 5mm;border-top:.25mm solid #0b0c0c}}.fx div{{display:grid;grid-template-columns:20mm 1fr;padding:1.8mm 0;border-bottom:.2mm solid #e3e0da;font-size:8.4pt;font-weight:500}}.fx span{{font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;color:#8a867e;padding-top:.5mm}}
.go a{{font-weight:600;border-bottom:.3mm solid #0b0c0c}}
.top{{font-size:8pt;color:#77736b;margin-bottom:4mm;height:6mm}}.top b{{color:#0b0c0c;font-weight:600}}
.rows{{display:flex;flex-direction:column;gap:4mm}}.row{{display:flex}}.row figure{{margin:0;position:relative}}.row img{{display:block;border-radius:.6mm}}
.row figcaption{{font-size:6.6pt;color:#77736b;margin-top:1.2mm;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;height:3.4mm}}
.lk{{position:absolute;right:2mm;top:2mm;font-style:normal;font-size:7pt;font-weight:600;background:rgba(255,255,255,.92);color:#0b0c0c;border-radius:5mm;padding:.6mm 2mm}}
.case .css{{display:grid;grid-template-columns:repeat(3,1fr);gap:10mm;margin-top:6mm}}.cs p{{font-size:9.6pt}}
.end{{display:grid;grid-template-columns:1.1fr 1fr;gap:14mm;align-items:end;padding-bottom:22mm}}.end h1{{font-weight:700;font-size:48pt;letter-spacing:-.05em;line-height:.95;margin:0 0 5mm}}.end .ti{{font-size:10pt}}
.cr{{display:grid;grid-template-columns:28mm 1fr;padding:3mm 0;border-top:.25mm solid #0b0c0c;font-size:11pt;font-weight:500}}.cr span{{font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:#8a867e;padding-top:1mm}}
'''


# ------------------------------------------------------------------ render
def number_index(pages):
    out = []
    for p in pages:
        for sid in re.findall(r"@@([\w-]+)@@", p):
            n = next((i + 1 for i, q in enumerate(pages) if f'id="{sid}"' in q), 0)
            p = p.replace(f"@@{sid}@@", f"{n:02d}")
        out.append(p)
    return out


_PW = None
COVER_HERO = {}


def render(name, body, portfolio):
    if ONLY and name not in ONLY:
        return
    global _PW
    from playwright.sync_api import sync_playwright
    h = OUT / f"_{name}{SUFFIX}.html"
    cls = "pfb" if portfolio else ""
    h.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(name[:-4].replace("_", " "))}</title><style>{CSS}</style></head><body class="{cls}">{body}</body></html>', encoding="utf-8")
    with sync_playwright() as pw:
        low = ["--single-process", "--no-zygote", "--disable-gpu", "--renderer-process-limit=1", "--disable-dev-shm-usage"] if os.environ.get("PW_LOWPROC") else []
        kw = {"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}
        b = pw.chromium.launch(args=low + ["--no-sandbox"], **kw); pg = b.new_page()
        pg.goto(f"file://{h.resolve()}", timeout=0); pg.wait_for_timeout(1200)
        over = pg.evaluate("""[...document.querySelectorAll('.pg')].map((p,i)=>{const r=p.getBoundingClientRect();let m=0;
          p.querySelectorAll('img,p,li,b,span,h1,h2,figcaption').forEach(c=>{if(c.closest('.ft,.fcap'))return;const q=c.getBoundingClientRect();if(q.height>0)m=Math.max(m,q.bottom-r.top)});
          const c=p.querySelector('.rcs');const spill=c&&c.scrollWidth>c.clientWidth+2;
          return [i+1,spill?999:Math.round(m*25.4/96)]}).filter(x=>x[1]>201)""")
        if over:
            print("  OVERFLOW pages (page, bottom mm):", over)
        pg.pdf(path=str(OUT / (name.replace(".pdf", SUFFIX + ".pdf"))), prefer_css_page_size=True, print_background=True)
        b.close()
    if not os.environ.get("KEEP_HTML"):
        h.unlink()
    print(name, "ok")


def portfolio(name, kind, lead, sections):
    sec = [s for s in sections if s]
    if not sec:
        print(name, "skipped (no content)"); return
    flat = [x for s in sec for x in s]
    hero = None
    for t, sid, pg in flat:
        m = re.search(r'<div class="dim"><img src="([^"]+)"', pg)
        if m:
            hero = m.group(1); break
    entries = [("About", "about"), ("Experience & tools", "cv"), ("Recommendations", "recommendations")] + [(t, sid) for t, sid, _ in flat if t] + [("Contact", "contact")]
    if kind in ("3D", "All work") and COVER_HERO.get("3d"):
        hero = img(COVER_HERO["3d"], 3000)
    cov = cover(kind, None, lead)
    if hero:
        cov = cov.replace("</section>", f'<div class="cim"><img src="{hero}" alt=""></div></section>', 1)
    pages = [cov, index_page(entries), about_page(), cv_page()] + reco_pages() + [pg for _, _, pg in flat] + [back()]
    render(name, "".join(number_index(pages)), True)


PROFILE = yaml.safe_load(open("docs/profile.yml", encoding="utf-8")) or {}
for L in PROFILE.get("cover_letters", []):
    if L.get("pdf"):
        render(L["pdf"], letter_doc(L), False)
if os.environ.get("ONLY_LETTERS"):
    sys.exit(0)
for _p in reg:
    _pv = [x for x in sorted(glob.glob(f"reports/{_p['id']}/preview/*.jpg")) if ratio(x) > 1.3]
    _pv.sort(key=lambda x: crops.index(os.path.basename(x)[:-4]) if os.path.basename(x)[:-4] in crops else 999)
    if _pv and _p.get("bv_url"):
        SELECT.append((_pv[0], _p["bv_url"]))
for _c in CASES:
    _f = case_files(_c, "finals")
    if _f:
        SELECT.insert(min(1, len(SELECT)), (_f[min(2, len(_f) - 1)], SITE + "work/" + _c["id"] + "/"))
render("CV_Vitor_Hugo_Long.pdf", cv_doc(False), False)
render("CV_Vitor_Hugo_Short.pdf", cv_doc(True), False)
S3, SAI, SMM, SDE = three_d(), ai(), multimedia(), design()
LEAD = CV["title"]
portfolio("Portfolio_All.pdf", "All work", LEAD, [S3, SAI, SMM, SDE])
portfolio("Portfolio_3D.pdf", "3D", "3D artist for architecture and product. Photoreal stills and film, finished with AI.", [S3])
portfolio("Portfolio_AI.pdf", "AI", "AI image and video specialist. Art-directed generation, editing and film.", [SAI])
portfolio("Portfolio_Multimedia.pdf", "Multimedia", "Photography, video and websites: the craft behind my 3D and AI work.", [SMM])
portfolio("Portfolio_Design.pdf", "Design", "Interfaces, websites and visual systems.", [SDE])
