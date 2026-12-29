#!/bin/bash
# The whole robot, on Vítor's own server (PTServidor) — replaces the GitHub Actions robots (no minute limits).
# cPanel cron, every minute:   bash $HOME/bv/repo/scripts/server_run.sh >> $HOME/bv/run.log 2>&1
# Each run: pull code → apply what Vítor did in the Painel (approvals, deletions, captions, crops, ideas, opps)
#           → keep the queue clean (no repeats, teasers) → rebuild the Painel data in place → publish what is due
#           → push the changes back to GitHub (GitHub = code vault only).
# Fast path: if nothing changed since the last run, only the publisher runs (a few ms).
set -u
# the shared server caps processes/threads per account: keep every library single-threaded
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PW_LOWPROC=1 MALLOC_ARENA_MAX=2
# run from a private copy: git reset below rewrites this file while bash is still reading it
[ -z "${BV_SELF:-}" ] && { cp "$0" "$HOME/bv/.run.sh"; BV_SELF=1 exec bash "$HOME/bv/.run.sh" "$@"; }
B="$HOME/bv"; R="$B/repo"; W="$HOME/public_html"; S="$W/painel/store"
export PATH="$B/env/bin:$PATH"; PY=python3
# publisher first, ALWAYS (own lock inside cron.php): a long render/ingest run must never delay posts or stories
PATH="$B/env/bin:$PATH" php -q "$W/painel/cron.php" >/dev/null 2>&1
exec 9>"$B/run.lock"; flock -n 9 || exit 0
cd "$R" || exit 1
# weekly housekeeping (Sundays, once): cache/logs/temp + disk numbers (scripts/server_clean.sh)
if { [ "$(date +%u)" = "7" ] && [ "$(cat "$B/clean" 2>/dev/null)" != "$(date +%F)" ]; } || { [ -f config/clean_request.txt ] && [ "$(cat config/clean_request.txt)" != "$(cat "$B/clean.req" 2>/dev/null)" ]; }; then date +%F > "$B/clean"; cat config/clean_request.txt > "$B/clean.req" 2>/dev/null; ( nohup nice -n 15 bash "$R/scripts/server_clean.sh" >> "$B/clean.out" 2>&1 & ); fi
# self-heal: the host antivirus (Imunify360) once "cleaned" painel/api.php down to 27 lines (19/11). Restore it from git at once and leave a flag for notify.py.
if [ "$(wc -l < "$W/painel/api.php" 2>/dev/null || echo 0)" -lt 200 ]; then
  git checkout -q -- painel/api.php 2>/dev/null; [ "$(wc -l < painel/api.php)" -ge 200 ] || git fetch -q origin && git checkout -q origin/main -- painel/api.php
  cp painel/api.php "$W/painel/api.php" && date -u +%FT%TZ > "$B/api_healed.flag"
fi
[ -f "$B/.deps2" ] || { "$B/bin/micromamba" install -y -q -r "$B/mamba" -p "$B/env" -c conda-forge pycryptodome >/dev/null 2>&1 && touch "$B/.deps2"; }
[ -f "$B/.deps3" ] || { "$B/bin/micromamba" install -y -q -r "$B/mamba" -p "$B/env" -c conda-forge numpy >/dev/null 2>&1 && touch "$B/.deps3"; }
export PYTHONPATH="$B/pylib:${PYTHONPATH:-}"

# PNG -> WebP jobs (config/webp_jobs.txt), background, one at a time
grep -qv "^#" "$R/config/webp_jobs.txt" 2>/dev/null && grep -v "^#" "$R/config/webp_jobs.txt" | grep -q . && ( flock -n 9 || exit 0; cd "$R" && nice -n 10 $PY scripts/make_webp.py >> "$B/webp.log" 2>&1 ) 9>"$B/webp.lock" &

stamp_now=$(cat "$S"/approvals.json.php "$S"/deleted.json.php "$S"/captions.json.php "$S"/crops.json.php "$S"/inbox.json.php "$S"/opps.json.php "$S"/reelmove.json.php 2>/dev/null | md5sum | cut -c1-12)
git fetch -q --depth 1 origin main 2>/dev/null   # shallow: the history of every image is never needed on the server (saved ~3 GB)
remote=$(git rev-parse origin/main 2>/dev/null); local_=$(git rev-parse HEAD)
pubstamp=$(md5sum "$S/published.json.php" 2>/dev/null | cut -c1-12)
if [ "$stamp_now" = "$(cat "$B/stamp" 2>/dev/null)" ] && [ "$remote" = "$local_" ] && [ "$pubstamp" = "$(cat "$B/pubstamp" 2>/dev/null)" ] && [ -z "${FORCE:-}" ] && [ ! -f "$B/force" ] && [ -z "$(ls -A "$B/outbox" 2>/dev/null)" ]; then
  php -q "$W/painel/cron.php"; exit 0
fi
git reset -q --hard origin/main
rm -f "$B/force"
# results of server_ingest.sh (new project or crop re-render) → repo
for o in "$B"/outbox/*; do
  [ -d "$o" ] || continue; case "$o" in *.part) continue;; esac
  pid=$(basename "$o"); D="reports/$pid"; mkdir -p "$D"
  [ -d "$o/ig" ] && { cp "$D"/ig/*before-after* "$o/ig/" 2>/dev/null || true; rm -rf "$D/ig" "$D/preview"; cp -r "$o/ig" "$o/preview" "$D/"; cp "$o"/*.log "$o"/manifest.json "$D/" 2>/dev/null; }
  [ -d "$o/story" ] && { find "$D/story" -name "*.jpg" ! -name "teaser-*" ! -name "palette-*" ! -name "motion-*" -delete 2>/dev/null; mkdir -p "$D/story"; cp "$o"/story/* "$D/story/" 2>/dev/null; }
  [ -d "$o/reel" ] && { rm -rf "$D/reel"; cp -r "$o/reel" "$D/"; }
  rm -rf "$o"
done

strip() { [ -s "$1" ] && tail -n +2 "$1"; }
put() { local t; t=$(strip "$1") && [ -n "$t" ] && printf '%s' "$t" > "$2"; return 0; }
mkdir -p "$B/in"
# server publish state → repo
if [ -f "$S/published.json.php" ]; then
  strip "$S/published.json.php" > "$B/in/srvpub.json"
  $PY - "$B/in/srvpub.json" <<'PY'
import json, sys
srv = json.load(open(sys.argv[1])); st = json.load(open("queue/published.json"))
for k, v in srv.items():
    if k.startswith("_"): st[k] = v
    elif k not in st or (isinstance(v, dict) and v.get("ig") and not st[k].get("ig")): st[k] = v
json.dump(st, open("queue/published.json", "w"), indent=1)
PY
fi
put "$S/inbox.json.php" docs/inbox.json
put "$S/opps.json.php" docs/opps.json
put "$S/deleted.json.php" docs/deleted.json
[ -f "$S/approvals.json.php" ] && $PY scripts/build_painel.py apply "$S/approvals.json.php" >/dev/null
[ -f "$S/reelmove.json.php" ] && $PY scripts/build_painel.py apply-reelmoves "$S/reelmove.json.php" >/dev/null
[ -f "$S/captions.json.php" ] && $PY scripts/build_painel.py apply-captions "$S/captions.json.php" >/dev/null
rm -f "$B/in/changed.txt"
if [ -f "$S/crops.json.php" ]; then
  $PY scripts/build_painel.py apply-crops "$S/crops.json.php" > "$B/in/changed.txt"
  while read -r pid; do [ -n "$pid" ] && (nohup bash "$R/scripts/server_rerender.sh" "$pid" >> "$B/ingest.log" 2>&1 &); done < "$B/in/changed.txt"
fi
# story crops changed in git (hand-composed by Claude) → re-render those projects' stories once, one after another
if [ -f config/story_crops.yml ] && ! cmp -s config/story_crops.yml "$B/in/story_crops.last.yml"; then
  $PY - "$B/in/story_crops.last.yml" "$B/in/changed.txt" > "$B/in/story_changed.txt" <<'PY'
import os, sys, yaml
old = (yaml.safe_load(open(sys.argv[1])) or {}).get("story_crops", {}) if os.path.exists(sys.argv[1]) else {}
new = (yaml.safe_load(open("config/story_crops.yml")) or {}).get("story_crops", {})
done = set(open(sys.argv[2]).read().split()) if os.path.exists(sys.argv[2]) else set()
out = set()
for stem in set(old) | set(new):
    if old.get(stem) != new.get(stem):
        for p in os.listdir("reports"):
            if os.path.exists(f"reports/{p}/preview/{stem}.jpg") and p not in done:
                out.add(p)
print("\n".join(sorted(out)))
PY
  cp config/story_crops.yml "$B/in/story_crops.last.yml"
  if [ -s "$B/in/story_changed.txt" ]; then
    L="$B/in/story_changed.$$.txt"; mv "$B/in/story_changed.txt" "$L"
    (nohup bash -c 'while read -r pid; do [ -n "$pid" ] && bash "$0" "$pid"; done < "$1"; rm -f "$1"' "$R/scripts/server_rerender.sh" "$L" >> "$B/ingest.log" 2>&1 &)
  fi
fi
# POST crops changed in git (hand-composed by Claude) → re-render those projects once
# first time: seed the baseline WITHOUT the School Building aerial so only that project re-renders (not all of them)
[ -f "$B/in/crops.last.yml" ] || $PY -c "import yaml;d=yaml.safe_load(open('config/crops.yml'));d['crops'].pop('Renders_finais_5-exterior11_edit_0001',None);yaml.safe_dump(d,open('$B/in/crops.last.yml','w'))"
if [ -f config/crops.yml ] && ! cmp -s config/crops.yml "$B/in/crops.last.yml"; then
  $PY - "$B/in/crops.last.yml" "$B/in/changed.txt" > "$B/in/post_changed.txt" <<'PY'
import os, sys, yaml
old = (yaml.safe_load(open(sys.argv[1])) or {}).get("crops", {}) if os.path.exists(sys.argv[1]) else {}
new = (yaml.safe_load(open("config/crops.yml")) or {}).get("crops", {})
done = set(open(sys.argv[2]).read().split()) if os.path.exists(sys.argv[2]) else set()
out = set()
for stem in set(old) | set(new):
    if old.get(stem) != new.get(stem):
        for p in os.listdir("reports"):
            if os.path.exists(f"reports/{p}/preview/{stem}.jpg") and p not in done:
                out.add(p)
print("\n".join(sorted(out)))
PY
  cp config/crops.yml "$B/in/crops.last.yml"
  if [ -s "$B/in/post_changed.txt" ]; then
    L="$B/in/post_changed.$$.txt"; mv "$B/in/post_changed.txt" "$L"
    (nohup bash -c 'while read -r pid; do [ -n "$pid" ] && bash "$0" "$pid"; done < "$1"; rm -f "$1"' "$R/scripts/server_rerender.sh" "$L" >> "$B/ingest.log" 2>&1 &)
  fi
fi
$PY scripts/dedupe_queue.py >/dev/null || true
$PY scripts/build_painel.py sync-reels >/dev/null; $PY scripts/build_painel.py sync-slides >/dev/null
$PY scripts/make_teasers.py >/dev/null || true
# motion stories: render 1 missing video per run in the background (lock → never two at once; untracked, survives git reset)
# never while an ingest is running or the account is near its process cap (shared host: fork failures block ingests)
if ! pgrep -u "$(id -u)" -f "server_ingest.sh|server_rerender.sh" >/dev/null && [ "$(ps -u "$(id -u)" -L --no-headers 2>/dev/null | wc -l)" -lt 60 ]; then
  ( flock -n 9 || exit 0; cd "$R" && nice -n 15 $PY scripts/make_motion.py 1 >> "$B/motion.log" 2>&1 ) 9>"$B/motion.lock" &
fi

# rebuild the Painel in place
mkdir -p "$B/out"
$PY scripts/build_painel.py build "$B/out" > "$B/build.log" 2>&1 && {
  cp painel/app.html painel/api.php painel/push.php painel/ligar.php painel/index.php painel/config.php painel/manifest.webmanifest painel/sw.js painel/icon.svg painel/icon-192.png painel/icon-512.png painel/cron.php "$W/painel/" 2>/dev/null
  mkdir -p "$W/painel/fonts" && cp painel/fonts/*.woff2 "$W/painel/fonts/" 2>/dev/null
  rsync -a "$B/out/thumbs/" "$W/painel/thumbs/" 2>/dev/null || cp -r "$B/out/thumbs/." "$W/painel/thumbs/"
  $PY scripts/notify.py "$B/out/store/notify.json.php" >/dev/null 2>&1 && cp "$B/out/store/notify.json.php" "$S/"
  cp "$B/out/store/data.json.php" "$S/data.json.php.new" && mv "$S/data.json.php.new" "$S/data.json.php"
}
# media for the publisher (Instagram/LinkedIn fetch from these URLs). Only what is still needed is kept: future items + the last 5 days.
# Already published items older than 5 days (or ANY item older than 14 days) are removed again: they can be rebuilt from reports/ (Vítor 12/12: never keep what is not needed).
$PY - "$W/bv-fila" <<'PY'
import yaml, glob, os, shutil, sys, json, datetime
D = sys.argv[1]
os.makedirs(D, exist_ok=True)
open(f"{D}/.htaccess", "w").write("Options -Indexes\n<IfModule mod_headers.c>\nHeader set X-Robots-Tag \"noindex, nofollow\"\n</IfModule>\n")
today = datetime.date.today()
CUT, HARD = (today - datetime.timedelta(days=5)).isoformat(), (today - datetime.timedelta(days=14)).isoformat()
try: PUB = json.load(open("queue/published.json"))
except Exception: PUB = {}
def cp(src, dst):
    if os.path.exists(src) and (not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst) or os.path.getsize(src) != os.path.getsize(dst)):
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
keep, projects = set(), set()
def expendable(date, key): return date < CUT and (key in PUB or date < HARD)
for f in glob.glob("queue/week-*.yml"):
    for it in yaml.safe_load(open(f)) or []:
        d = str(it["date"]); projects.add(it["project"])
        if expendable(d, f"{d}_{it['project']}"): continue
        for x in it["slides"]: cp(f"reports/{it['project']}/ig/{x}", f"{D}/{it['project']}/{x}"); keep.add(f"{it['project']}/{x}")
for f in glob.glob("queue/social-week-*.yml"):
    for it in yaml.safe_load(open(f)) or []:
        d = str(it["date"]); projects.add(it["project"])
        if expendable(d, f"{d}_{it['time']}_{it['type']}_{it['file']}"): continue
        for x in [it["file"], it.get("cover")]:
            if x: cp(f"reports/{it['project']}/{it['type']}/{x}", f"{D}/{it['project']}/{it['type']}/{x}"); keep.add(f"{it['project']}/{it['type']}/{x}")
        if it.get("manual") and it["type"] == "reel":       # trend reel: YouTube copy with its own generated music (video stream-copied)
            a = f"reports/{it['project']}/reel/{it['file'][:-4]}.m4a"; v = f"{D}/{it['project']}/reel/{it['file']}"
            y = f"{D}/{it['project']}/reel/{it['file'][:-4]}-yt.mp4"
            if os.path.exists(a) and os.path.exists(v):
                if not os.path.exists(y) or os.path.getmtime(y) < max(os.path.getmtime(a), os.path.getmtime(v)):
                    ff = shutil.which("ffmpeg") or os.path.expanduser("~/bv/env/bin/ffmpeg")
                    os.system(f'"{ff}" -y -loglevel error -threads 2 -i "{v}" -i "{a}" -map 0:v -map 1:a -c copy -shortest -movflags +faststart "{y}.tmp.mp4" && mv "{y}.tmp.mp4" "{y}"')
                if os.path.exists(y): keep.add(os.path.relpath(y, D))
# prune: files of known projects that no remaining item needs (and are older than 2 days, so nothing in flight is touched)
freed = 0
for pr in projects:
    for root, dirs, files in os.walk(f"{D}/{pr}", topdown=False):
        for fn in files:
            fp = os.path.join(root, fn); rel = os.path.relpath(fp, D)
            if rel not in keep and os.path.getmtime(fp) < __import__("time").time() - 2 * 86400:
                freed += os.path.getsize(fp); os.remove(fp)
        if root != f"{D}/{pr}" and not os.listdir(root): os.rmdir(root)
if freed: print(f"bv-fila pruned {freed // 1048576} MB")
PY

php -q "$W/painel/cron.php"

# new projects: registry entry with a MEGA link but no slides yet → ingest in the background (one at a time)
true <<'PY'   # new-project ingest now runs on GitHub (heavy.yml)
import yaml, os
r = yaml.safe_load(open("projects/registry.yml")); r = r.get("projects", r) if isinstance(r, dict) else r
for p in r:
    if p.get("mega") and p["id"] != "daily-study-2026" and not os.path.isdir(f"reports/{p['id']}/ig") and not os.path.exists(os.path.expanduser(f"~/bv/ingest-{p['id']}.failed")):
        print(p["id"])
PY

# once a day (after 07:00): job hunt + watchdog; Mondays: PDFs + personal site
WD_OLD=0; [ -n "$(find docs/watchdog.json -mmin +1200 2>/dev/null)" ] && WD_OLD=1
if { [ "$(cat "$B/daily" 2>/dev/null)" != "$(date +%F)" ] || [ "$WD_OLD" = 1 ]; } && [ "$(date +%H)" -ge 7 ]; then
  date +%F > "$B/daily"
  $PY scripts/hunt_opps.py >> "$B/daily.log" 2>&1
  META_TOKEN=$($PY -c "import json;print(json.loads(open('$S/meta.json.php').read().split(chr(10),1)[1])['token'])" 2>/dev/null) $PY scripts/watchdog.py >> "$B/daily.log" 2>&1
  # keep full-res finals cached for every project (crop re-renders + HQ portfolio), one at a time
  for pid in $($PY -c "import yaml;r=yaml.safe_load(open('projects/registry.yml'));r=r.get('projects',r) if isinstance(r,dict) else r;print(' '.join(p['id'] for p in r if (p.get('mega') or p.get('originals')) and p['id']!='daily-study-2026'))"); do
    [ -n "$(ls -A "$B/src/$pid" 2>/dev/null)" ] || { (ONLY_CACHE=1 nohup bash "$R/scripts/server_ingest.sh" "$pid" >> "$B/ingest.log" 2>&1 &); break; }
  done
fi
# portfolio PDFs: ONLY on request (Vítor 09/11). Claude bumps config/portfolio_request.txt → runs once here. No weekly job.
if [ -f config/portfolio_request.txt ] && [ "$(cat config/portfolio_request.txt)" != "$(cat "$B/portfolio.last" 2>/dev/null)" ]; then
  cat config/portfolio_request.txt > "$B/portfolio.last"
  (nohup bash "$R/scripts/server_portfolio.sh" >> "$B/portfolio.log" 2>&1 &)
fi

# personal site only (light): Claude bumps config/site_request.txt
if [ -f config/site_request.txt ] && [ "$(cat config/site_request.txt)" != "$(cat "$B/site.last" 2>/dev/null)" ]; then
  cat config/site_request.txt > "$B/site.last"
  (nohup bash "$R/scripts/server_site.sh" >> "$B/site.log" 2>&1 &)
fi

[ -s "$B/du.report" ] && { cp "$B/du.report" "$R/docs/server-du.txt"; rm -f "$B/du.report"; }
# disk report (read-only, on request): Claude bumps config/du_request.txt → docs/server-du.txt (folder sizes only)
if [ -f config/du_request.txt ] && [ "$(cat config/du_request.txt)" != "$(cat "$B/du.last" 2>/dev/null)" ]; then
  cat config/du_request.txt > "$B/du.last"
  (nohup nice -n 15 bash "$R/scripts/server_du.sh" > "$B/du.part" 2>&1 && mv "$B/du.part" "$B/du.report" && touch "$B/force" &)
fi

# back to GitHub (code vault)
# add only paths that exist: ONE missing pathspec made "git add" add nothing at all → server results were never pushed and then wiped by the next reset
for p in queue docs/inbox.json docs/opps.json docs/deleted.json docs/opps-auto.yml docs/kits docs/watchdog.json docs/server-du.txt config reports; do [ -e "$p" ] && git add -A "$p"; done
if ! git diff --cached --quiet; then
  git -c user.name=bv-server -c user.email=robot@boundvisuals.com commit -qm "Server robot: Painel changes" && git push -q origin HEAD:main 2>>"$B/push.err" || { git pull -q --rebase origin main && git push -q origin HEAD:main; }
fi
echo "$stamp_now" > "$B/stamp"; echo "$pubstamp" > "$B/pubstamp"   # value from the START of this run: anything published meanwhile triggers one more run that saves it
date '+%F %T full run'
