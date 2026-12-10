#!/usr/bin/env python3
"""Bound Visuals home grid: one FULL-RESOLUTION WebP per featured image, as light as possible (target <= 1 MB).
cwebp (Google's official encoder): first try quality 88; if bigger than 1 MB, let cwebp find the quality that fits 1 MB.
If the original file is already lighter, the original is used. Output: out/<rel-no-ext>-full.webp + out/map.json + report."""
import json, os, subprocess, sys, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
BASE = "https://www.boundvisuals.com/wp-content/uploads/"
rels = json.load(open(sys.argv[1]))["rels"]
OUT = Path("out"); SRC = Path("src"); OUT.mkdir(exist_ok=True); SRC.mkdir(exist_ok=True)
LIMIT = 1_000_000

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def one(rel):
    src = SRC / rel; src.parent.mkdir(parents=True, exist_ok=True)
    if not src.exists():
        urllib.request.urlretrieve(BASE + urllib.parse.quote(rel), src)
    inp = src
    if src.suffix.lower() == ".webp":
        inp = src.with_suffix(".png"); run(["dwebp", "-quiet", str(src), "-o", str(inp)])
    stem = os.path.splitext(rel)[0] + "-full.webp"
    dst = OUT / stem; dst.parent.mkdir(parents=True, exist_ok=True)
    r = run(["cwebp", "-quiet", "-q", "88", "-m", "5", "-sharp_yuv", "-metadata", "icc", "-print_psnr", str(inp), "-o", str(dst)])
    how = "q88"
    if dst.stat().st_size > LIMIT:
        r = run(["cwebp", "-quiet", "-size", str(LIMIT - 20000), "-pass", "6", "-m", "5", "-sharp_yuv", "-metadata", "icc", "-print_psnr", str(inp), "-o", str(dst)])
        how = "fit-1MB"
    psnr = (r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else ""
    o, n = src.stat().st_size, dst.stat().st_size
    if inp != src: inp.unlink()
    if o <= n:
        dst.unlink(); return rel, "orig", o, o, "original lighter", psnr
    return rel, stem, o, n, how, psnr

res = list(cf.ThreadPoolExecutor(4).map(one, rels))
json.dump({r[0]: r[1] for r in res}, open(OUT / "map.json", "w"), indent=0)
tot_o = sum(r[2] for r in res); tot_n = sum(r[3] for r in res)
with open(sys.argv[2], "w") as f:
    f.write(f"{len(res)} images · originals {tot_o/1e6:.1f} MB → grid {tot_n/1e6:.1f} MB\n")
    for r in res: f.write(f"{r[3]/1e6:5.2f} MB  (orig {r[2]/1e6:5.2f})  {r[4]:<16} {r[5]:<40} {r[0]}\n")
