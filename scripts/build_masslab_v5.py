"""MASSLAB application, ONE file (A4 landscape): cover, letter, CV (image pages with a text band), recommendations,
portfolio (School Building first), process, contact. Images never cropped. Visby CF only.
Usage: python scripts/build_masslab_v5.py out   (HIRES_DIR=hires uses the MEGA originals, else the 1400 px previews)
DPI (default 200) and JPEG quality (default 84) are tuned automatically by the workflow to stay under 20 MB."""
import sys, os, pathlib, hashlib, html, yaml, asyncio
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
HIRES = pathlib.Path(os.environ.get("HIRES_DIR", "hires"))
DPI = float(os.environ.get("PDF_DPI", "200")); Q = int(os.environ.get("PDF_JPGQ", "84"))
CV = yaml.safe_load(open("docs/cv.yml", encoding="utf-8"))
e = lambda s: html.escape(str(s or ""))
F = {w: pathlib.Path(f"scripts/fonts/VisbyCF-{n}.ttf").resolve().as_uri() for w, n in ((300, "Light"), (500, "Medium"), (600, "DemiBold"))}
PW, PH = 297.0, 210.0

# ---- images: contact-sheet codes (A1, B10…) = sorted preview order -------------------------------
PROJ = {"A": "vivendas-duas-igrejas", "B": "school-building", "C": "apartamentos-gondomar-2", "D": "gold-village", "E": "vivendas-cete"}
PREV = {k: sorted(pathlib.Path(f"reports/{p}/preview").glob("*")) for k, p in PROJ.items()}
def _stem(rel):
    return "_".join(pathlib.Path(rel).with_suffix("").parts).replace(" ", "_")
def src(code):
    k, n = code[0], int(code[1:]); prev = PREV[k][n - 1]; root = HIRES / PROJ[k]
    if root.exists():
        for f in root.rglob("*"):
            if f.is_file() and _stem(f.relative_to(root)) == prev.stem:
                return f
    return prev
_R = {}
def ratio(code):
    if code not in _R:
        with Image.open(src(code)) as im:
            _R[code] = im.width / im.height
    return _R[code]
def img(code, wmm):
    """JPEG sized to its printed width at DPI (never upscaled)."""
    s = src(code); px = round(wmm / 25.4 * DPI)
    fn = OUT / "_img" / (hashlib.sha1(f"{s}|{px}|{Q}".encode()).hexdigest()[:16] + ".jpg"); fn.parent.mkdir(exist_ok=True)
    if not fn.exists():
        im = Image.open(s).convert("RGB")
        if im.width > px:
            im = im.resize((px, round(px / im.width * im.height)), Image.LANCZOS)
        im.save(fn, "JPEG", quality=Q, subsampling=0 if Q >= 90 else 2, optimize=True, progressive=True)
    return fn.resolve().as_uri()
def row(codes, w, hmax, gap=3.0):
    """One justified row, never cropped: same height, fills width w (mm) unless capped by hmax."""
    rs = [ratio(c) for c in codes]; h = min(hmax, (w - gap * (len(codes) - 1)) / sum(rs))
    ims = "".join(f'<img src="{img(c, h * r)}" style="width:{h * r:.2f}mm;height:{h:.2f}mm">' for c, r in zip(codes, rs))
    return f'<div class="row" style="gap:{gap}mm">{ims}</div>', h
def rows(groups, w, hmax, gap=3.0):
    """Several justified rows fitted together into w x hmax."""
    hs = [(w - gap * (len(g) - 1)) / sum(ratio(c) for c in g) for g in groups]
    k = min(1.0, (hmax - gap * (len(groups) - 1)) / sum(hs))
    return "".join(row(g, w, h * k + .01, gap)[0] for g, h in zip(groups, hs))

# ---- page shells ---------------------------------------------------------------------------------
M = 9.0                    # outer margin (mm)
BAR = 36.0                 # default text band height (mm)
def page(media, band="", dark=False, band_h=BAR, cls=""):
    return (f'<section class="pg{" dk" if dark else ""} {cls}"><div class="md" style="height:{PH - band_h - M:.1f}mm">{media}</div>'
            f'<div class="bd" style="height:{band_h:.1f}mm">{band}</div></section>')
def media_area(band_h=BAR):
    return PW - 2 * M, PH - band_h - M - 6
def label(n, t):
    return f'<div class="lb"><span>{n}</span>{t}</div>'
FOOT_SITE = '<a href="https://www.boundvisuals.com/">boundvisuals.com</a>'

CSS = f"""@font-face{{font-family:V;font-weight:300;src:url({F[300]})}}@font-face{{font-family:V;font-weight:500;src:url({F[500]})}}@font-face{{font-family:V;font-weight:600;src:url({F[600]})}}
@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
:root{{--ink:#0b0c0c;--mid:#7b786f;--rule:#d3d0c7;--lt:#e5e5e3;--warm:#c5c1b7}}
body{{font-family:V,sans-serif;font-weight:500;color:var(--ink);font-size:7.6pt;line-height:1.48;background:#fff}}a{{color:inherit;text-decoration:none}}
.pg{{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:#fff;padding:{M}mm {M}mm 0}}
.pg.dk{{background:var(--ink);color:var(--lt)}}.pg.dk .bd{{border-color:#2c2d2c}}.pg.dk .k,.pg.dk .lb,.pg.dk .bd .s{{color:#8f8c84}}
.md{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3mm}}.row{{display:flex;justify-content:center}}.row img{{display:block;object-fit:fill}}
.bd{{border-top:.5pt solid var(--rule);padding-top:3.2mm;display:grid;gap:7mm;align-content:start}}
.k{{font-size:6.2pt;letter-spacing:.18em;text-transform:uppercase;color:var(--mid);margin-bottom:1.4mm}}
.lb{{font-size:6.2pt;letter-spacing:.18em;text-transform:uppercase;color:var(--mid)}}.lb span{{color:var(--ink);margin-right:2.2mm}}.dk .lb span{{color:var(--lt)}}
h1{{font-weight:300;letter-spacing:-.03em;line-height:.92}}h2{{font-weight:300;letter-spacing:-.02em;line-height:1.02}}h3{{font-weight:600;font-size:8.2pt;line-height:1.3}}
.s{{color:var(--mid)}}.big{{font-size:12pt;font-weight:300;line-height:1.35;letter-spacing:-.005em}}
ul{{list-style:none}}li{{position:relative;padding-left:2.6mm;margin-bottom:.6mm}}li:before{{content:"";position:absolute;left:0;top:.62em;width:1.2mm;height:.4pt;background:currentColor}}
.job{{margin-bottom:2.4mm}}.job .d{{font-size:6.6pt;color:var(--mid);letter-spacing:.04em}}
.nums{{display:flex;gap:9mm}}.nums b{{display:block;font-size:20pt;font-weight:300;letter-spacing:-.02em;line-height:1}}.nums span{{font-size:6.2pt;color:var(--mid)}}
"""

# ---- text -----------------------------------------------------------------------------------------
NAME = "Vítor Hugo"
CONTACT = ('vitorhugobs@hotmail.com<br>+351 913 215 170<br>Póvoa de Varzim, Porto, Portugal<br>'
           '<a href="https://www.boundvisuals.com/">boundvisuals.com</a><br><a href="https://www.boundvisuals.com/vitorhugo/">boundvisuals.com/vitorhugo</a><br>'
           '<a href="https://www.linkedin.com/in/criativovitorhugo">linkedin.com/in/criativovitorhugo</a>')
LETTER = [
 "Dear MASSLAB team,",
 "I am applying for the ArchViz Artist position in Porto. I have followed MASSLAB on Instagram for years, and before writing this I went through everything you put out: the website, MASS DIRECTION from the first page to the last, the projects and what the press wrote about them. One line stayed with me: numbers, not adjectives. So, facts first.",
 "I have been working on architecture in 3D since 2015, when I started in SketchUp. Today I work in 3ds Max and Corona at expert level, and I have always had architects next to me working in Revit and ArchiCAD, so I know what to take from their models and what to leave alone. My rule is simple: the architecture and the materials never change, and every view of a space matches every other view.",
 "School Building is where I pushed that rule furthest. The first image comes from my own 3ds Max and Corona scene. For the rest of the campus I took the original 3D model, by another author, and generated new views with AI: aerial masterplans, the streets around it, classrooms, the library, the gym, the playground under snow. I chose every angle, every mood, every person and the story of each image, and finished each one in Photoshop so the building stays identical from view to view. You can check that consistency at full resolution on boundvisuals.com.",
 "My process goes from the 3D, to AI regeneration only where it matters (mood, vegetation, people, story), to an upscale, to a long Photoshop pass on every detail, to a final detail upscale and the export. Geometry and camera are fixed in 3D; light can be set there or reworked with AI. Around 90% of that pipeline runs on free tools that I set up, connected and documented myself: ComfyUI workflows for people, upscales to 8K and beyond that keep every detail intact, and a written method that keeps every image of a project consistent. For a studio, that means a lot of output for very little software cost.",
 "Your work is the kind I want to make images for. Seeing the founders named among the Europe 40 Under 40 this year, after Aviapolis in Vantaa and Domingo in Almada, only confirmed what I have thought for a long time: MASSLAB is one of the strongest offices in Portugal, and I have wanted to work with you for years.",
 "Before 3D I spent six years as an HVAC technician, inside the buildings that architects draw. I still ask how a space is built before I decide how to light it.",
 "I am happy to open my Corona scenes and walk you through the whole process on a call, from the first render to the final file. This document holds my CV, my references and a selection of work. Every project, in full resolution, is on boundvisuals.com, and if you want to know me better, on boundvisuals.com/vitorhugo.",
 "With thanks,",
]
EXP1 = [
 ("Nov 2021 – today", "Founder and 3D Artist", "Bound Visuals · Full-time · Penafiel, Portugal", [
   "Architectural visualization for residential and commercial projects: photoreal exteriors and interiors, cinematic shots, interactive previews in Unreal Engine.",
   "3ds Max and Corona scenes: lighting, materials, composition; the architecture and materials kept exactly as designed in every view.",
   "My own AI workflows (ComfyUI and others), integrated and documented: people enhancement, vegetation, mood, upscales to 8K and beyond with every detail intact.",
   "Photoshop on every detail at full resolution; colour management.",
   "Product CGI: detailed stills and short motion spots.",
   "Studios and architecture offices on tight deadlines; versioned deliveries and asset libraries."]),
 ("Feb 2024 – today", "Performance Ads Designer", "GrowthHit · Full-time · Seattle, United States · Remote", [
   "Ad creatives for Meta, LinkedIn, Reddit and Google: static, motion and UGC in every format.",
   "Weekly creative sprints with fast turnaround and strict brand consistency; A/B testing and data-driven iteration.",
   "AI generation and editing across image, video and voice; high-end Photoshop retouching.",
   "Automated creative workflows that raised production speed without lowering the standard."]),
 ("Nov 2021 – Mar 2023", "Co-founder, Multimedia and Web Designer", "Maionese Design · Full-time · Penafiel, Portugal", [
   "Co-founded and grew a creative studio: design, web and multimedia for clients in many industries.",
   "Branding and web design: corporate websites, landing pages and micro-sites.",
   "Video from storyboard to post-production; creative direction and project management."]),
]
EXP2 = [
 ("Mar 2019 – Oct 2021", "Multimedia and Web Designer", "Anca Design Studio · Internship Mar 2019 – Mar 2020, full-time Mar 2020 – Oct 2021 · Penafiel", [
   "Architectural 3D visualization and advanced image editing and manipulation.",
   "Photography of architecture, interiors, products and fashion, with retouching and post-production.",
   "Video from storyboard to finished film; web design (WordPress, CSS) and branding. The team's Swiss army knife."]),
 ("Aug 2017 – Mar 2019", "Freelance: multimedia, web and design", "Penafiel, Portugal", [
   "3D visualization, web design, branding, photography and video for clients in different industries.",
   "Projects managed end to end, with long-term client relationships."]),
 ("Feb 2017 – Jul 2017", "Communication, Design, Production and Logistics", "Penafiel City Council · Internship", [
   "Posters, banners and large-scale prints for the city's cultural and public events, and their installation across the city."]),
 ("Jan 2015 – Jun 2017", "HVAC Technician", "Freelance", [
   "Air-conditioning installation and troubleshooting (split, multisplit, VRV), evenings, weekends and holidays."]),
 ("Aug 2011 – Apr 2016", "HVAC Technician", "Climafiel · Full-time · Penafiel", [
   "Installation, maintenance and repair of air conditioning, AHUs, ventilation, ductwork, boilers, heat pumps and solar panels.",
   "Field work: assembly, wiring, testing and commissioning. Where I learned how buildings are put together."]),
]
def jobs(lst):
    return "".join(f'<div class="job"><div class="d">{d}</div><h3>{r}</h3><div class="s">{o}</div><ul>{"".join("<li>" + x + "</li>" for x in b)}</ul></div>' for d, r, o, b in lst)

# ---- pages ----------------------------------------------------------------------------------------
def cover():
    w = PW; h = PH; r = ratio("B10"); ih = w / r
    return (f'<section class="pg dk" style="padding:0"><img src="{img("B10", w)}" style="position:absolute;left:0;top:0;width:{w}mm;height:{ih:.2f}mm">'
            f'<div style="position:absolute;left:{M+3}mm;right:{M+3}mm;bottom:{M+2}mm;display:flex;justify-content:space-between;align-items:flex-end">'
            f'<div><div class="k">ArchViz Artist · application to MASSLAB, Porto</div><h1 style="font-size:54pt">{NAME}</h1></div>'
            f'<div style="text-align:right;font-size:7.2pt;line-height:1.6;color:#bdbab2">{CONTACT}</div></div></section>')
def letter():
    w = 118.0; ih = PH - 2 * M; iw = min(w, ih * ratio("B6"))
    body = "".join(f"<p>{e(x)}</p>" for x in LETTER)
    return (f'<section class="pg" style="display:grid;grid-template-columns:{iw:.1f}mm 1fr;gap:12mm;padding:{M}mm">'
            f'<img src="{img("B6", iw)}" style="width:{iw:.1f}mm;height:{iw / ratio("B6"):.1f}mm;align-self:center">'
            f'<div style="padding:3mm 4mm 0 0"><div class="lb" style="margin-bottom:5mm"><span>01</span>Letter</div>'
            f'<div class="lt">{body}<div style="font-size:15pt;font-weight:300;margin-top:3mm">{NAME}</div></div></div></section>')
def cvp(code, band, band_h=62.0, n="02", t="CV"):
    w, h = media_area(band_h); r, _ = row([code], w, h)
    return page(r, f'<div class="bd-in" style="display:grid;grid-template-columns:44mm 1fr;gap:8mm">{label(n, t)}{band}</div>', band_h=band_h)
def cv_pages():
    p1 = cvp("A1", f'<div style="display:grid;grid-template-columns:1fr 1.25fr 0.8fr;gap:8mm"><div><h1 style="font-size:30pt">{NAME}</h1><div style="margin-top:2mm;font-size:9pt">ArchViz Artist</div><div class="s" style="margin-top:1mm">3ds Max · Corona · Photoshop · own AI workflows</div></div>'
             f'<div class="big">I have been working on architecture in 3D since 2015. Before that I spent years inside real buildings as an HVAC technician, which taught me how things are built and how people use them. I check every image at full size, I document every project, and I fix the detail nobody will notice, because I will.</div>'
             f'<div class="s" style="line-height:1.7">{CONTACT}</div></div>', band_h=58.0, t="CV · Profile")
    p2 = cvp("C15", f'<div style="display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:7mm">{"".join("<div>" + jobs([j]) + "</div>" for j in EXP1)}</div>', band_h=74.0, t="CV · Experience")
    p3 = cvp("D4", f'<div style="display:grid;grid-template-columns:1.15fr 1fr 1fr;gap:7mm"><div>{jobs(EXP2[:1])}</div><div>{jobs(EXP2[1:3])}</div><div>{jobs(EXP2[3:])}</div></div>', band_h=74.0, t="CV · Experience")
    edu = "".join(f'<div class="job"><div class="d">{e(x["dates"])}</div><h3>{e(x["course"])}</h3><div class="s">{e(x["school"])} · {e(x.get("grade", ""))}</div></div>' for x in CV["education"])
    crs = "".join(f'<li>{e(c["name"])} <span class="s">· {e(c["by"])}, {e(c["date"])}</span></li>' for c in CV["certifications"] if any(k in c["name"] for k in ("Render is Power 3", "Renderflix", "Render Era", "Unreal", "3DS", "Architectural", "ArchX", "Next Step", "Layout")))
    tools = [("3D and render", "3ds Max and Corona (expert) · Unreal Engine · Blender · V-Ray · AutoCAD · working knowledge of Revit and ArchiCAD models"),
             ("AI", "Own ComfyUI workflows · Flux · Nano Banana · Qwen Image · SeedVR2 · Magnific · Topaz · Kling · Seedance · Veo · Flora AI · and more"),
             ("Post", "Photoshop (every detail, full resolution) · Lightroom · Illustrator · InDesign · Premiere Pro · After Effects · colour management"),
             ("Languages", "Portuguese, native · English, fluent (C2) · French and Spanish, intermediate · German, basic")]
    tl = "".join(f'<div class="job"><h3>{a}</h3><div class="s" style="color:inherit">{b}</div></div>' for a, b in tools)
    p4 = cvp("E5", f'<div style="display:grid;grid-template-columns:1fr 1fr 1.1fr;gap:7mm"><div>{tl}</div><div>{edu}<div class="job"><div class="d">2017 – 2024</div><h3>Penafiel Racing Fest</h3><div class="s">Organization, design, communication, media and streaming</div></div></div><div><h3 style="margin-bottom:1mm">Courses</h3><ul>{crs}</ul></div></div>', band_h=84.0, t="CV · Tools, education")
    return p1 + p2 + p3 + p4
def recos():
    rs = CV["recommendations"]; half = (len(rs) + 1) // 2
    def pg_(sub, first):
        q = "".join(f'<div class="q"><p>{"</p><p>".join(e(x.strip()) for x in str(r["text"]).strip().split(chr(10)) if x.strip())}</p><div class="w"><b>{e(r["who"])}</b> {e(r["role"])}</div></div>' for r in sub)
        hd = (f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:6mm">{label("03", "References · full text, unedited")}'
              f'<h2 style="font-size:24pt">What they say about me</h2></div>') if first else f'<div style="margin-bottom:6mm">{label("03", "References · continued")}</div>'
        return f'<section class="pg" style="padding:{M+2}mm {M+2}mm 0">{hd}<div class="qs">{q}</div></section>'
    return pg_(rs[:half], True) + pg_(rs[half:], False)
def section_open(n, title, sub, code, nums):
    ns = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in nums)
    txt = (f'<div>{label(n, "Project")}<h2 style="font-size:30pt;margin-top:1.5mm">{title}</h2></div><div style="font-size:8.2pt;color:#cfccc4">{sub}</div><div class="nums">{ns}</div>')
    r = ratio(code)
    if r < 1.2:   # vertical / square: image on the right, full height, text on the left
        ih = PH - 2 * M; iw = ih * r
        return (f'<section class="pg dk" style="display:grid;grid-template-columns:1fr {iw:.1f}mm;gap:14mm;padding:{M}mm">'
                f'<div style="display:flex;flex-direction:column;justify-content:flex-end;gap:7mm;padding:0 0 4mm 4mm">{txt}</div>'
                f'<img src="{img(code, iw)}" style="width:{iw:.1f}mm;height:{ih:.1f}mm"></section>')
    box_h = PH - 50; w = PW; ih = w / r
    if ih > box_h:
        ih = box_h; w = ih * r
    return (f'<section class="pg dk" style="padding:0"><img src="{img(code, w)}" style="position:absolute;left:{(PW - w) / 2:.1f}mm;top:0;width:{w:.1f}mm;height:{ih:.2f}mm">'
            f'<div style="position:absolute;left:{M+3}mm;right:{M+3}mm;bottom:{M}mm;display:grid;grid-template-columns:1fr 1.2fr auto;gap:10mm;align-items:end">{txt}</div></section>')
def pf(groups, cap="", band_h=16.0, n="", t=""):
    w, h = media_area(band_h)
    med = rows(groups, w, h) if len(groups) > 1 else row(groups[0], w, h)[0]
    return page(med, f'<div style="display:grid;grid-template-columns:44mm 1fr auto;gap:8mm">{label(n, t)}<div>{cap}</div><div class="s">Full resolution · {FOOT_SITE}</div></div>', band_h=band_h)
def portfolio():
    o = ""
    # 04 School Building
    o += section_open("04", "School Building", "A whole school campus, from the masterplan to the classroom. The first image comes from my 3ds Max and Corona scene; every other view was generated with AI from the original 3D model, each angle, mood and story chosen by me and finished in Photoshop so the building stays identical in every image.", "B8", [("14", "views"), ("1", "3D model"), ("4", "seasons and weathers")])
    o += pf([["B3"]], "From above: the campus inside its neighbourhood.", n="04", t="School Building")
    o += pf([["B9"]], "Rain on the courtyard, the same façade and columns as every other view.", n="04", t="School Building")
    o += pf([["B6", "B7"]], "Library and gym: the timber ceiling carried from room to room.", n="04", t="School Building")
    o += pf([["B5", "B13"]], "Entrance hall and the playground under snow.", n="04", t="School Building")
    o += pf([["B11", "B12"]], "The street side: same windows, same rhythm, other light.", n="04", t="School Building")
    o += pf([["B1", "B2", "B4", "B14"]], "More views of the campus.", n="04", t="School Building")
    # 05 Gondomar 2
    o += section_open("05", "Apartamentos Gondomar 2", "A dark-clad residential block softened by planting. Exteriors and interiors in one material palette.", "C1", [("18", "final images"), ("6", "exteriors"), ("12", "interiors")])
    o += pf([["C14"]], "The balcony: planting, furniture and evening light.", n="05", t="Gondomar 2")
    o += pf([["C5"]], "Living room, view over the valley.", n="05", t="Gondomar 2")
    o += pf([["C4", "C7", "C13"]], "Inside and outside, the same timber and the same light.", n="05", t="Gondomar 2")
    o += pf([["C16", "C11"]], "Façade details at eye level.", n="05", t="Gondomar 2")
    # 06 Gold Village
    o += section_open("06", "Gold Village", "Timber-clad balconies and dense planting outside, the same material palette inside.", "D9", [("10", "final images"), ("6", "exteriors"), ("4", "interiors")])
    o += pf([["D3", "D6", "D8"]], "Balconies, planting and everyday life.", n="06", t="Gold Village")
    o += pf([["D1", "D10"]], "Interiors in the same palette as the façade.", n="06", t="Gold Village")
    # 07 Duas Igrejas
    o += section_open("07", "Vivendas Duas Igrejas", "Terraced houses: front, garden, street and rooms share the same planting and the same late-afternoon light.", "A2", [("7", "final images"), ("4", "angles, one light")])
    o += pf([["A4"]], "The street.", n="07", t="Vivendas Duas Igrejas")
    o += pf([["A3", "A7"]], "Living room and the walk upstairs.", n="07", t="Vivendas Duas Igrejas")
    # 08 Cête
    o += pf([["E1"]], "Vivendas Cête · living room in soft overcast light.", n="08", t="Vivendas Cête")
    o += pf([["E6"]], "Vivendas Cête · a family coming home.", n="08", t="Vivendas Cête")
    return o
def process():
    steps = [("01", "3D", "Model, cameras, materials and light in 3ds Max and Corona. Geometry and camera are decided here."),
             ("02", "AI regeneration", "Only where it matters: mood, vegetation, people, story. Light can be kept or reworked. The architecture is never touched."),
             ("03", "Upscale", "My own workflows, up to 8K and beyond, every detail kept."),
             ("04", "Photoshop", "A long pass on every detail at full resolution, including the ones nobody will look for."),
             ("05", "Detail upscale", "A last pass on the fine detail."),
             ("06", "Final export", "Checked at 100%, consistent with every other image of the project.")]
    st = "".join(f'<div><div style="font-size:20pt;font-weight:300">{a}</div><h3 style="margin:1.5mm 0 1mm">{b}</h3><div class="s">{c}</div></div>' for a, b, c in steps)
    w, h = media_area(70)
    return page(row(["C2", "C6", "C8"], w, h)[0], f'<div style="display:grid;grid-template-columns:44mm 1fr;gap:8mm">{label("09", "How I work")}<div><div class="big" style="margin-bottom:4mm">Around 90% of my pipeline runs on free tools that I built, connected and documented myself.</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:5mm">{st}</div></div></div>', band_h=70)
def contact():
    pu = pathlib.Path("docs/cv-source/media/portrait.webp")
    if not pu.exists():
        pu = pathlib.Path("docs/cv-source/media/portrait.jpg")
    pim = Image.open(pu).convert("RGB"); pim.thumbnail((1400, 1400)); pf_ = OUT / "_img" / "portrait.jpg"; pf_.parent.mkdir(exist_ok=True); pim.save(pf_, "JPEG", quality=88)
    ph = PH - 2 * M - 20; pw = ph * pim.width / pim.height
    return (f'<section class="pg dk" style="display:grid;grid-template-columns:{pw:.1f}mm 1fr;gap:14mm;align-items:center;padding:{M + 10}mm {M + 6}mm">'
            f'<img src="{pf_.resolve().as_uri()}" style="width:{pw:.1f}mm;height:{ph:.1f}mm">'
            f'<div>{label("10", "Contact")}<h2 style="font-size:40pt;margin:3mm 0 6mm">Let’s talk.</h2>'
            f'<div style="font-size:10pt;line-height:1.5;max-width:150mm;color:#d8d5cd">I would welcome an art test, and I am happy to open my Corona scenes and walk you through the whole process on a call, from the first render to the final file.</div>'
            f'<div style="font-size:10pt;line-height:1.5;max-width:150mm;margin-top:5mm">Every project in full resolution: <a href="https://www.boundvisuals.com/" style="border-bottom:.5pt solid #777">boundvisuals.com</a><br>To know me better: <a href="https://www.boundvisuals.com/vitorhugo/" style="border-bottom:.5pt solid #777">boundvisuals.com/vitorhugo</a></div>'
            f'<div style="margin-top:8mm;font-size:7.6pt;line-height:1.7;color:#a9a69e">{CONTACT}</div></div></section>')

DOC = f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>Vítor Hugo · ArchViz Artist · MASSLAB</title><style>{CSS}
.lt p{{font-size:7.9pt;line-height:1.52;margin-bottom:2.2mm}}.qs{{columns:4;column-gap:7mm}}.q{{break-inside:avoid;margin-bottom:4mm;font-size:6.5pt;line-height:1.42}}.q p{{margin-bottom:1mm}}.q .w{{color:var(--mid);margin-top:1mm}}.q .w b{{display:block;color:var(--ink);font-weight:600}}
</style><body>{cover()}{letter()}{cv_pages()}{recos()}{portfolio()}{process()}{contact()}</body></html>"""

async def render():
    from playwright.async_api import async_playwright
    f = OUT / "masslab.html"; f.write_text(DOC, encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"]); pg = await b.new_page()
        await pg.goto(f.resolve().as_uri()); await pg.wait_for_timeout(1500)
        over = await pg.evaluate("""[...document.querySelectorAll('.pg')].map((s,i)=>[i+1,s.scrollHeight>s.clientHeight+2,s.scrollWidth>s.clientWidth+2]).filter(x=>x[1]||x[2])""")
        print("overflow pages:", over)
        await pg.pdf(path=str(OUT / "Vitor_Hugo_MASSLAB.pdf"), prefer_css_page_size=True, print_background=True); await b.close()
asyncio.run(render())
print("size MB", round((OUT / "Vitor_Hugo_MASSLAB.pdf").stat().st_size / 1e6, 2))
