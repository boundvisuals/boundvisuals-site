#!/bin/bash
# Personal site deploy — FAST path (10/12). The GitHub robot site.yml builds the site from the MEGA originals and
# publishes it as ONE file (release "site-latest", asset vitorhugo-site.tar), then bumps config/site_request.txt.
# server_run.sh (every minute) sees the bump and runs this: download straight from GitHub (much faster than
# pushing hundreds of files by FTP), unpack, swap in. i/ and v/ are replaced whole (old media gone), the rest is copied over.
set -u
B="$HOME/bv"; W="$HOME/public_html"; D="$W/vitorhugo"; T="$B/site-pkg"
exec 8>"$B/site.lock"; flock -n 8 || exit 0
ST="$W/painel/files/site-status.txt"; mkdir -p "$W/painel/files"
say() { echo "$(date '+%F %T') $*" | tee -a "$B/site.log" > "$ST"; }
URL="https://github.com/boundvisuals/boundvisuals-site/releases/download/site-latest/vitorhugo-site.tar"
say "site: downloading package"
rm -rf "$T"; mkdir -p "$T/x"
t0=$(date +%s)
curl -fsSL --retry 3 --retry-delay 5 -o "$T/site.tar" "$URL" || { say "site: download FAILED"; rm -rf "$T"; exit 1; }
tar -xf "$T/site.tar" -C "$T/x" && rm -f "$T/site.tar" || { say "site: unpack FAILED"; rm -rf "$T"; exit 1; }
[ -f "$T/x/index.html" ] || { say "site: package has no index.html — kept the live site"; rm -rf "$T"; exit 1; }
mkdir -p "$D"
for d in i v; do
  [ -d "$T/x/$d" ] || continue
  rm -rf "$D/$d.old"; [ -d "$D/$d" ] && mv "$D/$d" "$D/$d.old"
  mv "$T/x/$d" "$D/$d" && rm -rf "$D/$d.old"
done
cp -a "$T/x/." "$D/"
rm -rf "$T"
say "site: LIVE ($(( $(date +%s) - t0 )) s, $(du -sh "$D" | cut -f1))"
