#!/usr/bin/env bash
# Memasang/memperbarui blog Petra AI di petrusmulyono.tech.
# Blog tampil di halaman yang ada di folder public/. Alamat lain (/login, /terms.html,
# /privacy.html, dll.) tetap diteruskan ke aplikasi TikTok yang sudah ada.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/public"
WEB=/var/www/petra-blog
CADDY=/etc/caddy/Caddyfile
DOMAIN=petrusmulyono.tech
[ "$(id -u)" = 0 ] || { echo "Jalankan sebagai root."; exit 1; }

mkdir -p "$WEB"
rsync -a --delete "$SRC/" "$WEB/" 2>/dev/null || { rm -rf "$WEB"/*; cp -r "$SRC/." "$WEB/"; }
echo "[1/3] File blog disalin ke $WEB ($(find "$WEB" -name index.html | wc -l) halaman)"

if grep -q "petra-blog-start" "$CADDY"; then
  echo "[2/3] Aturan blog sudah ada di Caddy, dilewati."
else
  grep -qE "^${DOMAIN//./\\.}([ ,].*)?\{" "$CADDY" || { echo "Blok $DOMAIN tidak ditemukan di Caddyfile. Batal, tidak ada yang diubah."; exit 1; }
  BK="$CADDY.bak.blog-$(date +%Y%m%d_%H%M%S)"
  cp "$CADDY" "$BK"
  python3 - "$CADDY" "$DOMAIN" <<'PY'
import re, sys
path, dom = sys.argv[1], sys.argv[2]
s = open(path).read()
snip = """    # petra-blog-start
    @blog file {
        root /var/www/petra-blog
        try_files {path} {path}/index.html
    }
    handle @blog {
        root * /var/www/petra-blog
        try_files {path} {path}/index.html
        file_server
    }
    # petra-blog-end
"""
m = re.search(r"(?m)^" + re.escape(dom) + r"([ ,][^\n{]*)?\{[ \t]*\n", s)
s = s[:m.end()] + snip + s[m.end():]
open(path, "w").write(s)
PY
  if caddy validate --config "$CADDY" --adapter caddyfile >/dev/null 2>&1; then
    systemctl reload caddy
    echo "[2/3] Aturan blog ditambahkan ke Caddy (cadangan: $BK)"
  else
    cp "$BK" "$CADDY"
    echo "Konfigurasi Caddy tidak valid, dikembalikan ke cadangan. Tidak ada yang berubah."
    exit 1
  fi
fi

sleep 2
code_home=$(curl -s -o /dev/null -w '%{http_code}' https://$DOMAIN/ || true)
code_app=$(curl -s -o /dev/null -w '%{http_code}' https://$DOMAIN/privacy.html || true)
echo "[3/3] Cek: beranda blog -> $code_home, halaman aplikasi /privacy.html -> $code_app"
echo "Selesai. Buka https://$DOMAIN"
