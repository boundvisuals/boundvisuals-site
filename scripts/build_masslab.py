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
CT_E1 = P(CT, "5-exterior1_5-exterior1.jpg")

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
    hero = [fig(*DI_FRONT), fig(*GV_E2), fig(*SB_AIR)]
    strip = "".join(hero)
    exp = [
        ("Nov 2021 – today", "Founder &amp; ArchViz Artist", "Bound Visuals (my 3D brand) · self-employed · Penafiel, Portugal",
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
.top{{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:5mm}}h1{{font-size:27pt;line-height:1;font-weight:300}}.role{{font-family:V;font-size:11pt;margin-top:2.2mm}}
.ct{{text-align:right;font-size:8pt;line-height:1.55;color:var(--mid)}}.ct a{{border:0;color:var(--ink)}}
.strip{{display:grid;grid-template-columns:1.25fr 1.25fr 1fr;gap:2mm;margin:4mm 0 3mm;height:46mm}}.strip figure{{height:46mm;aspect-ratio:auto!important;overflow:hidden}}.strip img{{width:100%;height:100%;object-fit:cover;display:block}}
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
<div class="ct"><a href="mailto:{CV['email']}">{CV['email']}</a><br><a href="tel:{CV['phone'].replace(' ', '')}">{CV['phone']}</a><br>Penafiel, Portugal · Greater Porto<br><a href="{SITE}">boundvisuals.com/vitorhugo</a><br><a href="https://www.behance.net/{CV['behance']}">behance.net/{CV['behance']}</a></div></div>
<div class="strip">{strip}</div><div class="cap">Selected work: Vivendas Duas Igrejas, Gold Village, School Building. Full ArchViz portfolio attached; more at <a href="{SITE}">boundvisuals.com/vitorhugo</a>.</div>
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
    pages = []
    pages.append(f"""<div class="pl cover"><div class="cv-l"><div class="k">ArchViz portfolio · prepared for MASSLAB · Porto</div><h1>Vítor Hugo</h1><div class="sub">Storytelling is the last phase of your process. It is the phase I work in: images that make a decision taken with data easy to believe.</div>
<div class="ci"><a href="mailto:{CV['email']}">{CV['email']}</a> · <a href="tel:{CV['phone'].replace(' ', '')}">{CV['phone']}</a><br><a href="{SITE}">boundvisuals.com/vitorhugo</a> · <a href="https://www.behance.net/{CV['behance']}">behance.net/{CV['behance']}</a></div></div><div class="cv-r">{fig(*DI_FRONT, cls="c")}</div></div>""")
    pages.append(f"""<div class="pl intro"><div><div class="k">Numbers, not adjectives</div><h2>5 projects. 55 final images. 0 changes to the architecture.</h2><p class="lead">Every view of the same space matches every other view. When two images disagree, the weaker one goes back. Feed the strong, starve the weak.</p></div>
<div class="steps"><div><b>01 · 3D base</b><span>Model, camera and light in 3ds Max and Corona. Geometry, materials and facade colours are decided here and never change afterwards.</span></div>
<div><b>02 · Lock</b><span>A written list of what must not move (materials, planting, positions, light) is checked on every image of the project.</span></div>
<div><b>03 · Finish</b><span>People in everyday activity, vegetation, weather and mood are added with AI (ComfyUI, Flux, Nano Banana), then upscaled with SeedVR2 to full resolution.</span></div>
<div><b>04 · Check</b><span>Each image is reviewed at 100%. I would rather not publish than publish an inconsistency.</span></div></div></div>""")
    pages.append(proj("01 · Design for everyday life", "Vivendas Duas Igrejas", "Terraced houses · Penafiel · client: Space Emotions · 2023, reworked 2026",
        "Front, garden and street share the same planting, the same open lawn corridor and the same late-afternoon light, so three angles read as one place where people actually live.",
        "3D renders by me. AI for garden, people and light; facade, car and ground untouched. Final upscale with SeedVR2.", DI_FRONT, [DI_BACK, DI_STREET], "a"))
    pages.append(proj("02 · Designing public before private", "School Building", "School campus · aerial and ground views · 2026 · personal project",
        "A large-scale exercise: a whole campus seen from the air like a masterplan, then from the playground and inside the library, at the scale of the people who use it.",
        "One 3D hero render by me; the other views are built on clay renders from the same 3D model, so the geometry never drifts. Base model: SketchUp 3D Warehouse, author credited.", SB_AIR, [SB_E3, SB_LIB], "b"))
    pages.append(proj("03 · Calling for a sustainable and affordable living", "Gold Village", "Residential block · client: Dape · 2023, reworked 2026",
        "Apartment block with timber-clad balconies and planting. Exterior and interior views keep the same material palette and the same facade.",
        "3D renders by me. AI used to finish vegetation, people and atmosphere; architecture and materials untouched.", GV_E2, [GV_E3, GV_I1], "a"))
    pages.append(proj("04 · Unfolding nature", "Apartamentos Gondomar 2", "Residential building · client: Dape · 2024, reworked 2026",
        "A dark-clad block softened by planting. The planters and the Photinia balcony dividers are identical in every image of the set, outside and in.",
        "3D renders by me. AI for vegetation, light and people; every material kept as designed.", G2_E5, [G2_E1, G2_I3], "b"))
    pages.append(f"""<div class="pl endp"><div class="e1"><div class="k">05 · Vivendas Cête · terraced houses · 2023, reworked 2026</div>{fig(*CT_E1, cls="h")}<p class="cp">Client: Joaquim &amp; Sofia Barroso Imobiliária. 3D renders by me, AI finishing, architecture untouched.</p></div>
<div class="e2"><div class="k">What I would bring</div><h2>Competition images, in-house, on your deadlines.</h2><p>Luminous exteriors with people and planting, aerial masterplan views and interiors, coherent across a whole set. Happy to do an art test, or to walk you through the Corona scenes and process files behind these images.</p><div class="ci"><a href="mailto:{CV['email']}">{CV['email']}</a><br><a href="tel:{CV['phone'].replace(' ', '')}">{CV['phone']}</a><br><a href="{SITE}">boundvisuals.com/vitorhugo</a><br><a href="https://www.behance.net/{CV['behance']}">behance.net/{CV['behance']}</a></div></div></div>""")
    css = BASE + """@page{size:A4 landscape;margin:0}.pl{width:297mm;height:210mm;padding:12mm 13mm;overflow:hidden;page-break-after:always;display:grid}
h1{font-size:46pt;font-weight:300;line-height:1}h2{font-size:19pt;font-weight:500;line-height:1.12;margin:2mm 0 2mm}
figure{overflow:hidden;background:#fff}figure img{width:100%;height:100%;object-fit:contain;object-position:left top;display:block}
.cover{grid-template-columns:82mm 1fr;gap:9mm;align-items:center}.sub{font-family:V;font-weight:300;font-size:12.5pt;margin:5mm 0 8mm;line-height:1.4}.ci{font-size:8.5pt;line-height:1.7;color:var(--mid)}.ci a{color:var(--ink)}
.cv-r figure.c{width:100%;height:auto}
.intro{grid-template-columns:1fr 1.25fr;gap:14mm;align-content:center}.intro h2{font-size:27pt;font-weight:300;line-height:1.1}.lead{font-family:V;font-weight:300;font-size:12.5pt;line-height:1.4;margin-top:6mm;max-width:105mm}
.steps{display:grid;gap:6mm}.steps b{font-family:V;font-weight:600;font-size:11pt;display:block;margin-bottom:1mm}.steps span{font-size:9pt;color:#3b3a37}
.a,.b{grid-template-columns:60mm 1fr;gap:8mm}.side{display:flex;flex-direction:column}.side p{font-size:8.6pt;margin:2mm 0 4mm;color:#2c2b29}.meta{font-size:7.8pt;color:var(--mid)}.side .k{color:var(--acc)}
.ai{margin-top:auto;border-top:.5pt solid var(--ink);padding-top:2mm}.ai b{font-family:V;font-size:7pt;letter-spacing:.18em;text-transform:uppercase;color:var(--mid);display:block;margin-bottom:1mm}.ai span{font-size:8pt;line-height:1.45;color:#3b3a37}
.imgs{display:flex;flex-direction:column;gap:2.5mm;height:186mm}.imgs>figure.h{flex:1 1 auto;min-height:0;width:100%;aspect-ratio:auto!important}.rr{display:flex;gap:2.5mm;height:60mm}.rr figure{height:60mm}
.endp{grid-template-columns:1.7fr 1fr;gap:10mm;align-items:center}.e1{display:flex;flex-direction:column}.e1 figure.h{width:100%;height:auto}.e1 .k{margin-bottom:3mm}.cp{font-size:8pt;color:var(--mid);margin-top:2mm}.e2{align-self:end}.e2 p{font-size:9pt;margin:3mm 0 5mm}"""
    return f"<!doctype html><meta charset=utf-8><style>{css}</style>" + "".join(pages)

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
