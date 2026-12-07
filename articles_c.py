D = "2026-12-07"
A3 = [
{"slug": "cara-membuat-kantor-ai-dan-menyambungkan-hermes", "cat": "Kantor & Otomasi", "date": D,
"title": "Cara Membuat Kantor AI dan Menyambungkan Hermes Agent",
"desc": "Bangun kantor virtual berisi denah divisi, agen yang bekerja dan berjalan-jalan, daftar tugas, laporan, dan chat bersuara dengan agen Hermes di VPS sendiri.",
"body": """
<p>Saat agen AI mulai mengerjakan banyak hal, Anda butuh satu tempat untuk melihat semuanya: siapa sedang bekerja, tugas apa yang menunggu, dan laporan apa yang sudah masuk. Karena itu saya membuat <b>kantor AI</b>: dasbor berbentuk denah kantor tempat agen-agen terlihat duduk di meja saat bekerja dan berjalan-jalan saat menganggur.</p>
<h2 id="fitur">Isi kantor AI</h2>
<ul><li><b>Denah kantor</b> dengan ruang divisi, ruang pemilik, ruang manajer, lounge, dan ruang istirahat.</li><li><b>Status tim</b>: siapa sedang bekerja dan siapa menganggur.</li><li><b>Tugas, hasil, dan laporan</b> dari agen, termasuk laporan yang perlu Anda tinjau.</li><li><b>Chat dengan agen</b>, bisa diketik atau diucapkan lewat mikrofon, dan balasannya bisa dibacakan.</li><li><b>Log aktivitas</b> dan <b>briefing harian</b>.</li></ul>
<p>Kantor ini sendiri <b>tidak memakai token AI</b>. Token baru terpakai saat agen benar-benar mengerjakan chat atau tugas.</p>
<h2 id="syarat">Yang perlu disiapkan</h2>
<ul><li>VPS Ubuntu dengan akses root.</li><li>Hermes Agent yang sudah berjalan di VPS itu. Lihat <a href="/cara-install-hermes-agent-di-vps-hostinger/">panduan VPS Hostinger</a>.</li><li>Domain sendiri untuk alamat kantor.</li></ul>
<h2 id="dns">1. Tambahkan alamat kantor di DNS</h2>
<p>Di pengaturan DNS domain Anda, tambahkan record tipe A dengan nama <code class="i">kantor</code> yang mengarah ke IP VPS.</p>
[[cmd: kantor]]
<p>Cek juga apakah VPS sudah memakai Caddy sebagai web server:</p>
[[cmd: ss -tlnp | grep -E ':(80|443) ']]
<p>Kalau belum ada web server sama sekali, pasang Caddy:</p>
[[cmd: apt update && apt install -y caddy]]
<h2 id="pasang">2. Pasang kantor</h2>
<p>Ganti <code class="i">domainkamu.com</code> dengan domain Anda, lalu jalankan:</p>
[[cmd: cd /opt && git clone https://github.com/petrusmulyono3-spec/petra-office-v2.git && cd petra-office-v2 && OFFICE_DOMAIN=kantor.domainkamu.com bash install.sh]]
<p>Anda akan diminta membuat kata sandi kantor dua kali. Skrip pemasang menyalakan kantor sebagai layanan sistem, lalu menambahkan alamat kantor ke Caddy. Sebelum mengubah konfigurasi Caddy, skrip membuat cadangan dan memeriksa konfigurasi baru. Kalau ada yang salah, konfigurasi otomatis dikembalikan.</p>
<p>Buka alamat kantor Anda di Chrome dan masuk dengan kata sandi tadi.</p>
<h2 id="sambung">3. Sambungkan agen Hermes</h2>
[[cmd: cd /opt/petra-office-v2 && bash pasang-miky.sh]]
<p>Perintah ini memasang jadwal pengecekan setiap menit. Pengecekan ini <b>tidak memakai AI</b>: VPS hanya melihat apakah ada chat atau tugas baru. Kalau ada, barulah Hermes dibangunkan untuk mengerjakannya. Kalau tidak ada, tidak ada token yang terpakai. Cara kerjanya dibahas di artikel <a href="/cara-menghemat-token-agen-ai/">Cara Menghemat Token Agen AI</a>.</p>
<h2 id="uji">4. Uji dan ngobrol pakai suara</h2>
<ol><li>Ketik pesan di kolom chat bawah, misalnya <i>"Halo, ini tes dari kantor baru."</i></li><li>Dalam 1–2 menit, balasan agen muncul di panel kanan.</li><li>Klik <b>Suara</b> supaya balasan dibacakan, atau <b>Mode ngobrol</b> supaya Anda bisa bicara bolak-balik tanpa menyentuh layar.</li></ol>
<p>Kalau belum ada balasan, lihat log pengecekan:</p>
[[cmd: tail -20 /var/log/miky-cek.log]]
<h2 id="atur">5. Ganti nama dan peran agen</h2>
<p>Daftar agen tersimpan di satu file. Ubah nama, peran, atau divisinya sesuai usaha Anda. Kantor langsung memakai daftar baru tanpa perlu dinyalakan ulang.</p>
[[cmd: nano /opt/petra-office-v2/data/team.json]]
<p>Untuk memperbarui kantor ke versi terbaru:</p>
[[cmd: cd /opt/petra-office-v2 && git pull && systemctl restart petra-office-v2]]
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>Halaman tidak bisa dibuka</td><td>Cek DNS dan status layanan dengan <code class="i">systemctl status petra-office-v2</code>.</td></tr>
<tr><td>Lupa kata sandi kantor</td><td>Hapus file <code class="i">.env</code> di folder kantor lalu jalankan <code class="i">bash install.sh</code> lagi.</td></tr>
<tr><td>Mikrofon tidak jalan</td><td>Pakai Chrome atau Edge, pastikan alamatnya https, lalu izinkan mikrofon lewat ikon gembok.</td></tr>
<tr><td>Agen tidak membalas</td><td>Lihat log pengecekan. Kalau tertulis hermes tidak ditemukan, Hermes belum terpasang untuk pengguna root.</td></tr></table>
"""},

{"slug": "model-ai-gratis-untuk-hermes-agent-openrouter", "cat": "Mengenal Agen AI", "date": D,
"title": "Model AI Gratis untuk Hermes Agent: Panduan OpenRouter",
"desc": "Cara memakai model AI gratis di OpenRouter sebagai otak Hermes Agent, kelebihan dan batasannya, serta kapan sebaiknya beralih ke model berbayar.",
"body": """
<p>Hermes Agent gratis, tetapi ia butuh model AI sebagai otaknya. Kabar baiknya, Anda bisa mulai tanpa biaya dengan model gratis di OpenRouter. Artikel ini menjelaskan cara memakainya dan batasan yang perlu Anda tahu.</p>
<h2 id="apa">Apa itu OpenRouter</h2>
<p>OpenRouter adalah layanan yang mengumpulkan ratusan model AI dari berbagai perusahaan dalam satu tempat. Anda cukup punya satu kunci API, lalu bisa berpindah model kapan saja. Sebagian model disediakan gratis, dan namanya selalu berakhiran <code class="i">:free</code>.</p>
<h2 id="langkah">Cara memakainya di Hermes</h2>
<ol><li>Daftar di OpenRouter dengan akun Google.</li><li>Buka halaman Keys, klik Create Key, lalu salin kunci yang muncul. Kunci hanya ditampilkan sekali.</li><li>Di terminal Hermes, jalankan pemilih model, pilih OpenRouter, tempel kuncinya, lalu pilih model berakhiran <code class="i">:free</code>.</li></ol>
[[cmd: https://openrouter.ai/settings/keys]]
[[cmd: hermes model]]
<p>Daftar model gratis yang tersedia saat ini bisa dilihat di sini:</p>
[[cmd: https://openrouter.ai/models?max_price=0]]
<h2 id="batas">Batasan model gratis</h2>
<ul><li><b>Jumlah permintaan per hari dibatasi.</b> Kalau jatahnya habis, Hermes akan menerima error 429 sampai jatahnya pulih.</li><li><b>Daftar model gratis berubah-ubah.</b> Model yang hari ini gratis bisa saja ditarik bulan depan.</li><li><b>Kadang lambat atau penuh</b> pada jam sibuk.</li><li><b>Kemampuannya beragam.</b> Sebagian model gratis cukup pintar untuk tugas sehari-hari, sebagian lagi sering salah saat menjalankan perintah bertahap.</li></ul>
<h2 id="tips">Tips supaya jatah gratis awet</h2>
<ul><li>Jangan biarkan agen mengecek sesuatu setiap menit dengan AI. Pakai pengecekan tanpa AI yang hanya membangunkan agen saat ada pekerjaan. Caranya ada di <a href="/cara-menghemat-token-agen-ai/">Cara Menghemat Token Agen AI</a>.</li><li>Kumpulkan beberapa permintaan menjadi satu pesan.</li><li>Simpan cara kerja berulang sebagai keterampilan supaya agen tidak perlu berpikir panjang setiap kali.</li></ul>
<h2 id="berbayar">Kapan beralih ke model berbayar</h2>
<p>Model gratis cocok untuk belajar, uji coba, dan pekerjaan ringan. Pertimbangkan model berbayar kalau agen mulai menangani hal yang berdampak langsung pada usaha, misalnya membalas pelanggan atau memposting atas nama merek Anda. Biaya model berbayar di OpenRouter dihitung per pemakaian, jadi Anda bisa mulai dengan saldo kecil dan memantau pengeluarannya di dasbor.</p>
"""},

{"slug": "cara-menghemat-token-agen-ai", "cat": "Kantor & Otomasi", "date": D,
"title": "Cara Menghemat Token Agen AI: Bangunkan Agen Hanya Saat Ada Pekerjaan",
"desc": "Agen AI yang mengecek tugas setiap menit bisa menghabiskan token meski tidak ada pekerjaan. Ini cara membuat pengecekan tanpa AI yang hanya membangunkan agen saat dibutuhkan.",
"body": """
<p>Saat pertama kali membuat agen yang bekerja otomatis, banyak orang memberi perintah seperti "cek tugas baru setiap 5 menit". Kedengarannya masuk akal, tetapi setiap pengecekan itu memanggil model AI. Artinya token terpakai 288 kali sehari, walaupun sebagian besar jawabannya cuma "tidak ada tugas".</p>
<p>Untuk model berbayar, itu pemborosan uang. Untuk model gratis, itu menghabiskan jatah harian sebelum ada pekerjaan yang benar-benar datang.</p>
<h2 id="ide">Ide dasarnya</h2>
<p>Pisahkan dua pekerjaan:</p>
<ol><li><b>Melihat apakah ada pekerjaan.</b> Ini cukup dilakukan skrip biasa, misalnya mengecek apakah ada file baru di folder tugas. Tidak butuh AI, tidak butuh token.</li><li><b>Mengerjakan pekerjaannya.</b> Hanya bagian ini yang memanggil agen AI.</li></ol>
<h2 id="contoh">Contoh skrip pengecek</h2>
<p>Ini versi sederhana dari pengecek yang saya pakai di kantor AI. Skrip memeriksa folder tugas. Kalau kosong, skrip langsung berhenti. Kalau ada isinya, barulah Hermes dijalankan.</p>
<pre class="code">#!/usr/bin/env bash
# cek-tugas.sh  -  dijalankan cron setiap menit
exec 9&gt;/tmp/cek-tugas.lock
flock -n 9 || exit 0                 # agen masih bekerja, jangan dobel
ls /root/tugas/*.md &gt;/dev/null 2&gt;&amp;1 || exit 0   # tidak ada tugas: selesai, 0 token
timeout 20m hermes -z "Kerjakan semua tugas di /root/tugas, lalu pindahkan yang selesai ke /root/selesai."</pre>
<p>Perintah <code class="i">hermes -z</code> menjalankan Hermes sekali jalan: ia mengerjakan pesan yang diberikan, lalu berhenti.</p>
<h2 id="cron">Menjadwalkan dengan cron</h2>
<p>Buat skripnya bisa dijalankan, lalu tambahkan ke cron supaya berjalan setiap menit:</p>
[[cmd: chmod +x /root/cek-tugas.sh]]
[[cmd: (crontab -l 2>/dev/null; echo "* * * * * /root/cek-tugas.sh >> /var/log/cek-tugas.log 2>&1") | crontab -]]
<p>Cek apakah jadwalnya sudah terpasang:</p>
[[cmd: crontab -l]]
<h2 id="hitung">Seberapa besar hematnya</h2>
<table><tr><th>Cara</th><th>Panggilan AI per hari, kalau ada 5 tugas</th></tr>
<tr><td>Agen mengecek sendiri tiap 5 menit</td><td>288 pengecekan + pengerjaan 5 tugas</td></tr>
<tr><td>Skrip pengecek tanpa AI</td><td>Hanya pengerjaan 5 tugas</td></tr></table>
<p>Selain hemat, cara ini juga lebih cepat bereaksi. Pengecekan bisa dilakukan setiap menit tanpa biaya tambahan, jadi tugas baru langsung dikerjakan.</p>
<h2 id="lain">Tips hemat lainnya</h2>
<ul><li>Pakai kunci <code class="i">flock</code> seperti contoh di atas supaya agen tidak berjalan dua kali bersamaan.</li><li>Beri batas waktu dengan <code class="i">timeout</code> supaya agen yang macet tidak berjalan selamanya.</li><li>Tulis instruksi kerja agen di satu file, misalnya panduan kerja, supaya pesan pemanggilnya tetap pendek.</li></ul>
"""},

{"slug": "cara-edit-video-tutorial-otomatis-hapus-bagian-diam", "cat": "Tips & Ide", "date": D,
"title": "Cara Edit Video Tutorial Otomatis: Hapus Bagian Diam dengan FFmpeg",
"desc": "Video tutorial panjang sering berisi jeda diam dan kalimat yang diulang. Ini cara memotongnya otomatis dengan FFmpeg dan auto-editor, tanpa aplikasi edit berbayar.",
"body": """
<p>Saat merekam tutorial 30 menit, sering kali sepertiga isinya adalah jeda: berpikir, menunggu program selesai, atau mengulang kalimat yang salah. Memotongnya satu per satu di aplikasi edit video bisa memakan waktu berjam-jam. Untungnya, sebagian besar pekerjaan ini bisa diotomatiskan.</p>
<h2 id="cara">Dua jenis potongan</h2>
<ul><li><b>Bagian diam</b> bisa dideteksi dari suara. Kalau volume di bawah batas tertentu selama lebih dari beberapa detik, bagian itu dibuang.</li><li><b>Kalimat yang salah dan diulang</b> lebih sulit, karena suaranya tidak diam. Untuk ini, suara diubah dulu menjadi teks lengkap dengan waktunya, lalu kalimat yang diulang ditandai dan dibuang.</li></ul>
<h2 id="pasang">1. Pasang alat yang dibutuhkan</h2>
<p>Di komputer Ubuntu atau VPS:</p>
[[cmd: sudo apt install -y ffmpeg python3-venv]]
[[cmd: python3 -m venv ~/editor && ~/editor/bin/pip install auto-editor]]
<h2 id="cek">2. Lihat dulu di mana saja bagian diamnya</h2>
<p>FFmpeg bisa mendaftar semua bagian yang sunyi lebih dari 1,5 detik tanpa mengubah video:</p>
[[cmd: ffmpeg -i video.mp4 -af silencedetect=noise=-30dB:d=1.5 -f null - 2>&1 | grep silence_]]
<p>Hasilnya berupa daftar waktu mulai dan selesai setiap jeda. Dari sini Anda bisa melihat seberapa banyak bagian yang akan terpotong.</p>
<h2 id="potong">3. Potong otomatis</h2>
<p>auto-editor membuang bagian diam dan menyisakan sedikit jeda supaya potongannya tidak terasa kasar:</p>
[[cmd: ~/editor/bin/auto-editor video.mp4 --margin 0.3s]]
<p>Hasilnya disimpan sebagai file baru dengan akhiran <code class="i">_ALTERED</code> di folder yang sama. File aslinya tidak diubah.</p>
<h2 id="ulang">4. Buang kalimat yang diulang</h2>
<p>Untuk menemukan kalimat yang salah ucap, ubah suara video menjadi teks dengan waktunya memakai model pengenal suara seperti Whisper. Setelah itu, cari kalimat yang muncul dua kali berdekatan: biasanya yang pertama adalah versi salah. Bagian ini cocok diserahkan ke agen AI, karena agen bisa membaca transkrip dan mengusulkan daftar potongan untuk Anda setujui.</p>
<h2 id="tips">Tips saat merekam supaya edit lebih mudah</h2>
<ul><li>Kalau salah ucap, <b>diam sekitar 3 detik</b>, lalu ulangi kalimatnya dari awal. Jeda itu jadi penanda yang mudah dideteksi.</li><li>Rekam di ruangan yang tenang supaya batas volume diam mudah ditentukan.</li><li>Jangan menyalakan musik latar saat merekam. Musik bisa ditambahkan nanti setelah diedit.</li><li>Simpan file asli. Kalau potongan terlalu banyak, ulangi dengan nilai <code class="i">--margin</code> yang lebih besar.</li></ul>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>Terlalu banyak yang terpotong</td><td>Naikkan margin, misalnya <code class="i">--margin 0.6s</code>.</td></tr>
<tr><td>Bagian diam tidak terpotong</td><td>Ruangan terlalu bising. Coba batas volume lain dengan opsi <code class="i">--edit audio:threshold=0.06</code>.</td></tr>
<tr><td>Prosesnya lama</td><td>Wajar untuk video panjang. Jalankan di VPS dalam sesi tmux supaya tidak terputus.</td></tr></table>
"""},

{"slug": "cara-aman-menyimpan-api-key-dan-token", "cat": "Tips & Ide", "date": D,
"title": "Cara Aman Menyimpan API Key dan Token untuk Agen AI",
"desc": "Kunci API dan token adalah kunci rumah digital Anda. Ini kebiasaan sederhana supaya tidak bocor di GitHub, video tutorial, atau chat.",
"body": """
<p>Saat menyambungkan agen AI ke YouTube, Facebook, Instagram, atau OpenRouter, Anda akan memegang banyak kunci API dan token. Siapa pun yang memegang kunci itu bisa memakai akun Anda: memposting atas nama Anda, menghabiskan saldo, atau mengunggah sesuatu ke channel Anda.</p>
<h2 id="bocor">Di mana kunci paling sering bocor</h2>
<ul><li><b>Video tutorial</b> yang merekam layar saat kunci ditempel.</li><li><b>GitHub</b>, karena kunci ditulis langsung di dalam kode lalu kodenya diunggah.</li><li><b>Chat</b>, saat kunci dikirim ke teman atau ditempel ke chatbot untuk minta bantuan.</li><li><b>Tangkapan layar</b> yang dibagikan di grup.</li></ul>
<h2 id="simpan">Simpan di file khusus dengan izin ketat</h2>
<p>Di VPS, simpan setiap kunci di file terpisah yang hanya bisa dibaca root, misalnya:</p>
[[cmd: mkdir -p /root/rahasia && nano /root/rahasia/layanan.env]]
[[cmd: chmod 600 /root/rahasia/layanan.env]]
<p>Skrip yang butuh kunci cukup membaca file itu dengan perintah <code class="i">source</code>. Isi kunci tidak pernah ditulis di dalam skrip.</p>
<h2 id="github">Jangan sampai ikut ke GitHub</h2>
<p>Kalau proyek Anda disimpan di GitHub, buat file <code class="i">.gitignore</code> yang berisi nama file rahasia, supaya file itu tidak ikut terunggah:</p>
<pre class="code">.env
*.env
token.json
client_secret.json</pre>
<h2 id="rekam">Saat merekam video tutorial</h2>
<ul><li>Siapkan kunci di luar layar, lalu tempel tanpa menampilkannya, atau</li><li>blur bagian kunci, token, kata sandi, alamat IP, dan email saat mengedit video.</li><li>Setelah video selesai, buat ulang kunci yang sempat terlihat. Ini cara paling aman.</li></ul>
<h2 id="agen">Aturan untuk agen AI</h2>
<p>Tambahkan aturan ini ke instruksi agen Anda:</p>
<div class="note">"Jangan pernah menampilkan, mengirim, atau menulis isi kunci API, token, atau kata sandi di chat, laporan, maupun log. Kalau butuh kunci, baca dari file rahasia yang sudah disediakan."</div>
<h2 id="bocor-terlanjur">Kalau kunci terlanjur bocor</h2>
<ol><li>Segera hapus atau cabut kuncinya di dasbor layanan terkait.</li><li>Buat kunci baru dan perbarui file rahasia di VPS.</li><li>Periksa riwayat pemakaian atau tagihan untuk aktivitas yang mencurigakan.</li></ol>
"""},

{"slug": "ide-memakai-agen-ai-untuk-umkm", "cat": "Tips & Ide", "date": D,
"title": "7 Ide Memakai Agen AI untuk UMKM dan Kreator",
"desc": "Ide-ide praktis memakai agen AI seperti Hermes untuk usaha kecil dan kreator konten, dari jadwal posting sampai laporan penjualan harian.",
"body": """
<p>Agen AI bukan hanya untuk perusahaan besar. Justru usaha kecil dan kreator yang bekerja sendirian paling merasakan manfaatnya, karena agen bisa mengambil alih pekerjaan berulang yang selama ini menyita waktu. Berikut tujuh ide yang bisa langsung dicoba.</p>
<h2 id="1">1. Jadwal posting media sosial</h2>
<p>Siapkan video atau foto dalam satu folder, lalu minta agen memostingnya ke YouTube, Halaman Facebook, dan Instagram sesuai jadwal. Anda tinggal menyetujui caption yang ia siapkan. Panduannya ada di artikel integrasi <a href="/cara-integrasi-hermes-agent-dengan-youtube/">YouTube</a>, <a href="/cara-integrasi-hermes-agent-dengan-halaman-facebook/">Facebook</a>, dan <a href="/cara-integrasi-hermes-agent-dengan-instagram/">Instagram</a>.</p>
<h2 id="2">2. Ide dan naskah konten harian</h2>
<p>Minta agen menyiapkan lima ide konten setiap pagi sesuai tema channel Anda, lengkap dengan naskah pendek untuk video Shorts atau Reels.</p>
<h2 id="3">3. Laporan penjualan pagi</h2>
<p>Kalau Anda menjual produk digital atau barang di toko online, agen bisa merangkum penjualan kemarin dan mengirimkannya ke Telegram Anda setiap pagi.</p>
<h2 id="4">4. Membalas pertanyaan yang sering muncul</h2>
<p>Siapkan daftar pertanyaan dan jawaban umum, misalnya harga, cara pemesanan, dan jam buka. Agen bisa menyiapkan draf balasan untuk pertanyaan pelanggan, lalu Anda tinggal memeriksa dan mengirimnya.</p>
<h2 id="5">5. Membuat invoice dan template usaha</h2>
<p>Agen bisa membuat invoice dari data pesanan, atau menyiapkan template sederhana seperti daftar menu, katalog, dan pembukuan harian.</p>
<h2 id="6">6. Mengedit video panjang</h2>
<p>Potong bagian diam dari rekaman tutorial secara otomatis, lalu minta agen mengusulkan bagian yang perlu dibuang dari transkripnya. Lihat <a href="/cara-edit-video-tutorial-otomatis-hapus-bagian-diam/">panduan edit video otomatis</a>.</p>
<h2 id="7">7. Kantor AI untuk memantau semuanya</h2>
<p>Saat agen mulai mengerjakan banyak hal, pantau semuanya dari satu dasbor. Lihat <a href="/cara-membuat-kantor-ai-dan-menyambungkan-hermes/">Cara Membuat Kantor AI</a>.</p>
<h2 id="mulai">Mulai dari yang kecil</h2>
<p>Pilih satu pekerjaan yang paling sering Anda ulang setiap minggu, lalu serahkan itu dulu ke agen. Setelah berjalan lancar, baru tambahkan pekerjaan berikutnya. Untuk hal yang berdampak ke pelanggan atau merek Anda, biasakan agen menunjukkan drafnya dulu sebelum mengirim atau memposting.</p>
"""},
]
