D = "2026-12-07"
YT_AUTH = """from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
creds = flow.run_local_server(port=0)
open("token.json", "w").write(creds.to_json())
print("token.json berhasil dibuat")"""

YT_UP = """#!/usr/bin/env python3
# yt_upload.py  -  unggah video ke YouTube
# Pakai: python yt_upload.py video.mp4 "Judul" "Deskripsi" public
import sys
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN = "/root/youtube/token.json"

video, title, desc = sys.argv[1], sys.argv[2], sys.argv[3]
privacy = sys.argv[4] if len(sys.argv) > 4 else "private"

creds = Credentials.from_authorized_user_file(TOKEN, SCOPES)
if creds.expired and creds.refresh_token:
    creds.refresh(Request())
    open(TOKEN, "w").write(creds.to_json())

yt = build("youtube", "v3", credentials=creds)
body = {
    "snippet": {"title": title, "description": desc, "categoryId": "22"},
    "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False},
}
req = yt.videos().insert(part="snippet,status", body=body,
                         media_body=MediaFileUpload(video, chunksize=-1, resumable=True))
resp = None
while resp is None:
    status, resp = req.next_chunk()
print("Berhasil: https://youtu.be/" + resp["id"])"""

import html as _h
def code(s):
    return f'<pre class="code">{_h.escape(s)}</pre>'

A2 = [
{"slug": "cara-integrasi-hermes-agent-dengan-youtube", "cat": "Integrasi Media Sosial", "date": D,
"title": "Cara Integrasi Hermes Agent dengan YouTube (Upload Video Otomatis)",
"desc": "Sambungkan Hermes Agent ke channel YouTube lewat YouTube Data API supaya agen bisa mengunggah video sendiri dari VPS, lengkap dengan skrip Python siap pakai.",
"body": f"""
<p>Setelah Hermes Agent berjalan, salah satu pekerjaan paling berguna yang bisa diserahkan kepadanya adalah mengunggah video ke YouTube. Saya memakai cara ini untuk channel Shorts saya: video jadi disimpan di VPS, lalu agen mengunggahnya sendiri dengan judul dan deskripsi yang sudah disiapkan.</p>
<p>Caranya memakai <b>YouTube Data API</b> resmi dari Google. Ada tiga bagian: menyiapkan proyek di Google Cloud, membuat token izin sekali saja, lalu memberi Hermes skrip untuk mengunggah.</p>
<h2 id="cloud">1. Siapkan proyek Google Cloud</h2>
<ol><li>Buka Google Cloud Console dan buat proyek baru, misalnya <code class="i">hermes-youtube</code>.</li>
<li>Buka menu APIs &amp; Services → Library, cari <b>YouTube Data API v3</b>, lalu klik Enable.</li>
<li>Buka bagian OAuth consent screen (Google Auth Platform). Isi nama aplikasi dan email Anda, pilih tipe External, lalu tambahkan email Google Anda sebagai test user.</li>
<li>Buka Credentials → Create Credentials → OAuth client ID, pilih tipe <b>Desktop app</b>, lalu unduh file JSON-nya. Ganti namanya menjadi <code class="i">client_secret.json</code>.</li></ol>
[[cmd: https://console.cloud.google.com]]
<div class="note">Selama aplikasi masih berstatus Testing, token izin biasanya kedaluwarsa setelah sekitar 7 hari. Untuk pemakaian rutin, ubah status aplikasi menjadi <b>In production</b> di halaman OAuth consent screen.</div>
<h2 id="token">2. Buat token izin di komputer</h2>
<p>VPS tidak punya peramban, jadi izin pertama kita buat di komputer biasa. Pasang Python di komputer Anda, taruh <code class="i">client_secret.json</code> di satu folder, lalu pasang pustakanya:</p>
[[cmd: pip install google-auth-oauthlib google-api-python-client]]
<p>Simpan kode berikut sebagai <code class="i">auth.py</code> di folder yang sama, lalu jalankan dengan <code class="i">python auth.py</code>. Peramban akan terbuka. Pilih akun Google pemilik channel, lalu izinkan.</p>
{code(YT_AUTH)}
<p>Hasilnya adalah file <code class="i">token.json</code>. File ini setara dengan kunci channel Anda, jadi jangan pernah membagikannya.</p>
<h2 id="vps">3. Pindahkan token ke VPS dan pasang pustaka</h2>
<p>Di VPS, buat folder dan lingkungan Python khusus:</p>
[[cmd: mkdir -p /root/youtube && cd /root/youtube && python3 -m venv venv]]
[[cmd: /root/youtube/venv/bin/pip install google-auth-oauthlib google-api-python-client]]
<p>Kirim <code class="i">token.json</code> dari komputer ke VPS. Dari Command Prompt Windows, ganti <code class="i">IP_VPS</code> dengan alamat VPS Anda:</p>
[[cmd: scp token.json root@IP_VPS:/root/youtube/]]
<h2 id="skrip">4. Skrip unggah</h2>
<p>Simpan kode berikut sebagai <code class="i">/root/youtube/yt_upload.py</code>. Skrip ini memperbarui token secara otomatis kalau sudah kedaluwarsa, lalu mengunggah video.</p>
{code(YT_UP)}
<p>Coba unggah satu video sebagai private dulu:</p>
[[cmd: /root/youtube/venv/bin/python /root/youtube/yt_upload.py video.mp4 "Tes unggah" "Tes dari VPS" private]]
<h2 id="hermes">5. Ajari Hermes memakainya</h2>
<p>Setelah tes berhasil, beri tahu Hermes cara memakai skrip ini. Kirim pesan seperti ini lewat Telegram atau terminal, lalu minta ia menyimpannya sebagai keterampilan:</p>
<div class="note">"Kalau saya minta mengunggah video ke YouTube, jalankan <code class="i">/root/youtube/venv/bin/python /root/youtube/yt_upload.py FILE "JUDUL" "DESKRIPSI" public</code>. Tanyakan judul dan deskripsi dulu kalau belum saya berikan. Laporkan tautan videonya setelah selesai. Simpan ini sebagai keterampilan."</div>
<p>Mulai sekarang Anda cukup berkata "unggah video kemarin ke YouTube", dan Hermes menjalankan skripnya sendiri.</p>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td><code class="i">invalid_grant</code></td><td>Token kedaluwarsa. Ulangi langkah 2 dan ubah status aplikasi ke In production.</td></tr>
<tr><td><code class="i">quotaExceeded</code></td><td>Jatah API harian habis. Tunggu sampai jatah direset keesokan harinya.</td></tr>
<tr><td>Video terkunci sebagai private</td><td>Pada sebagian proyek API yang belum diaudit, YouTube menahan video sebagai private. Ajukan audit lewat formulir YouTube API Services, atau ubah status video secara manual di YouTube Studio.</td></tr>
<tr><td><code class="i">403 forbidden</code></td><td>Pastikan akun yang memberi izin adalah pemilik channel.</td></tr></table>
"""},

{"slug": "cara-integrasi-hermes-agent-dengan-halaman-facebook", "cat": "Integrasi Media Sosial", "date": D,
"title": "Cara Integrasi Hermes Agent dengan Halaman Facebook",
"desc": "Hubungkan Hermes Agent ke Halaman Facebook lewat Graph API supaya agen bisa memposting teks dan video ke Halaman Anda secara otomatis.",
"body": """
<p>Facebook tidak mengizinkan aplikasi memposting otomatis ke profil pribadi, tetapi mengizinkannya untuk <b>Halaman</b> (Page). Jadi kalau Anda ingin Hermes Agent mengunggah video atau posting rutin, siapkan dulu Halaman Facebook untuk usaha atau channel Anda.</p>
<p>Kita akan memakai Graph API resmi dari Meta. Prosesnya: membuat aplikasi di Meta for Developers, mengambil token Halaman, lalu memberi Hermes perintah untuk memposting.</p>
<div class="note">Tampilan dasbor Meta cukup sering berubah. Kalau nama menu di layar Anda sedikit berbeda, cari menu dengan arti yang sama.</div>
<h2 id="siapkan">1. Yang perlu disiapkan</h2>
<ul><li>Halaman Facebook yang Anda kelola sebagai admin.</li><li>Akun Meta for Developers. Daftar gratis dengan akun Facebook Anda.</li><li>Hermes Agent yang sudah berjalan, sebaiknya di VPS.</li></ul>
[[cmd: https://developers.facebook.com/apps]]
<h2 id="app">2. Buat aplikasi Meta</h2>
<ol><li>Di halaman Apps, klik Create App.</li><li>Pilih kegunaan yang berhubungan dengan mengelola Halaman, misalnya "Manage everything on your Page".</li><li>Beri nama aplikasi, misalnya <code class="i">Hermes Posting</code>, lalu selesaikan pembuatannya.</li><li>Catat <b>App ID</b> dan <b>App Secret</b> dari menu App settings → Basic.</li></ol>
<p>Selama aplikasi dipakai untuk Halaman milik Anda sendiri dan Anda tercatat sebagai admin aplikasi, Anda bisa langsung mengujinya tanpa menunggu peninjauan aplikasi.</p>
<h2 id="token">3. Ambil token Halaman</h2>
<p>Buka Graph API Explorer, pilih aplikasi Anda, pilih <b>User Token</b>, lalu tambahkan tiga izin ini:</p>
[[cmd: pages_show_list]]
[[cmd: pages_read_engagement]]
[[cmd: pages_manage_posts]]
[[cmd: https://developers.facebook.com/tools/explorer]]
<p>Klik Generate Access Token dan pilih Halaman Anda. Token yang muncul hanya berlaku singkat. Tukar menjadi token jangka panjang dengan membuka alamat berikut di peramban, setelah mengganti tiga nilai di dalamnya:</p>
[[cmd: https://graph.facebook.com/v26.0/oauth/access_token?grant_type=fb_exchange_token&client_id=APP_ID&client_secret=APP_SECRET&fb_exchange_token=TOKEN_SINGKAT]]
<p>Dengan token jangka panjang itu, minta daftar Halaman Anda di Graph API Explorer:</p>
[[cmd: me/accounts]]
<p>Hasilnya berisi <b>id</b> Halaman dan <b>access_token</b> Halaman. Token Halaman yang didapat dari token pengguna jangka panjang biasanya tidak kedaluwarsa selama Anda tidak mengganti kata sandi atau mencabut izin.</p>
<div class="warn">Token Halaman sama berharganya dengan kata sandi Halaman Anda. Jangan menempelkannya di chat, video, atau GitHub. Blur saat merekam layar.</div>
<h2 id="simpan">4. Simpan token di VPS</h2>
<p>Simpan token di file yang hanya bisa dibaca root:</p>
[[cmd: mkdir -p /root/facebook && nano /root/facebook/fb.env]]
<p>Isi file dengan dua baris berikut, ganti dengan nilai Anda, lalu simpan dengan <code class="i">Ctrl+O</code> dan keluar dengan <code class="i">Ctrl+X</code>:</p>
<pre class="code">FB_PAGE_ID=ID_HALAMAN
FB_PAGE_TOKEN=TOKEN_HALAMAN</pre>
[[cmd: chmod 600 /root/facebook/fb.env]]
<h2 id="posting">5. Coba posting dari VPS</h2>
<p>Posting teks ke Halaman:</p>
[[cmd: source /root/facebook/fb.env && curl -X POST "https://graph.facebook.com/v26.0/$FB_PAGE_ID/feed" -d "message=Halo dari Hermes" -d "access_token=$FB_PAGE_TOKEN"]]
<p>Unggah video ke Halaman:</p>
[[cmd: source /root/facebook/fb.env && curl -X POST "https://graph-video.facebook.com/v26.0/$FB_PAGE_ID/videos" -F "access_token=$FB_PAGE_TOKEN" -F "title=Judul video" -F "description=Deskripsi video" -F "source=@/root/video.mp4"]]
<p>Kalau berhasil, Facebook membalas dengan sebuah <code class="i">id</code>. Untuk video yang sangat besar, Meta menyarankan metode unggah bertahap (resumable upload) yang dijelaskan di dokumentasi Video API.</p>
<h2 id="hermes">6. Ajari Hermes</h2>
<p>Kirim instruksi ini kepada Hermes dan minta ia menyimpannya sebagai keterampilan:</p>
<div class="note">"Untuk memposting ke Halaman Facebook, baca token dari /root/facebook/fb.env, lalu pakai Graph API: endpoint /feed untuk teks dan graph-video.facebook.com /videos untuk video. Selalu tunjukkan draf caption kepada saya dulu sebelum memposting. Jangan pernah menampilkan isi token."</div>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>Error izin (code 200 atau 10)</td><td>Ulangi langkah 3 dan pastikan ketiga izin sudah dicentang serta Halaman yang benar dipilih.</td></tr>
<tr><td>Token tidak valid (code 190)</td><td>Token kedaluwarsa atau dicabut. Ambil ulang token Halaman.</td></tr>
<tr><td>Video gagal diunggah</td><td>Gunakan MP4. Untuk file besar, pakai metode resumable upload.</td></tr></table>
<p>Halaman Facebook juga menjadi jembatan untuk Instagram. Lanjutkan ke <a href="/cara-integrasi-hermes-agent-dengan-instagram/">Cara Integrasi Hermes Agent dengan Instagram</a>.</p>
"""},

{"slug": "cara-integrasi-hermes-agent-dengan-instagram", "cat": "Integrasi Media Sosial", "date": D,
"title": "Cara Integrasi Hermes Agent dengan Instagram (Posting Reels Otomatis)",
"desc": "Sambungkan Hermes Agent ke akun Instagram profesional lewat Instagram API supaya agen bisa menerbitkan Reels dan foto otomatis dari VPS.",
"body": """
<p>Instagram menyediakan API resmi untuk menerbitkan foto, video, dan Reels, tetapi hanya untuk <b>akun profesional</b> (Bisnis atau Kreator). Di artikel ini kita menyambungkan Hermes Agent ke akun Instagram supaya ia bisa memposting Reels sendiri.</p>
<div class="note">Langkah di bawah memakai "Instagram API with Instagram Login", jalur paling sederhana untuk akun milik sendiri. Tampilan dasbor Meta bisa berubah, jadi cari menu dengan arti yang sama kalau namanya sedikit berbeda.</div>
<h2 id="pro">1. Ubah akun menjadi profesional</h2>
<p>Di aplikasi Instagram, buka Pengaturan → Jenis akun dan alat → Beralih ke akun profesional. Pilih Kreator atau Bisnis. Gratis dan bisa dikembalikan kapan saja.</p>
<h2 id="app">2. Tambahkan Instagram ke aplikasi Meta</h2>
<ol><li>Buka Meta for Developers. Pakai aplikasi yang sama dengan integrasi Facebook, atau buat aplikasi baru.</li><li>Tambahkan produk Instagram, lalu pilih pengaturan API dengan Instagram Login.</li><li>Tambahkan akun Instagram Anda dan izinkan aksesnya.</li><li>Buat token akses untuk akun tersebut, lalu salin tokennya.</li></ol>
[[cmd: https://developers.facebook.com/apps]]
<p>Izin yang dibutuhkan untuk menerbitkan konten:</p>
[[cmd: instagram_business_basic]]
[[cmd: instagram_business_content_publish]]
<h2 id="id">3. Cari ID akun Instagram</h2>
<p>Di VPS, simpan token di file khusus seperti pada integrasi Facebook:</p>
[[cmd: mkdir -p /root/instagram && nano /root/instagram/ig.env]]
<pre class="code">IG_TOKEN=TOKEN_INSTAGRAM</pre>
[[cmd: chmod 600 /root/instagram/ig.env]]
<p>Lalu tanyakan ID akun Anda:</p>
[[cmd: source /root/instagram/ig.env && curl "https://graph.instagram.com/v26.0/me?fields=user_id,username&access_token=$IG_TOKEN"]]
<p>Tambahkan nilai <code class="i">user_id</code> ke file <code class="i">ig.env</code> sebagai baris <code class="i">IG_ID=...</code>.</p>
<h2 id="url">4. Video harus punya alamat publik</h2>
<p>Ini bagian yang sering membuat orang bingung. Instagram tidak menerima unggahan file langsung untuk cara standar. Instagram mengambil sendiri videonya dari sebuah <b>alamat https publik</b>. Kalau VPS Anda sudah punya domain dengan Caddy, taruh video di folder yang disajikan web server, misalnya:</p>
[[cmd: https://domainkamu.com/media/reels-1.mp4]]
<p>Hapus video dari folder itu setelah diterbitkan supaya tidak menumpuk.</p>
<h2 id="terbit">5. Terbitkan Reels dalam tiga langkah</h2>
<p><b>Langkah A: buat wadah (container).</b> Instagram mulai mengambil dan memproses video.</p>
[[cmd: source /root/instagram/ig.env && curl -X POST "https://graph.instagram.com/v26.0/$IG_ID/media" -d "media_type=REELS" -d "video_url=https://domainkamu.com/media/reels-1.mp4" -d "caption=Caption Reels kamu" -d "access_token=$IG_TOKEN"]]
<p>Balasannya berisi <code class="i">id</code> wadah. Catat nilainya.</p>
<p><b>Langkah B: tunggu sampai siap.</b> Ulangi setiap 30 detik sampai statusnya <code class="i">FINISHED</code>.</p>
[[cmd: curl "https://graph.instagram.com/v26.0/ID_WADAH?fields=status_code&access_token=$IG_TOKEN"]]
<p><b>Langkah C: terbitkan.</b></p>
[[cmd: curl -X POST "https://graph.instagram.com/v26.0/$IG_ID/media_publish" -d "creation_id=ID_WADAH" -d "access_token=$IG_TOKEN"]]
<h2 id="batas">Batas dan masa berlaku token</h2>
<ul><li>Instagram membatasi jumlah posting lewat API per 24 jam. Untuk akun pribadi atau usaha kecil, batas ini jauh di atas kebutuhan harian.</li><li>Token Instagram jangka panjang berlaku sekitar 60 hari dan bisa diperpanjang sebelum habis. Minta Hermes mengingatkan Anda, atau jadwalkan perpanjangan otomatis.</li></ul>
<h2 id="hermes">6. Ajari Hermes</h2>
<div class="note">"Untuk menerbitkan Reels ke Instagram: salin video ke folder media web server, buat wadah dengan media_type=REELS, cek status_code setiap 30 detik sampai FINISHED, lalu panggil media_publish. Baca token dari /root/instagram/ig.env dan jangan pernah menampilkannya. Tunjukkan draf caption ke saya sebelum menerbitkan."</div>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>Status ERROR pada wadah</td><td>Pastikan video MP4 dengan rasio 9:16 dan alamatnya bisa dibuka publik tanpa login.</td></tr>
<tr><td>Izin ditolak</td><td>Pastikan akun sudah profesional dan izin content_publish sudah diberikan saat membuat token.</td></tr>
<tr><td>Token kedaluwarsa</td><td>Buat token baru di dasbor Meta, lalu perbarui file ig.env.</td></tr></table>
"""},

{"slug": "cara-menghubungkan-hermes-agent-ke-telegram", "cat": "Memasang Hermes", "date": D,
"title": "Cara Menghubungkan Hermes Agent ke Telegram",
"desc": "Buat bot Telegram pribadi supaya Anda bisa memberi perintah ke Hermes Agent dari HP, di mana saja, tanpa membuka terminal.",
"body": """
<p>Hermes Agent paling enak dipakai lewat aplikasi pesan. Dengan Telegram, Anda bisa memberi tugas ke agen dari HP saat sedang di luar rumah, dan agen membalas seperti teman chat biasa.</p>
<h2 id="bot">1. Buat bot di BotFather</h2>
<ol><li>Buka Telegram dan cari akun resmi <b>@BotFather</b> (bercentang biru).</li><li>Kirim perintah <code class="i">/newbot</code>.</li><li>Isi nama bot, misalnya Miky Asisten, lalu username yang berakhiran <code class="i">bot</code>, misalnya <code class="i">miky_asisten_bot</code>.</li><li>BotFather memberi Anda <b>token bot</b>. Salin dan simpan baik-baik.</li></ol>
[[cmd: /newbot]]
<div class="warn">Siapa pun yang memegang token bot bisa mengendalikan bot Anda. Jangan bagikan dan blur saat merekam layar.</div>
<h2 id="id">2. Cari ID Telegram Anda</h2>
<p>Supaya hanya Anda yang bisa memerintah agen, Hermes perlu tahu ID akun Telegram Anda. Kirim pesan apa saja ke bot pencari ID seperti <b>@userinfobot</b>, lalu catat angka ID yang dibalasnya.</p>
<h2 id="setup">3. Jalankan wizard gateway</h2>
<p>Di terminal tempat Hermes terpasang, jalankan:</p>
[[cmd: hermes gateway setup]]
<p>Pilih Telegram, tempel token bot, lalu masukkan ID Telegram Anda sebagai pengguna yang diizinkan.</p>
<h2 id="jalan">4. Nyalakan gateway</h2>
[[cmd: hermes gateway run]]
<p>Buka bot Anda di Telegram dan kirim <i>"Halo"</i>. Kalau Hermes membalas, sambungan berhasil.</p>
<p>Di VPS atau STB, jalankan gateway di dalam sesi tmux supaya tetap hidup setelah terminal ditutup:</p>
[[cmd: tmux new -s hermes]]
<p>Di dalam sesi itu jalankan <code class="i">hermes gateway run</code>, lalu tekan <code class="i">Ctrl+B</code> kemudian <code class="i">D</code> untuk keluar tanpa mematikannya.</p>
<h2 id="tips">Tips memakai Hermes lewat Telegram</h2>
<ul><li>Beri tugas yang jelas dan lengkap dalam satu pesan.</li><li>Minta Hermes menyimpan cara kerja yang berulang sebagai keterampilan, supaya Anda tidak perlu menjelaskan ulang.</li><li>Untuk pekerjaan yang mengubah sesuatu, misalnya memposting atau menghapus file, minta Hermes selalu menunjukkan rencananya dulu.</li></ul>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>Bot tidak membalas</td><td>Pastikan <code class="i">hermes gateway run</code> masih berjalan. Cek dengan <code class="i">tmux attach -t hermes</code>.</td></tr>
<tr><td>Bot menolak perintah</td><td>ID Telegram yang diizinkan salah. Jalankan ulang <code class="i">hermes gateway setup</code>.</td></tr>
<tr><td>Balasan lambat atau error 429</td><td>Model gratis sedang ramai atau jatahnya habis. Ganti model dengan <code class="i">hermes model</code>.</td></tr></table>
"""},
]
