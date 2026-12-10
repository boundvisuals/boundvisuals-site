"""MASSLAB application pack (ArchViz Artist, Porto): CV (2 p), ArchViz portfolio (A4 landscape), cover letter.
Usage: python scripts/build_masslab.py out   (HIRES_DIR=hires uses MEGA originals when present, else previews)
Facts only from docs/cv.yml, the project notes and what Vítor Hugo confirmed (10/12/2026): Max + Corona expert, Revit basic."""
import sys, os, pathlib, hashlib, html, yaml, asyncio
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
HIRES = pathlib.Path(os.environ.get("HIRES_DIR", "hires"))
MAXPX = int(os.environ.get("PDF_MAXPX", "3000")); Q = int(os.environ.get("PDF_JPGQ", "92"))
CV = yaml.safe_load(open("docs/cv.yml", encoding="utf-8"))
e = lambda s: html.escape(str(s or ""))
F = {w: pathlib.Path(f"scripts/fonts/VisbyCF-{n}.ttf").resolve().as_uri() for w, n in ((300, "Light"), (500, "Medium"), (600, "DemiBold"))}
INTER = {w: pathlib.Path(f"scripts/fonts/inter-latin-{w}-normal.woff2").resolve().as_uri() for w in (400, 500, 600)}
SITE = "https://www.boundvisuals.com/vitorhugo/"

# ---- images -------------------------------------------------------------------------------------
def _stem(rel):
    return "_".join(pathlib.Path(rel).with_suffix("").parts).replace(" ", "_")

def src(pid, prev):
    p = pathlib.Path("reports") / pid / "preview" / prev
    root = HIRES / pid
    if root.exists():
        for f in root.rglob("*"):
            if f.is_file() and _stem(f.relative_to(root)) == p.stem:
                return f
    return p

def img(pid, prev, maxpx=MAXPX):
    s = src(pid, prev); d = OUT / "_img"; d.mkdir(exist_ok=True)
    fn = d / (hashlib.sha1(f"{s}|{maxpx}|{Q}".encode()).hexdigest()[:16] + ".jpg")
    if not fn.exists():
        im = Image.open(s).convert("RGB")
        if max(im.size) > maxpx:
            k = maxpx / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        im.save(fn, "JPEG", quality=Q, subsampling=0, optimize=True)
    w, h = Image.open(fn).size
    return fn.resolve().as_uri(), w / h

def fig(pid, prev, cap="", cls=""):
    u, r = img(pid, prev)
    return f'<figure class="{cls}" style="aspect-ratio:{r:.4f}"><img src="{u}" alt="{e(cap)}"></figure>'

P = lambda *a: a  # (project id, preview filename)
DI = "vivendas-duas-igrejas"; GV = "gold-village"; G2 = "apartamentos-gondomar-2"; SB = "school-building"; CT = "vivendas-cete"
DI_FRONT = P(DI, "root_1_-_Front___webp_+_Seedvr2_bravo.jpg"); DI_BACK = P(DI, "root_2_-_Back_webp_+_Seedvr2_bravo.jpg")
DI_STREET = P(DI, "root_4_-_exterior_frente_webp.jpg"); DI_INT = P(DI, "root_3-interior1_webp.jpg")
GV_E2 = P(GV, "2_-_exterior2_2-exterior2.jpg"); GV_E3 = P(GV, "3_-_exterior3_3_exterior3.jpg"); GV_E1 = P(GV, "1_-_exterior1_1-exterior1.jpg"); GV_I1 = P(GV, "8_-_interior1_8-interior1.jpg")
G2_E5 = P(G2, "5_-_Exterior5_5-exterior5_edit_0001.jpg"); G2_E1 = P(G2, "1_-_Exterior1_1-exterior1_edit_0001.jpg"); G2_I3 = P(G2, "10_-_Interior_3_10-interior3_edit_0001.jpg")
SB_AIR = P(SB, "Renders_finais_5-exterior11_edit_0001.jpg"); SB_E3 = P(SB, "Renders_finais_6-exterior3_edit_0001.jpg"); SB_LIB = P(SB, "Renders_finais_14-interior3_edit_0001.jpg"); SB_E1 = P(SB, "Renders_finais_1-exterior1.jpg")
CT_E1 = P(CT, "5-exterior1_5-exterior1.jpg"); CT_E2 = P(CT, "6-exterior2_6-exterior2.jpg"); CT_I1 = P(CT, "1-interior1_ComfyUI_temp_xhdjb_00001_edit_+_SeedVR2_Gen2Tiles_Refine_v4_AUTO_EDIT.jpg"); CT_I2 = P(CT, "2-interior2_2-interior2.jpg")
DI_BED = P(DI, "root_6-interior3_webp.jpg"); DI_STAIR = P(DI, "root_7-interior4_webp.jpg")
GV_BED = P(GV, "10_-_interior3_10-interior3.jpg"); GV_I2 = P(GV, "9_-_interior2_9-interior2.jpg")
G2_BED = P(G2, "19_-_Interior_12_19-interior12_0001.jpg"); G2_E4 = P(G2, "4_-_Exterior4_4-exterior4_0001.jpg"); G2_I7 = P(G2, "14_-_Interior_7_14-interior7_edit_0001.jpg")
SB_GYM = P(SB, "Renders_finais_16-interior5_Edit_0001.jpg"); SB_CLASS = P(SB, "Renders_finais_12-interior1_edit_0001.jpg"); SB_E2 = P(SB, "Renders_finais_2-exterior2_edit_0001.jpg"); SB_SNOW = P(SB, "Renders_finais_8-exterior6_edit_0001.jpg")
def rows2(items, width, avail, gap=2.2):
    """Detail page: 1 or 2 justified rows (never cropped), whichever shows the images bigger, fitted to the available height."""
    rs = [img(*x)[1] for x in items]
    best = None
    for k in ([len(items)] + ([ (len(items) + 1) // 2 ] if len(items) >= 3 else [])):
        groups = [rs[:k], rs[k:]] if k < len(items) else [rs]
        hs = [(width - gap * (len(g) - 1)) / sum(g) for g in groups]
        tot = sum(hs) + gap * (len(hs) - 1)
        f = min(1.0, avail / tot)
        score = sum(h * f * h * f * sum(g) for h, g in zip(hs, groups))
        if not best or score > best[0]:
            best = (score, k, [h * f for h in hs])
    _, k, hs = best
    out = ""; i = 0
    for gi, h in enumerate(hs):
        part = items[i:i + (k if gi == 0 else len(items))]; i += len(part)
        out += '<div class="jr" style="gap:%smm;margin-bottom:%smm">' % (gap, gap) + "".join(f'<img src="{img(*x)[0]}" style="height:{h:.2f}mm;width:{h * img(*x)[1]:.2f}mm">' for x in part) + "</div>"
    return f'<div class="rws">{out}</div>'
def justify(items, width, maxh, gap=2.2):
    """One row of images, never cropped: same height, total width = width (mm), height capped at maxh."""
    rs = [img(*x)[1] for x in items]
    h = min(maxh, (width - gap * (len(items) - 1)) / sum(rs))
    out = "".join(f'<img src="{img(*x)[0]}" style="height:{h:.2f}mm;width:{h * r:.2f}mm">' for x, r in zip(items, rs))
    return f'<div class="jr" style="gap:{gap}mm">{out}</div>', h

BASE = f"""
@font-face{{font-family:V;font-weight:300;src:url({F[300]})}}@font-face{{font-family:V;font-weight:500;src:url({F[500]})}}@font-face{{font-family:V;font-weight:600;src:url({F[600]})}}
@font-face{{font-family:I;font-weight:400;src:url({INTER[400]})}}@font-face{{font-family:I;font-weight:500;src:url({INTER[500]})}}@font-face{{font-family:I;font-weight:600;src:url({INTER[600]})}}
:root{{--ink:#0b0c0c;--mid:#6f6c66;--warm:#c5c1b7;--lt:#e5e5e3;--acc:#8a6f3c}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font-family:I,sans-serif;color:var(--ink);font-size:9.2pt;line-height:1.5;background:#fff}}
a{{color:inherit;text-decoration:none;border-bottom:.4pt solid var(--warm)}}
h1,h2,h3,.v{{font-family:V,sans-serif;font-weight:500;letter-spacing:-.01em}}
.k{{font-family:V;font-weight:500;font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:var(--mid)}}
"""

# ---- CV (A4 portrait, 2 pages) -------------------------------------------------------------------
def cv_html():
    strip, _ = justify([DI_FRONT, GV_E2, SB_AIR], 180, 60)
    exp = [
        ("Nov 2021 – today", "Founder &amp; ArchViz Artist", "Bound Visuals (my 3D brand) · self-employed · Portugal",
         ["Photoreal architectural stills for residential and commercial schemes, in 3ds Max and Corona: lighting, materials, composition, post.",
          "Reworked and finished 5 residential and mixed-use projects in 2026 (about 50 final images): same architecture, same materials in every view.",
          "Large-scale work: aerial and master-plan views of a school campus, with consistent geometry from every angle, built from clay renders.",
          "AI as a finishing layer, never a replacement: ComfyUI, SeedVR2 upscaling, Nano Banana and Flux for people, vegetation, weather and mood, with the 3D geometry locked.",
          "Worked with studios and architecture offices on tight deadlines; versioned deliveries, organised asset libraries."]),
        ("Feb 2024 – today", "Performance Ads Designer", "GrowthHit · full-time · remote, Seattle",
         ["Static, motion and AI-generated video creatives for Meta, LinkedIn, Reddit and Google; weekly creative sprints with strict brand consistency.",
          "Built automated creative workflows that raised production speed without lowering the standard."]),
        ("Nov 2021 – Mar 2023", "Co-founder, Multimedia &amp; Web Designer", "Maionese Design · full-time · Portugal",
         ["Brand identities, websites, photo and video for small businesses; client briefs through to delivery."]),
        ("2011 – 2017", "HVAC Technician", "Climafiel and freelance · Portugal",
         ["Six years installing and maintaining air-conditioning, ventilation and heating systems: where I learned how buildings are put together."]),
    ]
    jobs = "".join(f'<div class="job"><div class="jd">{d}</div><div><h3>{r}</h3><div class="org">{o}</div><ul>{"".join(f"<li>{b}</li>" for b in bl)}</ul></div></div>' for d, r, o, bl in exp)
    match = [("3ds Max · Corona Renderer", "Expert. Daily tools since 2021 (Domestika course, then years of client work)."),
             ("Revit", "Basic. I work from the model and plans the architects send."),
             ("AI", "A real plus: ComfyUI workflows, SeedVR2, Nano Banana, Flux. Used for finishing, with geometry and materials locked."),
             ("Post-production", "Photoshop, colour management, retouch; Unreal Engine for interactive previews."),
             ("Method", "I check every image at full size and document every project from brief to delivery.")]
    mt = "".join(f'<div class="m"><b>{a}</b><span>{b}</span></div>' for a, b in match)
    edu = "".join(f'<div class="ed"><b>{e(x["course"])}</b><span>{e(x["school"])} · {e(x["dates"])}</span></div>' for x in CV["education"])
    crs = '<div class="ed"><b>Architectural Visualization | 3ds Max and Corona Renderer</b><span>Domestika · Oct 2021</span></div><div class="ed"><b>Unlocking Unreal</b><span>Ander Alencar · Sep 2022</span></div>'
    return f"""<!doctype html><meta charset=utf-8><style>{BASE}
@page{{size:A4;margin:0}}.pg{{width:210mm;height:297mm;padding:14mm 15mm 12mm;position:relative;overflow:hidden;page-break-after:always}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;margin:-14mm -15mm 5mm;padding:14mm 15mm 7mm;background:#0b0c0c;color:#e5e5e3}}.top .ct,.top .ct a{{color:#cfcdc7}}.top .k{{color:var(--warm)}}h1{{font-size:40pt;line-height:.95;font-weight:300;letter-spacing:-.02em}}.role{{font-family:V;font-size:11pt;margin-top:2.2mm}}
.ct{{text-align:right;font-size:8pt;line-height:1.55;color:var(--mid)}}.ct a{{border:0;color:var(--ink)}}
.jr{{display:flex;margin:4mm 0 3mm}}.jr img{{display:block;border-radius:1mm}}
.cap{{font-size:7pt;color:var(--mid);margin-bottom:4mm}}.cap a{{color:var(--ink)}}
section{{margin-top:5mm}}h2{{font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:var(--mid);margin-bottom:2.5mm;font-weight:500;border-top:.5pt solid var(--ink);padding-top:2mm}}
.pr p{{margin-bottom:2mm;max-width:172mm}}.pr p:first-child{{font-family:V;font-size:11.5pt;line-height:1.4;font-weight:300}}
.mm{{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm 8mm}}.m b{{display:block;font-family:V;font-weight:600;font-size:8.6pt}}.m span{{color:#3b3a37;font-size:8.4pt}}
.job{{display:grid;grid-template-columns:30mm 1fr;gap:3mm;margin-bottom:3.6mm}}.jd{{font-size:7.8pt;color:var(--mid);padding-top:1mm}}.job h3{{font-size:10.4pt}}.org{{font-size:8pt;color:var(--mid);margin-bottom:1mm}}
.job ul{{margin-left:3.6mm}}.job li{{margin-bottom:.8mm;font-size:8.6pt}}
.cols{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8mm}}.ed{{margin-bottom:1.6mm;font-size:8.2pt}}.ed b{{display:block;font-weight:600}}.ed span{{color:var(--mid)}}
.tl b{{font-weight:600}}.tl{{font-size:8.2pt;margin-bottom:1.4mm}}.tl span{{color:#3b3a37;display:block}}
.foot{{position:absolute;left:15mm;right:15mm;bottom:8mm;font-size:7pt;color:var(--mid);display:flex;justify-content:space-between}}</style>
<div class="pg"><div class="top"><div><div class="k">Curriculum vitae · ArchViz Artist · MASSLAB</div><h1>Vítor Hugo</h1><div class="role">ArchViz Artist · 3ds Max &amp; Corona · AI-assisted finishing</div></div>
<div class="ct"><a href="mailto:{CV['email']}">{CV['email']}</a><br><a href="tel:{CV['phone'].replace(' ', '')}">{CV['phone']}</a><br>Póvoa de Varzim · Greater Porto, Portugal<br><a href="{SITE}">boundvisuals.com/vitorhugo</a><br><a href="https://www.behance.net/{CV['behance']}">behance.net/{CV['behance']}</a></div></div>
{strip}<div class="cap">Selected work: Vivendas Duas Igrejas, Gold Village, School Building. Full ArchViz portfolio attached; more at <a href="{SITE}">boundvisuals.com/vitorhugo</a>.</div>
<section><h2>Profile</h2><div class="pr"><p>I turn architecture into images people believe. Six years as an HVAC technician taught me how buildings are really put together; since 2021 I have been rendering them in 3ds Max and Corona, and I can’t leave a detail alone.</p>
<p>I check every image at full size, I keep the architecture and the materials exactly as designed, and I use AI the way a studio uses post-production: to finish, not to invent. Storytelling is the last phase of an architecture process; that is where I work, and I would like to do it inside a team that measures everything, as MASSLAB does.</p></div></section>
<section><h2>What the role asks, what I bring</h2><div class="mm">{mt}</div></section>
<section><h2>Experience</h2>{jobs.split('<div class="job">')[1] and '<div class="job">' + '<div class="job">'.join(jobs.split('<div class="job">')[1:2])}</section>
<div class="foot"><span>Vítor Hugo · CV for MASSLAB</span><span>1 / 2</span></div></div>
<div class="pg"><section style="margin-top:0"><h2>Experience (continued)</h2>{'<div class="job">' + '<div class="job">'.join(jobs.split('<div class="job">')[2:])}</section>
<section><h2>Tools</h2><div class="cols"><div class="tl"><b>3D &amp; render</b><span>3ds Max · Corona Renderer · Unreal Engine · Blender (basic: Revit)</span></div><div class="tl"><b>AI finishing</b><span>ComfyUI · SeedVR2 · Flux · Nano Banana · GPT Image · Magnific · Topaz</span></div><div class="tl"><b>Post &amp; delivery</b><span>Photoshop · Lightroom · Illustrator · InDesign · Premiere Pro · After Effects</span></div></div></section>
<section><h2>Education and courses</h2><div class="cols"><div>{edu}</div><div>{crs}</div><div><div class="ed"><b>Languages</b><span>Portuguese (native) · English (fluent, C2) · French (intermediate) · Spanish (intermediate) · German (basic)</span></div></div></div></section>
<section><h2>Recommendations</h2>{reco()}</section>
<section><h2>Links</h2><div class="tl"><span><a href="{SITE}">boundvisuals.com/vitorhugo</a> · <a href="https://www.boundvisuals.com/">boundvisuals.com</a> (my 3D brand) · <a href="https://www.linkedin.com/in/{CV['linkedin']}">linkedin.com/in/{CV['linkedin']}</a> · <a href="https://www.behance.net/{CV['behance']}">behance.net/{CV['behance']}</a></span></div></section>
<div class="foot"><span>Vítor Hugo · CV for MASSLAB</span><span>2 / 2</span></div></div>"""

def reco():
    rs = CV["recommendations"]
    pick = [r for r in rs if "Jordan" in r["who"]][:1] + [r for r in rs if "Jordan" not in r["who"]][:1]
    out = ""
    for r in pick:
        t = str(r["text"]).split("\n\n")[0]
        out += f'<p style="margin-bottom:2mm;font-size:8.4pt"><i>{e(t)}</i> <b>{e(r["who"])}</b> <span style="color:var(--mid)">· {e(r["role"])}</span></p>'
    return out + f'<p style="font-size:7.6pt;color:var(--mid)">{len(rs)} recommendations on LinkedIn, full text at <a href="{SITE}">boundvisuals.com/vitorhugo</a>.</p>'

# ---- Portfolio (A4 landscape) -------------------------------------------------------------------
def proj(num, title, meta, text, ai, hero, rest, layout):
    r = "".join(fig(*x, cls="r") for x in rest)
    return f"""<div class="pl {layout}"><div class="side"><div class="k">{num}</div><h2>{title}</h2><div class="meta">{meta}</div><p>{text}</p><div class="ai"><b>3D / AI</b><span>{ai}</span></div></div><div class="imgs">{fig(*hero, cls="h")}<div class="rr">{r}</div></div></div>"""

def portfolio_html():
    pg = []
    ct = (f'<a href="mailto:{CV["email"]}">{CV["email"]}</a><a href="tel:{CV["phone"].replace(" ", "")}">{CV["phone"]}</a>'
          f'<a href="{SITE}">boundvisuals.com/vitorhugo</a><a href="https://www.behance.net/{CV["behance"]}">behance.net/{CV["behance"]}</a>')
    hu, hr = img(*DI_BACK)
    pg.append(f"""<div class="pl dark cover"><img class="bleed" src="{hu}" style="height:{297 / hr:.2f}mm"><div class="band"><div><div class="k">ArchViz portfolio · for MASSLAB · Porto · 2026</div><h1>Vítor Hugo</h1></div><div class="ctl">{ct}</div></div></div>""")
    pg.append(f"""<div class="pl man"><div class="k">00 · Storytelling</div><p class="big">Storytelling is the last phase of your process.<br><b>It is the phase I work in.</b></p>
<div class="nums"><div><span>5</span>projects</div><div><span>55</span>final images</div><div><span>0</span>changes to the architecture</div></div>
<p class="foot">Images that make a decision taken with data easy to believe, for someone who is not an architect. Numbers, not adjectives.</p></div>""")
    def project(n, theme, name, meta, text, ai, hero, rest, stats):
        u, r = img(*hero)
        hh = min(150.0, 271 / r)
        hw = hh * r
        row = rows2(rest, 271, 146)
        st = "".join(f"<div><span>{a}</span>{b}</div>" for a, b in stats)
        pg.append(f"""<div class="pl dark hero"><div class="k acc">{n} · {theme}</div><img class="hi" src="{u}" style="height:{hh:.2f}mm;width:{hw:.2f}mm"><div class="hb"><h2>{name}</h2><p>{text}</p><div class="meta">{meta}</div></div></div>""")
        pg.append(f"""<div class="pl det"><div class="dh"><div class="k">{n} · {name}</div><div class="st">{st}</div></div>{row}<div class="ai"><b>What is mine · what is AI</b><span>{ai}</span></div></div>""")
    project("01", "Design for everyday life", "Vivendas Duas Igrejas", "Terraced houses · Penafiel · client: Space Emotions · 2023, reworked 2026",
            "Front, garden, street and rooms share the same planting, the same open lawn corridor and the same late-afternoon light: one place where people actually live.",
            "3D renders by me in 3ds Max and Corona. AI for garden, people and light; facade, car and ground untouched. Final upscale with SeedVR2.",
            DI_FRONT, [DI_STREET, DI_INT, DI_BED, DI_STAIR], [("7", "final images"), ("4", "angles, one light"), ("1", "planting plan in every view")])
    project("02", "Designing public before private", "School Building", "School campus · aerial and ground views · 2026 · personal project",
            "A whole campus seen from above like a masterplan, then at the scale of the children who use it: playground, library, gym, classroom, in every season.",
            "One 3D hero render by me; every other view is built on clay renders from the same 3D model, so the geometry never drifts. Base model: SketchUp 3D Warehouse, author credited.",
            SB_AIR, [SB_E3, SB_LIB, SB_GYM, SB_SNOW], [("14", "final images"), ("2", "aerial masterplan views"), ("4", "seasons and weathers")])
    project("03", "Calling for a sustainable and affordable living", "Gold Village", "Residential block · client: Dape · 2023, reworked 2026",
            "Timber-clad balconies and planting outside, the same material palette inside. Ten images, one building.",
            "3D renders by me. AI used to finish vegetation, people and atmosphere; architecture and materials untouched.",
            GV_E2, [GV_E3, GV_E1, GV_I1, GV_BED], [("10", "final images"), ("6", "exteriors"), ("4", "interiors")])
    project("04", "Unfolding nature", "Apartamentos Gondomar 2", "Residential building · client: Dape · 2024, reworked 2026",
            "A dark-clad block softened by planting. Planters and Photinia balcony dividers are identical in every image of the set, outside and in.",
            "3D renders by me. AI for vegetation, light and people; every material kept as designed.",
            G2_E5, [G2_E1, G2_E4, G2_I3, G2_BED], [("18", "final images"), ("6", "exteriors"), ("12", "interiors")])
    project("05", "Design for everyday life", "Vivendas Cête", "Terraced houses · client: Joaquim & Sofia Barroso Imobiliária · 2023, reworked 2026",
            "An overcast street, a family coming home, and the same light carried into the living room and up the stairs.",
            "3D renders by me. AI finishing; architecture untouched.",
            CT_E1, [CT_E2, CT_I1, CT_I2], [("6", "final images"), ("2", "exteriors"), ("4", "interiors")])
    pg.append("""<div class="pl meth"><div class="k">06 · How I work</div><p class="big">The architecture is decided in 3D.<br><b>AI only finishes what the model already says.</b></p><div class="steps">
<div><i>01</i><b>3D base</b><span>Model, camera and light in 3ds Max and Corona. Geometry, materials and facade colours are fixed here.</span></div>
<div><i>02</i><b>Lock</b><span>A written list of what must not move, checked on every image of the project.</span></div>
<div><i>03</i><b>Finish</b><span>People in everyday activity, planting, weather and mood with ComfyUI, Flux and Nano Banana; SeedVR2 to full resolution.</span></div>
<div><i>04</i><b>Check</b><span>Every image at 100%. Feed the strong, starve the weak: when two views disagree, the weaker one goes back.</span></div></div></div>""")
    pu = (pathlib.Path("docs/cv-source/media/portrait.webp") if pathlib.Path("docs/cv-source/media/portrait.webp").exists() else pathlib.Path("docs/cv-source/media/portrait.jpg"))
    pim = Image.open(pu).convert("RGB"); pim.thumbnail((1400, 1400)); pf = OUT / "_img" / "portrait.jpg"; pf.parent.mkdir(exist_ok=True); pim.save(pf, "JPEG", quality=92)
    pg.append(f"""<div class="pl dark end"><img class="pt" src="{pf.resolve().as_uri()}"><div class="ee"><div class="k acc">07 · Contact</div><h1>Let’s talk.</h1><p>Competition images, in-house, on your deadlines. I would welcome an art test, and the chance to walk you through the Corona scenes behind these images.</p><div class="ctl">{ct}</div></div></div>""")
    css = BASE + r"""@page{size:A4 landscape;margin:0}
.pl{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;padding:13mm}
.dark{background:#0b0c0c;color:#e5e5e3}.dark a{color:#e5e5e3;border-color:#555}.k{font-size:6.8pt}.acc{color:var(--warm)}
h1{font-family:V;font-weight:300;font-size:64pt;line-height:.95;letter-spacing:-.025em}h2{font-family:V;font-weight:300;font-size:30pt;line-height:1;letter-spacing:-.02em}
.cover{padding:0}.cover .bleed{display:block;width:297mm}.cover .band{position:absolute;left:13mm;right:13mm;bottom:10mm;display:flex;justify-content:space-between;align-items:flex-end}.cover .k{margin-bottom:3mm;color:var(--warm)}
.ctl{display:flex;flex-direction:column;gap:1.2mm;font-size:8pt;text-align:right}.ctl a{border:0}
.man,.meth{display:flex;flex-direction:column;justify-content:space-between}.big{font-family:V;font-weight:300;font-size:30pt;line-height:1.12;letter-spacing:-.015em;max-width:250mm;margin-top:8mm}.big b{font-weight:600}
.nums{display:grid;grid-template-columns:repeat(3,1fr);border-top:.6pt solid var(--ink)}.nums div{padding-top:4mm;font-size:9pt;color:var(--mid)}.nums span{display:block;font-family:V;font-weight:300;font-size:78pt;line-height:1;color:var(--ink);letter-spacing:-.04em}
.foot{font-size:9pt;color:var(--mid);max-width:150mm}
.hero{display:flex;flex-direction:column;justify-content:space-between}.hero .hi{display:block;margin:3mm auto 0}.hb{display:grid;grid-template-columns:1fr 1.2fr .8fr;gap:8mm;align-items:end}.hb p{font-size:9pt;line-height:1.5;color:#cfcdc7}.hb .meta{font-size:7.6pt;color:#8d8a84;text-align:right}
.det{display:flex;flex-direction:column;justify-content:space-between;background:#f6f5f2}.dh{display:flex;justify-content:space-between;align-items:flex-start}.st{display:flex;gap:9mm}.st div{font-size:7.4pt;color:var(--mid);text-align:right}.st span{display:block;font-family:V;font-weight:300;font-size:26pt;line-height:1;color:var(--ink)}
.jr{display:flex;justify-content:center}.jr img{display:block;border-radius:1mm}
.ai{display:grid;grid-template-columns:52mm 1fr;border-top:.6pt solid var(--ink);padding-top:2.5mm}.ai b{font-family:V;font-weight:500;font-size:7pt;letter-spacing:.18em;text-transform:uppercase;color:var(--mid)}.ai span{font-size:8.4pt}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm}.steps div{border-top:.6pt solid var(--ink);padding-top:3mm}.steps i{display:block;font-style:normal;font-family:V;font-weight:300;font-size:30pt;line-height:1;margin-bottom:3mm}.steps b{display:block;font-family:V;font-weight:600;font-size:11pt;margin-bottom:1.5mm}.steps span{font-size:8.6pt;color:#3b3a37}
.end{display:grid;grid-template-columns:95mm 1fr;gap:14mm;align-items:end}.end .pt{width:95mm;height:auto;display:block;filter:grayscale(1)}.end p{font-size:10pt;color:#cfcdc7;max-width:120mm;margin:5mm 0 8mm}.end .ctl{text-align:left}"""
    return f"<!doctype html><meta charset=utf-8><style>{css}</style>" + "".join(pg)

# ---- Cover letter -------------------------------------------------------------------------------
LETTER = [
 "Dear MASSLAB team,",
 "I am applying for the ArchViz Artist position in Porto. I read MASS DIRECTION from start to finish, and one line stayed with me: numbers, not adjectives. So, facts first.",
 "I work in 3ds Max and Corona every day, at expert level, and I have basic Revit knowledge: I am used to receiving models and plans from architects and turning them into images without touching the design. In 2026 I reworked five residential projects, 55 final images, with one rule: the architecture and the materials never change, and every view of a space matches every other view. My School Building project goes further, with aerial masterplan views and ground-level images of a whole campus, all built on clay renders from one 3D model so the geometry never drifts.",
 "Your process ends with storytelling, and that is the phase I work in: the image that makes a decision taken with data easy to believe for someone who is not an architect. Your projects ask for exactly the images I like making: luminous exteriors with people in everyday life, dense planting, public space at eye level, and masterplans seen from above. ADRO, the ETAR in Bragança and the Barrosinha masterplan are the kind of work I would love to help tell.",
 "AI, for me, is a finishing tool and not a shortcut. Geometry, camera and light are decided in 3D; ComfyUI, Flux and Nano Banana finish people, vegetation, weather and mood; SeedVR2 takes everything to full resolution; and each image is checked at 100%. I iterate quickly, keep the strongest version and drop the rest, which I suspect fits a studio that feeds the strong and starves the weak.",
 "Before 3D I spent six years as an HVAC technician, inside the buildings that architects draw. It is why I ask how a space is built before I decide how to light it. Today I also work as a performance ads designer on weekly deadlines, so competition timings do not scare me.",
 "I would welcome an art test, and the chance to show you the Corona scenes behind these images. My portfolio is attached and online at boundvisuals.com/vitorhugo.",
 "With thanks,",
]

def letter_html():
    body = "".join(f"<p>{e(x)}</p>" for x in LETTER)
    return f"""<!doctype html><meta charset=utf-8><style>{BASE}@page{{size:A4;margin:0}}.pg{{width:210mm;height:297mm;padding:22mm 24mm}}
h1{{font-size:24pt;font-weight:300}}.hd{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:.5pt solid var(--ink);padding-bottom:5mm;margin-bottom:12mm}}
.ct{{font-size:8pt;text-align:right;color:var(--mid);line-height:1.6}}.ct a{{border:0;color:var(--ink)}}p{{margin-bottom:3.6mm;font-size:9.6pt;line-height:1.58;max-width:155mm}}.sg{{font-family:V;font-size:15pt;font-weight:300;margin-top:8mm}}</style>
<div class="pg"><div class="hd"><div><div class="k">Cover letter · ArchViz Artist · MASSLAB Porto</div><h1>Vítor Hugo</h1></div><div class="ct"><a href="mailto:{CV['email']}">{CV['email']}</a><br>{CV['phone']}<br><a href="{SITE}">boundvisuals.com/vitorhugo</a></div></div>{body}<div class="sg">Vítor Hugo</div></div>"""

# ---- render -------------------------------------------------------------------------------------
async def render(items):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for name, h in items:
            f = OUT / (name + ".html"); f.write_text(h, encoding="utf-8")
            pg = await b.new_page(); await pg.goto(f.resolve().as_uri()); await pg.wait_for_timeout(600)
            await pg.pdf(path=str(OUT / (name + ".pdf")), prefer_css_page_size=True, print_background=True); await pg.close()
        await b.close()

asyncio.run(render([("Vitor_Hugo_CV_MASSLAB", cv_html()), ("Vitor_Hugo_Portfolio_ArchViz_MASSLAB", portfolio_html()), ("Vitor_Hugo_Carta_MASSLAB_EN", letter_html())]))
print("done")
