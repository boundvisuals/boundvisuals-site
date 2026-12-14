#!/bin/bash
# Weekly housekeeping on PTServidor (Sundays, called from server_run.sh). Only removes what the robot can recreate.
# Never touches: WordPress uploads, published/scheduled images, ~/bv/src (full-res cache), approvals, Painel store.
set -u
B="$HOME/bv"; W="$HOME/public_html"; S="$W/painel/store"; QUOTA_MB=25600
before=$(du -sm "$B" 2>/dev/null | cut -f1)
# 1. package cache of micromamba (re-downloaded if ever needed)
"$B/bin/micromamba" -r "$B/mamba" clean -a -y -q >/dev/null 2>&1
# 2. temp / scratch folders
rm -rf "$B/tmp" "$B/pf" "$B/dl" /tmp/teste 2>/dev/null
# 3. leftovers: half-built outbox folders and old job lists (> 2 / 7 days)
find "$B/outbox" -maxdepth 1 -name "*.part" -mtime +2 -exec rm -rf {} + 2>/dev/null
find "$B/in" -maxdepth 1 -name "*.txt" -mtime +7 -delete 2>/dev/null
# 4. logs: keep the last 2000 lines of each
for f in "$B"/*.log "$B"/push.err; do [ -f "$f" ] && [ "$(wc -l < "$f")" -gt 2000 ] && { tail -n 2000 "$f" > "$f.tmp" && mv "$f.tmp" "$f"; }; done
# 4b. superseded files that nothing links to (old November PDFs; the current ones are rebuilt on request)
rm -f "$W/painel/files/Vitor-Hugo-Bound-Visuals-Portfolio.pdf" "$W/painel/files/Cover_Letter.pdf" "$W/painel/files/portfolio-updated.txt" "$W/public_html.bak" 2>/dev/null
# 4c. one-off (14/12, approved): 8/12 PDF copies in the public folder (originals stay in painel/files; newer PDFs are not touched)
find "$W/vitorhugo/files" -maxdepth 1 -name "*.pdf" ! -newermt "2026-12-09" -delete 2>/dev/null
# 5. git garbage in the repo clone
( cd "$B/repo" && git reflog expire --expire=now --all 2>/dev/null; git gc -q --prune=now 2>/dev/null; git repack -a -d -q 2>/dev/null )
after=$(du -sm "$B" 2>/dev/null | cut -f1)
home=$(du -sm "$HOME" 2>/dev/null | cut -f1)
pub=$(du -sm "$W" 2>/dev/null | cut -f1)
pct=$(( home * 100 / QUOTA_MB ))
# 6. numbers for the Painel / notify.py (store/disk.json.php: first line is the PHP guard)
printf '<?php exit; ?>\n{"date":"%s","home_mb":%s,"bv_mb":%s,"public_html_mb":%s,"quota_mb":%s,"pct":%s,"freed_mb":%s}' \
  "$(date -u +%FT%TZ)" "$home" "$after" "$pub" "$QUOTA_MB" "$pct" "$(( before - after ))" > "$S/disk.json.php"
echo "$(date '+%F %T') bv ${before}->${after} MB, public_html ${pub} MB, home ${home}/${QUOTA_MB} MB (${pct}%)" >> "$B/clean.log"
