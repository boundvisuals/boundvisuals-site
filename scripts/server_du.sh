#!/bin/bash
# Read-only disk report for PTServidor: folder sizes only (MB), no file contents, no secrets. Output → docs/server-du.txt
B="$HOME/bv"; W="$HOME/public_html"
echo "date $(date -u +%FT%TZ)"
echo "== home"; du -smx "$HOME"/* "$HOME"/.[!.]* 2>/dev/null | sort -rn | head -15
echo "== bv"; du -smx "$B"/* "$B"/.[!.]* 2>/dev/null | sort -rn | head -20
echo "== bv/src (top)"; du -smx "$B"/src/* 2>/dev/null | sort -rn | head -15
echo "== bv/outbox (top)"; du -smx "$B"/outbox/* 2>/dev/null | sort -rn | head -10
echo "== bv/repo (top)"; du -smx "$B"/repo/* "$B"/repo/.git 2>/dev/null | sort -rn | head -10
echo "== public_html"; du -smx "$W"/* "$W"/.[!.]* 2>/dev/null | sort -rn | head -25
echo "== uploads"; du -smx "$W"/wp-content/uploads/* 2>/dev/null | sort -rn | head -15
echo "== wp-content"; du -smx "$W"/wp-content/* 2>/dev/null | sort -rn | head -10
echo "== bv-fila (top)"; du -smx "$W"/bv-fila/* 2>/dev/null | sort -rn | head -15
echo "== painel"; du -smx "$W"/painel/* 2>/dev/null | sort -rn | head -10
echo "== vitorhugo"; du -smx "$W"/vitorhugo/* 2>/dev/null | sort -rn | head -10
echo "== old files in public_html root (names only)"; ls -1 "$W" 2>/dev/null | head -60
echo "== bv-backups"; du -smx "$HOME"/bv-backups/* 2>/dev/null | sort -rn | head
echo "== wp debug/error logs"; find "$W" -maxdepth 4 \( -name "error_log" -o -name "debug.log" -o -name "*.log" \) -size +1M -exec du -sm {} + 2>/dev/null | sort -rn | head
echo "== zips/tars/sql > 20MB"; find "$HOME" -xdev -type f \( -name "*.zip" -o -name "*.tar" -o -name "*.tar.gz" -o -name "*.sql" -o -name "*.wpress" -o -name "*.bak" \) -size +20M -exec du -sm {} + 2>/dev/null | sort -rn | head -20
echo "== painel/files"; ls -lS "$W"/painel/files 2>/dev/null | head -40
echo "== vitorhugo/files"; ls -lS "$W"/vitorhugo/files 2>/dev/null | head -40
echo "== vitorhugo/files subdirs"; du -smx "$W"/vitorhugo/files/* 2>/dev/null | sort -rn | head -15
