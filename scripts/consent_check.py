"""Load a page WITHOUT accepting cookies and list third-party tracking requests and cookies set. Read-only."""
import sys, json
from playwright.sync_api import sync_playwright
url = sys.argv[1]; out = {"url": url, "requests": [], "cookies": []}
TRACK = ("facebook", "fbcdn", "google-analytics", "googletagmanager", "doubleclick", "pixel", "analytics", "stats.wp.com", "pinterest", "linkedin", "hotjar", "clarity")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.on("request", lambda r: any(t in r.url for t in TRACK) and out["requests"].append(r.url[:160]))
    pg.goto(url, wait_until="networkidle", timeout=60000); pg.wait_for_timeout(4000)
    out["cookies"] = [c["name"] + " @ " + c["domain"] for c in pg.context.cookies()]
    out["banner_text"] = pg.evaluate("(document.querySelector('[class*=cookie],[id*=cookie]')||{}).innerText||''")[:400]
    import re
    h = pg.content()
    out["snippets"] = [h[max(0, m.start() - 160):m.end() + 160].replace("\n", " ") for m in re.finditer(r"UA-\d+|ga\.js|gtag\(|G-9CWHCJLG72|pysOptions|ga4", h)][:12]
    b.close()
print(json.dumps(out, indent=1, ensure_ascii=False))
