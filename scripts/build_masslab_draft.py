"""MASSLAB draft v4: letter + CV (direction A, Visby only) + all recommendations, merged with the existing portfolio pages.
Usage: python scripts/build_masslab_draft.py out portfolio.pdf"""
import sys, pathlib, html, yaml, asyncio, subprocess
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True); PORT = sys.argv[2]
CV = yaml.safe_load(open("docs/cv.yml", encoding="utf-8"))
e = lambda s: html.escape(str(s or ""))
F = {w: pathlib.Path(f"scripts/fonts/VisbyCF-{n}.ttf").resolve().as_uri() for w, n in ((300, "Light"), (500, "Medium"), (600, "DemiBold"))}
BASE = f"""@font-face{{font-family:V;font-weight:300;src:url({F[300]})}}@font-face{{font-family:V;font-weight:500;src:url({F[500]})}}@font-face{{font-family:V;font-weight:600;src:url({F[600]})}}
:root{{--ink:#0b0c0c;--mid:#77746d;--rule:#c9c6bd}}*{{box-sizing:border-box;margin:0;padding:0}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font-family:V,sans-serif;font-weight:500;color:var(--ink);font-size:8.6pt;line-height:1.5;background:#fff}}a{{color:inherit;text-decoration:none;border-bottom:.4pt solid var(--rule)}}
@page{{size:A4;margin:0}}.pg{{width:210mm;height:297mm;padding:16mm 17mm 12mm;position:relative;overflow:hidden;page-break-after:always}}
.k{{font-size:6.8pt;letter-spacing:.2em;text-transform:uppercase;color:var(--mid)}}.foot{{position:absolute;left:17mm;right:17mm;bottom:8mm;font-size:6.8pt;color:var(--mid);display:flex;justify-content:space-between}}"""
SITE = "boundvisuals.com"
LETTER = [
 "Dear MASSLAB team,",
 "I am applying for the ArchViz Artist position in Porto. I read MASS DIRECTION from start to finish, and one line stayed with me: numbers, not adjectives. So, facts first.",
 "I have been rendering architecture since 2017. Today I work in 3ds Max and Corona at expert level, and I have always worked next to architects who use Revit and ArchiCAD, so I know what to take from those models and what to leave alone. In 2026 I finished five residential projects, 55 final images, with one rule: the architecture and the materials never change, and every view of a space matches every other view. My School Building project goes further, with aerial masterplan views and ground-level images of a whole campus, all built on clay renders from one 3D model so the geometry never drifts.",
 "Your process ends with storytelling, and that is the phase I work in: the image that makes a decision taken with data easy to believe for someone who is not an architect. Your projects ask for exactly the images I like making: luminous exteriors with people in everyday life, dense planting, public space at eye level, and masterplans seen from above. ADRO, the ETAR in Bragança and the Barrosinha masterplan are the kind of work I would love to help tell.",
 "AI, for me, is part of the craft and not a shortcut. Geometry, camera and light are decided in 3D. From there I use workflows I built myself, in ComfyUI and beyond: people enhancement, massive upscales that keep every detail intact, and a written method that keeps every image of a project consistent with the others. Then comes Photoshop at full resolution for all the details, a last upscale and the final export. Each image is checked at 100%. I iterate quickly, keep the strongest version and drop the rest, which I suspect fits a studio that feeds the strong and starves the weak.",
 "Before 3D I spent years as an HVAC technician, inside the buildings that architects draw. It is why I ask how a space is built before I decide how to light it.",
 "I would welcome an art test, and the chance to show you the Corona scenes behind these images. My work is attached and, in full resolution, at boundvisuals.com. If you want to know me even better, visit boundvisuals.com/vitorhugo.",
 "With thanks,",
]
def letter():
    body = "".join(f"<p>{e(x)}</p>" for x in LETTER)
    return f"""<!doctype html><meta charset=utf-8><style>{BASE}.hd{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:.5pt solid var(--ink);padding-bottom:5mm;margin-bottom:11mm}}
h1{{font-size:26pt;font-weight:300;letter-spacing:-.02em;line-height:1}}.ct{{font-size:7.6pt;text-align:right;color:var(--mid);line-height:1.6}}p{{margin-bottom:3.4mm;font-size:9.4pt;line-height:1.6;max-width:158mm;font-weight:500}}.sg{{font-size:15pt;font-weight:300;margin-top:7mm}}</style>
<div class="pg" style="padding:22mm 24mm"><div class="hd"><div><div class="k" style="margin-bottom:3mm">Cover letter · ArchViz Artist · MASSLAB Porto</div><h1>Vítor Hugo</h1></div>
<div class="ct">vitorhugobs@hotmail.com<br>+351 913 215 170<br>Póvoa de Varzim, Porto, Portugal<br><a href="https://www.boundvisuals.com/">boundvisuals.com</a></div></div>{body}<div class="sg">Vítor Hugo</div></div>"""
EXP = [
 ("2021", "now", "Founder and ArchViz Artist", "Bound Visuals, my 3D brand · Self-employed · Portugal", [
   "Photoreal architectural stills, exteriors and interiors, residential and commercial, in 3ds Max and Corona: lighting, materials, composition and post.",
   "2026: five residential and mixed-use projects, 55 final images, architecture and materials identical in every view.",
   "A school campus in aerial, master-plan and ground-level views, built on clay renders from a single 3D model.",
   "Own workflows in ComfyUI: people enhancement, massive upscales with every detail intact, and a written method for consistency between images.",
   "Photoshop at full resolution for every detail. Unreal Engine for interactive previews.",
   "Work with studios and architecture offices on tight deadlines; versioned deliveries and organised asset libraries."]),
 ("2024", "now", "Performance Ads Designer", "GrowthHit · Full-time · Remote, Seattle", [
   "Static, motion and AI-generated video creatives for Meta, LinkedIn, Reddit and Google; weekly sprints with strict brand consistency.",
   "Automated creative workflows that raised production speed without lowering the standard."]),
 ("2021", "2023", "Co-founder, Multimedia and Web Designer", "Maionese Design · Full-time · Portugal", [
   "Branding, websites, photo and video for small businesses, from brief to delivery; creative direction and project management."]),
 ("2019", "2021", "Multimedia and Web Designer", "Anca Design Studio · Internship from March 2019, then full-time · Portugal", [
   "Architectural 3D visualization projects and advanced image editing, beside photography of architecture, interiors and products.",
   "Video, web and branding for campaigns and digital content; the team's multi-tool player."]),
 ("2017", "2019", "Freelance: multimedia, web and 3D", "Portugal", [
   "3D visualization, web design, branding, photography and video for clients in different industries, managed end to end."]),
 ("2017", "", "Communication, design and production", "City Council · Internship, February to July · Portugal", [
   "Posters, banners and large-format prints for the municipality's cultural events, from design to installation on site."]),
 ("2011", "2017", "HVAC Technician", "Climafiel (2011 to 2016) and freelance (2015 to 2017) · Portugal", [
   "Installation, diagnostics and maintenance of air conditioning, ventilation, boilers, heat pumps and solar panels: where I learned how buildings are put together."]),
]
def cv():
    rows = "".join(f'<div class="r"><div class="y">{a}<small>{("to " + b) if b else ""}</small></div><div><h3>{t}</h3><div class="o">{o}</div><ul>{"".join("<li>" + x + "</li>" for x in bl)}</ul></div></div>' for a, b, t, o, bl in EXP)
    edu = "".join(f'<div class="s"><b>{e(x["course"])}</b>{e(x["school"])}, {e(x["dates"])}</div>' for x in CV["education"])
    crs = "".join(f'<div class="s"><b>{e(x["name"])}</b>{e(x["by"])}, {e(x["date"])}</div>' for x in CV["certifications"][:7])
    return f"""<!doctype html><meta charset=utf-8><style>{BASE}
.top{{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:8mm}}h1{{font-size:46pt;line-height:.92;font-weight:300;letter-spacing:-.03em}}.ct{{font-size:7.6pt;text-align:right;color:var(--mid);line-height:1.6}}
.pf{{display:grid;grid-template-columns:34mm 1fr;gap:6mm;border-top:.6pt solid var(--ink);padding-top:3mm;margin-bottom:6mm}}.pf p{{font-size:11pt;line-height:1.38;font-weight:300;max-width:140mm}}
.r{{display:grid;grid-template-columns:34mm 1fr;gap:6mm;border-top:.4pt solid var(--rule);padding:3mm 0 3.2mm}}.y{{font-size:20pt;font-weight:300;letter-spacing:-.02em;line-height:1}}.y small{{display:block;font-size:7.4pt;letter-spacing:0;color:var(--mid);margin-top:1mm;font-weight:500}}
h3{{font-size:9.6pt;font-weight:600}}.o{{color:var(--mid);font-size:7.6pt;margin-bottom:1.2mm}}ul{{margin-left:3.4mm}}li{{font-size:8.2pt;margin-bottom:.7mm;line-height:1.42}}
.g{{display:grid;grid-template-columns:34mm 1fr;gap:6mm;border-top:.6pt solid var(--ink);padding-top:3mm;margin-top:5mm}}.c3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm}}.s{{font-size:7.8pt;margin-bottom:1.8mm;color:var(--mid)}}.s b{{display:block;color:var(--ink);font-weight:600}}
.sk b{{font-weight:600}}.sk div{{margin-bottom:1.6mm;font-size:8.2pt}}</style>
<div class="pg"><div class="top"><div><div class="k" style="margin-bottom:3mm">Curriculum vitae · ArchViz Artist</div><h1>Vítor Hugo</h1></div>
<div class="ct">vitorhugobs@hotmail.com<br>+351 913 215 170<br>Póvoa de Varzim, Porto, Portugal<br><a href="https://www.boundvisuals.com/">boundvisuals.com</a><br><a href="https://www.boundvisuals.com/vitorhugo/">boundvisuals.com/vitorhugo</a><br><a href="https://www.linkedin.com/in/criativovitorhugo">linkedin.com/in/criativovitorhugo</a></div></div>
<div class="pf"><div class="k">Profile</div><p>I have been rendering architecture since 2017, and before that I spent years inside the buildings as an HVAC technician. I work in 3ds Max and Corona, finish in Photoshop and with my own AI workflows, and check every image at 100%. I can't leave a detail alone.</p></div>
{rows[:rows.index('<div class="r"><div class="y">2019')]}<div class="foot"><span>Vítor Hugo · CV</span><span>1 / 2</span></div></div>
<div class="pg">{rows[rows.index('<div class="r"><div class="y">2019'):]}
<div class="g"><div class="k">Skills</div><div class="sk"><div><b>3D and render</b> 3ds Max (expert) · Corona Renderer (expert) · Unreal Engine · Blender · V-Ray · working knowledge of Revit and ArchiCAD models · AutoCAD</div><div><b>AI</b> ComfyUI workflows of my own · people enhancement · massive upscales · written consistency method · Flux · Nano Banana · SeedVR2 · Kling · Veo · Seedance</div><div><b>Post</b> Photoshop · After Effects · Premiere Pro · Illustrator · InDesign · colour management · retouching</div><div><b>Web</b> WordPress · Elementor · CSS · Figma</div></div></div>
<div class="g"><div class="k">Education</div><div class="c3"><div>{edu}</div><div>{crs}</div><div><div class="s"><b>Languages</b>Portuguese, native<br>English, fluent (C2)<br>French, intermediate<br>Spanish, intermediate<br>German, basic</div></div></div></div>
<div class="g"><div class="k">More</div><div class="s" style="color:var(--ink)">Penafiel Racing Fest, 2017 to 2024: organization, design, communication, media and streaming.<br>Full-resolution work and every project at <a href="https://www.boundvisuals.com/">boundvisuals.com</a> · and the person behind it at <a href="https://www.boundvisuals.com/vitorhugo/">boundvisuals.com/vitorhugo</a>.</div></div>
<div class="foot"><span>Vítor Hugo · CV</span><span>2 / 2</span></div></div>"""
def recos():
    q = "".join(f'<blockquote><p>{"</p><p>".join(e(x.strip()) for x in str(r["text"]).strip().split(chr(10)) if x.strip())}</p><cite><b>{e(r["who"])}</b> {e(r["role"])}</cite></blockquote>' for r in CV["recommendations"])
    return f"""<!doctype html><meta charset=utf-8><style>{BASE}h2{{font-size:20pt;font-weight:300;letter-spacing:-.02em;margin:2mm 0 6mm}}.q{{columns:3;column-gap:6mm}}blockquote{{break-inside:avoid;margin-bottom:4.4mm;font-size:7.2pt;line-height:1.4;font-weight:500}}.pg.rc{{height:auto;min-height:0;overflow:visible;page-break-after:auto;padding-bottom:16mm}}blockquote p{{margin-bottom:1mm}}cite{{display:block;font-style:normal;color:var(--mid);margin-top:.8mm}}cite b{{color:var(--ink);font-weight:600;display:block}}</style>
<div class="pg rc"><div class="k">LinkedIn · linkedin.com/in/criativovitorhugo</div><h2>What they say about me</h2><div class="q">{q}</div></div>"""
async def render(items):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        for n, h in items:
            f = OUT / (n + ".html"); f.write_text(h, encoding="utf-8"); pg = await b.new_page()
            await pg.goto(f.resolve().as_uri()); await pg.wait_for_timeout(500); await pg.pdf(path=str(OUT / (n + ".pdf")), prefer_css_page_size=True, print_background=True); await pg.close()
        await b.close()
asyncio.run(render([("letter", letter()), ("cv", cv()), ("recos", recos())]))
n = int(subprocess.check_output(["qpdf", "--show-npages", PORT]).decode())
subprocess.check_call(["qpdf", "--empty", "--pages", PORT, "1", str(OUT / "letter.pdf"), str(OUT / "cv.pdf"), str(OUT / "recos.pdf"), PORT, f"2-{n}", "--", str(OUT / "Vitor_Hugo_MASSLAB_DRAFT_v4.pdf")])
print("pages", subprocess.check_output(["qpdf", "--show-npages", str(OUT / "Vitor_Hugo_MASSLAB_DRAFT_v4.pdf")]).decode().strip())
