#!/usr/bin/env python3
"""Pembangun blog statis Petra AI. Jalankan: python3 build.py  -> folder public/"""
import html, json, re, shutil
from datetime import date
from pathlib import Path

from articles import ARTICLES
from pages import PAGES

SITE = "https://petrusmulyono.tech"
NAME = "Petra AI"
TAGLINE = "Tutorial AI, agen Hermes, dan otomasi untuk kreator & UMKM Indonesia"
ADSENSE = "ca-pub-3096058079184979"
OUT = Path(__file__).parent / "public"
BLN = ["", "Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]


def tgl(d):
    y, m, dd = map(int, d.split("-"))
    return f"{dd} {BLN[m]} {y}"


def words(body):
    return len(re.sub(r"<[^>]+>", " ", body).split())


def cmd(text):
    """Kotak perintah dengan tombol Salin."""
    return f'<div class="cmd"><code>{html.escape(text)}</code><button type="button" class="copy">Salin</button></div>'


def expand(body):
    # [[cmd: ...]] -> kotak perintah
    body = re.sub(r"\[\[cmd:(.*?)\]\]", lambda m: cmd(html.unescape(m.group(1).strip())), body, flags=re.S)
    return body


CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0d0e18);--ink:light-dark(#14110f,#e9e8f2);--mute:light-dark(#5f6470,#a3a6b8);
--acc:light-dark(#1d2bd8,#8f99ff);--line:light-dark(#e6e7ec,#23253a);--soft:light-dark(#f5f6fb,#151729);--code:#0f1226;--warn:light-dark(#fff4ec,#2a1a12);--warnb:#e8743b}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 Inter,system-ui,sans-serif;overflow-x:clip}
a{color:var(--acc)}
h1,h2,h3{font-family:Spectral,Georgia,serif;font-weight:600;line-height:1.15;text-wrap:balance}
.wrap{max-width:1120px;margin:0 auto;padding:0 max(5vw,16px)}
header.top{border-bottom:1px solid var(--line);position:sticky;top:0;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);z-index:5}
header.top .wrap{display:flex;align-items:center;gap:18px;min-height:64px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:700;font-size:18px}
.logo{width:34px;height:34px;border-radius:10px;background:var(--acc);color:#fff;display:grid;place-items:center;font-family:Spectral,serif;font-size:20px}
nav.menu{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}
nav.menu a{color:var(--ink);text-decoration:none;padding:8px 12px;border-radius:8px;font-size:15px}
nav.menu a:hover,nav.menu a.on{background:var(--soft);color:var(--acc)}
main{padding-bottom:40px}
footer{border-top:1px solid var(--line);padding:32px 0 44px;color:var(--mute);font-size:14.5px}
footer .wrap{display:flex;gap:24px;justify-content:space-between;flex-wrap:wrap}
footer a{color:var(--mute);margin-right:14px}
/* beranda */
.hero{padding:clamp(36px,6vw,72px) 0 28px;border-bottom:1px solid var(--line)}
.hero h1{font-size:clamp(34px,5vw,52px);margin:0 0 14px;max-width:20ch}
.hero p{font-size:19px;color:var(--mute);max-width:60ch;margin:0}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:22px}
.chips a{border:1px solid var(--line);border-radius:99px;padding:6px 14px;text-decoration:none;font-size:14.5px;color:var(--ink)}
.chips a:hover{border-color:var(--acc);color:var(--acc)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;margin-top:30px}
.card{border:1px solid var(--line);border-radius:16px;padding:20px 22px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:var(--ink);background:var(--bg);transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--acc);transform:translateY(-2px)}
.card .cat{font-size:13px;color:var(--acc);font-weight:600}
.card h2,.card h3{font-size:22px;margin:0}
.card p{margin:0;color:var(--mute);font-size:15.5px;line-height:1.55}
.card .meta{margin-top:auto;font-size:13.5px;color:var(--mute)}
.sec-h{margin:44px 0 0;font-size:28px}
/* artikel */
.art{max-width:760px;margin:0 auto;padding:clamp(28px,5vw,56px) 0 0}
.crumb{font-size:14px;color:var(--mute)}
.crumb a{color:var(--mute)}
.art h1{font-size:clamp(32px,4.6vw,46px);margin:10px 0 12px}
.art .lead{font-size:20px;color:var(--mute);margin:0 0 16px}
.art .meta{font-size:14.5px;color:var(--mute);padding-bottom:18px;border-bottom:1px solid var(--line)}
.art h2{font-size:28px;margin:40px 0 10px}
.art h3{font-size:21px;margin:28px 0 6px}
.art p,.art li{max-width:70ch}
.art ol,.art ul{padding-left:22px}
.art li{margin:6px 0}
.toc{background:var(--soft);border-radius:14px;padding:14px 20px;margin:24px 0}
.toc b{font-size:14px}
.toc ol{margin:6px 0 0;list-style:none;padding-left:0}
.note,.warn{border-radius:12px;padding:14px 18px;margin:18px 0;font-size:16px}
.note{background:var(--soft);border-left:4px solid var(--acc)}
.warn{background:var(--warn);border-left:4px solid var(--warnb)}
.cmd{display:flex;align-items:stretch;background:var(--code);border-radius:12px;overflow:hidden;margin:10px 0 14px}
.cmd code{flex:1;color:#e6e8ff;padding:12px 14px;font:14.5px/1.55 ui-monospace,"JetBrains Mono",Consolas,monospace;white-space:pre;overflow-x:auto}
.cmd button{flex:none;border:0;background:#262c66;color:#fff;font:600 14px Inter,sans-serif;padding:0 16px;cursor:pointer;min-height:44px}
.cmd button.ok{background:#3ccf91;color:#0b1a12}
pre.code{background:var(--code);color:#e6e8ff;border-radius:12px;padding:14px 16px;overflow-x:auto;font:14px/1.55 ui-monospace,Consolas,monospace;position:relative}
code.i{background:var(--soft);padding:1px 6px;border-radius:5px;font-size:.92em}
table{width:100%;border-collapse:collapse;font-size:15.5px;margin:14px 0}
th,td{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--mute);font-weight:600;font-size:14px}
.related{max-width:760px;margin:48px auto 0}
.related .grid{grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin-top:14px}
.related .card h3{font-size:18px}
.page{max-width:760px;margin:0 auto;padding:clamp(28px,5vw,56px) 0 0}
.page h1{font-size:clamp(32px,4.6vw,44px);margin:0 0 14px}
@media(max-width:600px){body{font-size:16.5px}nav.menu{margin-left:0;width:100%;overflow-x:auto;flex-wrap:nowrap}nav.menu a{flex:none}table{font-size:14px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = """
document.addEventListener('click',async e=>{const b=e.target.closest('.copy');if(!b)return;const t=b.previousElementSibling.textContent;
try{await navigator.clipboard.writeText(t)}catch(_){const r=document.createRange();r.selectNodeContents(b.previousElementSibling);const s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy')}catch(__){}}
b.textContent='Tersalin';b.classList.add('ok');setTimeout(()=>{b.textContent='Salin';b.classList.remove('ok')},1500)});
"""

MENU = [("/", "Beranda"), ("/tutorial/", "Tutorial"), ("/aplikasi/", "Aplikasi"), ("/tentang/", "Tentang"), ("/kontak/", "Kontak")]


def layout(title, desc, body, path, active="/", jsonld=None, og_type="website"):
    url = SITE + path
    nav = "".join(f'<a href="{h}"{" class=\"on\"" if h == active else ""}>{t}</a>' for h, t in MENU)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    full_title = title if title == NAME else f"{title} · {NAME}"
    return f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}">
<meta name="google-adsense-account" content="{ADSENSE}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}" crossorigin="anonymous"></script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Spectral:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%231d2bd8'/%3E%3Ctext x='16' y='23' font-size='20' text-anchor='middle' fill='white' font-family='Georgia'%3EP%3C/text%3E%3C/svg%3E">
{ld}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/"><span class="logo">P</span>{NAME}</a><nav class="menu">{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><b>{NAME}</b> · {TAGLINE}<br>© {date.today().year} Petrus Mulyono</div>
<div><a href="/tentang/">Tentang</a><a href="/kontak/">Kontak</a><a href="/kebijakan-privasi/">Kebijakan Privasi</a><a href="/syarat-penggunaan/">Syarat Penggunaan</a><a href="/sitemap.xml">Peta situs</a></div></div></footer>
<script src="/assets/site.js" defer></script>
</body></html>"""


def card(a, h="h2"):
    return f"""<a class="card" href="/{a['slug']}/"><span class="cat">{a['cat']}</span><{h}>{html.escape(a['title'])}</{h}><p>{html.escape(a['desc'])}</p><span class="meta">{tgl(a['date'])} · {a['min']} menit baca</span></a>"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    (OUT / "assets/style.css").write_text(CSS, encoding="utf-8")
    (OUT / "assets/site.js").write_text(JS, encoding="utf-8")
    arts = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
    for a in arts:
        a["body"] = expand(a["body"])
        a["min"] = max(3, round(words(a["body"]) / 200))
    cats = []
    for a in arts:
        if a["cat"] not in cats:
            cats.append(a["cat"])
    urls = ["/"]

    # artikel
    for a in arts:
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', a["body"])
        toc = ("<nav class=\"toc\"><b>Isi artikel</b><ol>" + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads) + "</ol></nav>") if len(heads) >= 3 else ""
        rel = [x for x in arts if x is not a and x["cat"] == a["cat"]][:3] or [x for x in arts if x is not a][:3]
        if len(rel) < 3:
            rel += [x for x in arts if x is not a and x not in rel][: 3 - len(rel)]
        body = f"""<article class="art wrap"><div class="crumb"><a href="/">Beranda</a> › <a href="/tutorial/#{re.sub('[^a-z0-9]+','-',a['cat'].lower())}">{a['cat']}</a></div>
<h1>{html.escape(a['title'])}</h1><p class="lead">{html.escape(a['desc'])}</p>
<div class="meta">Oleh Petrus Mulyono · {tgl(a['date'])} · {a['min']} menit baca</div>
{toc}{a['body']}</article>
<section class="related wrap"><h2 class="sec-h" style="margin-top:0">Baca juga</h2><div class="grid">{''.join(card(x,'h3') for x in rel)}</div></section>"""
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
              "datePublished": a["date"], "author": {"@type": "Person", "name": "Petrus Mulyono"},
              "publisher": {"@type": "Organization", "name": NAME}, "mainEntityOfPage": f"{SITE}/{a['slug']}/", "inLanguage": "id"}
        d = OUT / a["slug"]
        d.mkdir()
        (d / "index.html").write_text(layout(a["title"], a["desc"], body, f"/{a['slug']}/", "/tutorial/", ld, "article"), encoding="utf-8")
        urls.append(f"/{a['slug']}/")

    # beranda
    chips = "".join(f'<a href="/tutorial/#{re.sub("[^a-z0-9]+","-",c.lower())}">{c}</a>' for c in cats)
    home = f"""<section class="hero"><div class="wrap"><h1>Belajar memakai agen AI untuk bekerja lebih ringan</h1>
<p>Tutorial langkah demi langkah dalam bahasa Indonesia: memasang agen Hermes, menyambungkannya ke YouTube, Facebook, dan Instagram, sampai membangun kantor AI sendiri. Semua dicoba langsung sebelum ditulis.</p>
<div class="chips">{chips}</div></div></section>
<div class="wrap"><h2 class="sec-h">Artikel terbaru</h2><div class="grid">{''.join(card(a) for a in arts)}</div></div>"""
    (OUT / "index.html").write_text(layout(NAME, TAGLINE, home, "/", "/", {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE, "inLanguage": "id"}), encoding="utf-8")

    # daftar tutorial per kategori
    secs = "".join(f'<h2 class="sec-h" id="{re.sub("[^a-z0-9]+","-",c.lower())}">{c}</h2><div class="grid">{"".join(card(a,"h3") for a in arts if a["cat"]==c)}</div>' for c in cats)
    tut = f'<div class="wrap"><div class="page" style="max-width:none"><h1>Semua tutorial</h1><p style="color:var(--mute);max-width:60ch">{len(arts)} artikel, dikelompokkan per topik.</p></div>{secs}</div>'
    (OUT / "tutorial").mkdir()
    (OUT / "tutorial/index.html").write_text(layout("Semua tutorial", "Daftar lengkap tutorial Petra AI tentang agen Hermes, otomasi media sosial, dan AI untuk UMKM.", tut, "/tutorial/", "/tutorial/"), encoding="utf-8")
    urls.append("/tutorial/")

    # halaman statis
    for p in PAGES:
        d = OUT / p["slug"]
        d.mkdir()
        body = f'<div class="page wrap"><h1>{html.escape(p["title"])}</h1>{expand(p["body"])}</div>'
        (d / "index.html").write_text(layout(p["title"], p["desc"], body, f"/{p['slug']}/", f"/{p['slug']}/"), encoding="utf-8")
        urls.append(f"/{p['slug']}/")

    # 404
    (OUT / "404.html").write_text(layout("Halaman tidak ditemukan", "Halaman tidak ditemukan.", '<div class="page wrap"><h1>Halaman tidak ditemukan</h1><p>Coba kembali ke <a href="/">beranda</a> atau lihat <a href="/tutorial/">semua tutorial</a>.</p></div>', "/404.html"), encoding="utf-8")

    today = date.today().isoformat()
    sm = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (OUT / "ads.txt").write_text(f"google.com, {ADSENSE.replace('ca-','')}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    total = sum(words(a["body"]) for a in arts)
    print(f"{len(arts)} artikel, {len(PAGES)} halaman, total {total} kata -> {OUT}")
    for a in arts:
        print(f"  {words(a['body']):5d} kata  /{a['slug']}/")


if __name__ == "__main__":
    build()
