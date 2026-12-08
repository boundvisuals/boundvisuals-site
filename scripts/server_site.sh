#!/bin/bash
# Personal site only (boundvisuals.com/vitorhugo): light build, no Chromium/PDFs. Triggered by config/site_request.txt.
set -u
# RETIRED 08/12: the server only has 1400 px previews, so it would replace the full-quality site. Deploy = GitHub workflow site.yml.
echo "$(date '+%F %T') server_site.sh retired: use the GitHub workflow site.yml" >> "$HOME/bv/site.log"; exit 0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 MALLOC_ARENA_MAX=2
B="$HOME/bv"; R="$B/repo"; W="$HOME/public_html"; export PATH="$B/env/bin:$PATH"
exec 8>"$B/site.lock"; flock -n 8 || exit 0
LOGF="$W/painel/files/site-status.txt"; mkdir -p "$W/painel/files"; exec > >(tee -a "$B/site.log" >> "$LOGF") 2>&1
echo "$(date '+%F %T') site start"
if [ ! -d "$B/assets/.git" ]; then
  git clone -q --depth 1 --filter=blob:none --sparse -b assets git@github.com:boundvisuals/boundvisuals-site.git "$B/assets" &&
  (cd "$B/assets" && git sparse-checkout set brand/fontes brand/portfolio-ai/package)
else (cd "$B/assets" && git pull -q); fi
[ -f "$B/assets/brand/fontes/FONTES/Visby CF/VisbyCF-Regular.woff2" ] || echo "fonts missing"
T="$B/site-build"; rm -rf "$T"; mkdir -p "$T/site"
cd "$R" && python3 scripts/build_vitorhugo.py "$T/site" "$B/assets" || { echo "site build failed"; rm -rf "$T"; exit 1; }
mkdir -p "$W/vitorhugo"
[ -f "$T/site/index.html" ] && cp -r "$T"/site/. "$W/vitorhugo/"
# drop case pages and case media that are no longer in the build (e.g. renamed or anonymised cases)
if [ -f "$T/site/index.html" ]; then
  for d in "$W"/vitorhugo/work/*/ "$W"/vitorhugo/pt/work/*/; do [ -d "$d" ] || continue; rel="${d#$W/vitorhugo/}"; [ -d "$T/site/$rel" ] || rm -rf "$d"; done
  for f in "$W"/vitorhugo/i/case-*; do [ -e "$f" ] || continue; [ -e "$T/site/i/$(basename "$f")" ] || rm -f "$f"; done
  for f in "$W"/vitorhugo/files/cases/*; do [ -e "$f" ] || continue; [ -e "$T/site/files/cases/$(basename "$f")" ] || rm -f "$f"; done
  for f in "$W"/vitorhugo/i/lab-*; do [ -e "$f" ] || continue; [ -e "$T/site/i/$(basename "$f")" ] || rm -f "$f"; done
fi
echo "$(date '+%F %T') site done: $(ls "$W/vitorhugo/i" | wc -l) files in i/"
rm -rf "$T" "$B/assets"
