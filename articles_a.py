D = "2026-12-07"
A1 = [
{"slug": "apa-itu-hermes-agent", "cat": "Mengenal Agen AI", "date": D,
"title": "Apa Itu Hermes Agent? Penjelasan Sederhana untuk Pemula",
"desc": "Hermes Agent adalah agen AI gratis dan open source yang bisa bekerja sendiri, mengingat pengalaman, dan disambungkan ke Telegram. Ini bedanya dengan chatbot biasa.",
"body": """
<p>Kalau Anda sudah biasa memakai chatbot seperti ChatGPT atau Claude, Anda tahu polanya: Anda bertanya, chatbot menjawab, lalu selesai. Hermes Agent bekerja dengan cara yang berbeda. Ia bukan sekadar teman ngobrol, melainkan <b>agen</b>: program yang bisa menjalankan pekerjaan sendiri di komputer atau server Anda.</p>
<h2 id="pengertian">Pengertian Hermes Agent</h2>
<p>Hermes Agent adalah agen AI open source buatan Nous Research. Programnya gratis dan bisa dipasang di komputer Ubuntu, STB bekas yang sudah diisi Armbian, atau VPS. Yang Anda bayar hanyalah model AI yang dipakai sebagai "otaknya", dan itu pun bisa gratis kalau Anda memilih model gratis di OpenRouter.</p>
<p>Hermes punya akses ke terminal, berkas, dan internet di mesin tempat ia dipasang. Artinya ia bisa menjalankan perintah, membuat berkas, mengunggah video, atau mengecek sesuatu secara berkala tanpa Anda menyentuh keyboard.</p>
<h2 id="beda-chatbot">Bedanya dengan chatbot biasa</h2>
<table><tr><th>Hal</th><th>Chatbot biasa</th><th>Hermes Agent</th></tr>
<tr><td>Tempat berjalan</td><td>Di server perusahaan</td><td>Di komputer, STB, atau VPS Anda sendiri</td></tr>
<tr><td>Bisa menjalankan perintah</td><td>Umumnya tidak</td><td>Ya, lewat terminal</td></tr>
<tr><td>Ingatan jangka panjang</td><td>Terbatas</td><td>Menyimpan ingatan dan keterampilan dari pengalaman</td></tr>
<tr><td>Bekerja saat Anda tidur</td><td>Tidak</td><td>Ya, dengan jadwal otomatis</td></tr>
<tr><td>Dipakai dari HP</td><td>Lewat aplikasinya</td><td>Lewat Telegram dan aplikasi pesan lain</td></tr></table>
<h2 id="contoh">Contoh pekerjaan yang bisa diserahkan</h2>
<ul>
<li>Mengunggah video Shorts ke YouTube setiap hari pada jam tertentu.</li>
<li>Membuat draf caption dan jadwal posting untuk Halaman Facebook.</li>
<li>Merangkum laporan penjualan produk digital setiap pagi.</li>
<li>Membalas pertanyaan sederhana dari pelanggan lewat Telegram.</li>
<li>Mengedit video panjang: memotong bagian diam dengan FFmpeg.</li>
</ul>
<h2 id="model">Otaknya: model AI</h2>
<p>Hermes sendiri tidak punya kecerdasan bawaan. Ia meminjam "otak" dari model AI yang Anda pilih: model berbayar seperti Claude atau GPT, atau model gratis di OpenRouter. Pilihan ini bisa diganti kapan saja dengan perintah <code class="i">hermes model</code>. Untuk belajar dan pekerjaan ringan, model gratis sudah cukup. Untuk pekerjaan yang butuh ketelitian tinggi, model berbayar biasanya lebih bisa diandalkan.</p>
<h2 id="mulai">Cara mulai</h2>
<p>Pilih tempat memasangnya sesuai perangkat yang Anda punya:</p>
<ul>
<li>Punya laptop atau PC: <a href="/cara-download-hermes-di-komputer-gratis/">Cara Download Hermes di Komputer Gratis</a>.</li>
<li>Punya STB bekas seperti HG680P: <a href="/cara-download-hermes-di-stb-armbian-gratis/">Cara Download Hermes di STB Armbian Gratis</a>.</li>
<li>Ingin menyala 24 jam tanpa perangkat di rumah: <a href="/cara-install-hermes-agent-di-vps-hostinger/">Cara Install Hermes Agent di VPS Hostinger</a>.</li>
</ul>
<div class="note">Karena Hermes bisa menjalankan perintah, perlakukan ia seperti karyawan baru: beri tugas yang jelas, batasi akses ke hal penting, dan jangan pernah membagikan kunci API Anda kepada orang lain.</div>
"""},

{"slug": "cara-download-hermes-di-komputer-gratis", "cat": "Memasang Hermes", "date": D,
"title": "Cara Download Hermes di Komputer Gratis (dari Nol sampai Bisa Ngobrol)",
"desc": "Panduan lengkap memasang Ubuntu, menginstal Hermes Agent, dan menyambungkannya ke model gratis OpenRouter. Cocok untuk pemula, setiap perintah tinggal disalin.",
"body": """
<p>Panduan ini membawa Anda dari komputer kosong sampai Hermes Agent bisa diajak ngobrol, tanpa biaya. Kita akan memasang Ubuntu, menginstal Hermes, lalu menyambungkannya ke model AI gratis di OpenRouter.</p>
<div class="warn">Kalau Anda memilih opsi "hapus disk" saat memasang Ubuntu, <b>Windows dan semua data di komputer itu akan terhapus</b>. Cadangkan dulu data penting, atau pilih opsi "pasang berdampingan dengan Windows".</div>
<h2 id="bahan">Yang perlu disiapkan</h2>
<ul><li>Komputer Windows untuk mengunduh dan membuat flashdisk pemasang.</li><li>Flashdisk minimal 16 GB. Isinya akan terhapus.</li><li>Komputer tujuan Intel atau AMD 64-bit, RAM minimal 4 GB (8 GB lebih nyaman), ruang disk 25 GB ke atas.</li><li>Koneksi internet dan akun Google untuk mendaftar OpenRouter.</li></ul>
<h2 id="ubuntu">1. Unduh Ubuntu dan buat flashdisk pemasang</h2>
<p>Buka halaman unduhan Ubuntu, lalu unduh versi LTS terbaru untuk Intel atau AMD 64-bit. Ukurannya sekitar 6 GB.</p>
[[cmd: https://ubuntu.com/download/desktop]]
<p>Unduh Rufus untuk menulis file Ubuntu ke flashdisk. Rufus tidak perlu diinstal.</p>
[[cmd: https://rufus.ie/id/]]
<p>Colokkan flashdisk, buka Rufus, pilih flashdisk Anda di bagian Perangkat, klik PILIH untuk mengambil file .iso Ubuntu, atur Skema partisi ke GPT dan Sistem target ke UEFI, lalu klik MULAI. Kalau ditanya, pilih mode Image ISO. Tunggu sampai statusnya SIAP.</p>
<h2 id="pasang-ubuntu">2. Pasang Ubuntu</h2>
<p>Colokkan flashdisk ke komputer tujuan. Nyalakan komputer sambil menekan tombol menu boot berulang kali, lalu pilih flashdisk. Tombolnya berbeda tiap merek: F12 untuk Dell dan Lenovo, Esc atau F8 untuk Asus, F9 atau Esc untuk HP, dan F11 atau F12 untuk komputer rakitan.</p>
<p>Pilih <b>Try or Install Ubuntu</b>, sambungkan Wi-Fi, pilih <b>Install Ubuntu</b>, buat nama pengguna dan kata sandi, lalu tunggu sampai selesai. Cabut flashdisk saat diminta, lalu nyalakan ulang.</p>
<p>Setelah masuk Ubuntu, buka Terminal dengan <code class="i">Ctrl+Alt+T</code> dan perbarui sistem:</p>
[[cmd: sudo apt update && sudo apt upgrade -y]]
<div class="note">Saat diminta kata sandi, huruf yang Anda ketik memang tidak terlihat. Ketik saja lalu tekan Enter. Untuk menempel di Terminal, gunakan <code class="i">Ctrl+Shift+V</code>.</div>
<h2 id="hermes">3. Pasang Hermes Agent</h2>
<p>Pasang dulu bahan yang dibutuhkan:</p>
[[cmd: sudo apt install -y git curl xz-utils]]
<p>Lalu jalankan pemasang resmi dari Nous Research. Biasanya selesai dalam 1–3 menit.</p>
[[cmd: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash]]
<p>Muat ulang Terminal supaya perintah <code class="i">hermes</code> dikenali, lalu periksa pemasangannya:</p>
[[cmd: source ~/.bashrc]]
[[cmd: hermes doctor]]
<p>Peringatan tentang kunci API di tahap ini wajar, karena model AI belum dipilih.</p>
<h2 id="openrouter">4. Sambungkan ke model gratis OpenRouter</h2>
<p>Daftar di OpenRouter dengan akun Google, lalu buat kunci API di halaman Keys. Kunci ini hanya ditampilkan sekali, jadi simpan baik-baik.</p>
[[cmd: https://openrouter.ai/settings/keys]]
<p>Kembali ke Terminal dan jalankan pemilih model. Pilih OpenRouter, tempel kunci API, lalu pilih model yang namanya berakhiran <code class="i">:free</code>.</p>
[[cmd: hermes model]]
<p>Penjelasan lebih lengkap tentang memilih model gratis ada di artikel <a href="/model-ai-gratis-untuk-hermes-agent-openrouter/">Model AI Gratis untuk Hermes Agent</a>.</p>
<h2 id="coba">5. Ajak Hermes ngobrol</h2>
[[cmd: hermes]]
<p>Ketik pesan pertama, misalnya <i>"Halo Hermes, perkenalkan dirimu dalam bahasa Indonesia."</i> Untuk keluar, tekan <code class="i">Ctrl+C</code> atau ketik <code class="i">/exit</code>.</p>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>Flashdisk tidak muncul di menu boot</td><td>Masuk BIOS (F2 atau Del), matikan Fast Boot, aktifkan USB Boot, lalu buat ulang flashdisk dengan GPT dan UEFI.</td></tr>
<tr><td><code class="i">hermes: command not found</code></td><td>Jalankan <code class="i">source ~/.bashrc</code> atau buka ulang Terminal.</td></tr>
<tr><td>Error 401</td><td>Kunci API salah. Buat kunci baru lalu jalankan <code class="i">hermes model</code> lagi.</td></tr>
<tr><td>Error 429</td><td>Jatah model gratis hari itu habis. Tunggu atau ganti ke model <code class="i">:free</code> lain.</td></tr></table>
<p>Langkah berikutnya: sambungkan Hermes ke HP Anda lewat <a href="/cara-menghubungkan-hermes-agent-ke-telegram/">Telegram</a>.</p>
"""},

{"slug": "cara-download-hermes-di-stb-armbian-gratis", "cat": "Memasang Hermes", "date": D,
"title": "Cara Download Hermes di STB Armbian Gratis (HG680P dan B860H)",
"desc": "Ubah STB bekas berchip Amlogic S905X menjadi server Hermes Agent yang menyala 24 jam dengan Armbian dan model gratis OpenRouter.",
"body": """
<p>STB bekas dari layanan TV kabel, seperti Fiberhome HG680P atau ZTE B860H, ternyata bisa diubah menjadi server kecil yang hemat listrik. Dengan sistem Armbian, STB ini bisa menjalankan Hermes Agent 24 jam sehari tanpa harus menyalakan komputer.</p>
<div class="warn">Panduan ini untuk STB berchip <b>Amlogic S905X</b>. Cek tipe STB Anda di stiker bagian bawahnya. Memindahkan Armbian ke memori internal akan <b>menghapus Android dari STB untuk selamanya</b>.</div>
<h2 id="bahan">Yang perlu disiapkan</h2>
<ul><li>STB Amlogic S905X dengan RAM 2 GB beserta adaptor dayanya.</li><li>Flashdisk atau microSD minimal 8 GB.</li><li>Kabel LAN ke router. Untuk pemasangan pertama, kabel lebih stabil daripada Wi-Fi.</li><li>Komputer Windows dan sebatang tusuk gigi untuk menekan tombol reset STB.</li></ul>
<h2 id="armbian">1. Unduh Armbian untuk S905X</h2>
<p>Proyek ophub menyediakan Armbian untuk banyak STB Amlogic. Pastikan tipe STB Anda tercantum di baris s905x.</p>
[[cmd: https://github.com/ophub/amlogic-s9xxx-armbian]]
<p>Buka halaman rilisnya, lalu unduh file yang namanya mengandung <code class="i">s905x</code> dan berakhiran <code class="i">.img.gz</code>.</p>
[[cmd: https://github.com/ophub/amlogic-s9xxx-armbian/releases]]
<h2 id="tulis">2. Tulis Armbian ke flashdisk</h2>
<p>Unduh balenaEtcher. File .img.gz bisa langsung dipakai tanpa diekstrak.</p>
[[cmd: https://etcher.balena.io]]
<p>Pilih file Armbian di Flash from file, pilih flashdisk di Select target, lalu klik Flash. Tunggu sampai muncul Flash Complete.</p>
<h2 id="boot">3. Nyalakan STB dari flashdisk</h2>
<ol><li>Cabut daya STB, colokkan flashdisk dan kabel LAN.</li><li>Masukkan tusuk gigi ke lubang AV atau reset sampai terasa tombol di dalamnya, lalu tahan.</li><li>Sambil menahan, colokkan adaptor daya. Tahan 5–10 detik, lalu lepas.</li><li>Tunggu 2–3 menit untuk booting pertama.</li></ol>
<h2 id="login">4. Masuk ke Armbian</h2>
<p>Cari alamat IP STB di daftar perangkat router Anda, biasanya bernama armbian. Dari Command Prompt Windows, masuk lewat SSH. Ganti <code class="i">IP_STB</code> dengan alamatnya.</p>
[[cmd: ssh root@IP_STB]]
<p>Kata sandi awalnya <code class="i">1234</code>. Setelah login pertama, Anda diminta membuat kata sandi baru.</p>
<p>Supaya STB bisa menyala tanpa flashdisk, pindahkan Armbian ke memori internal. Pilih tipe STB Anda dari daftar, lalu matikan STB, cabut flashdisk, dan nyalakan lagi.</p>
[[cmd: armbian-install]]
<p>Setelah itu perbarui sistemnya:</p>
[[cmd: apt update && apt upgrade -y]]
<h2 id="hermes">5. Pasang Hermes versi ringan</h2>
<p>STB tidak punya layar dan RAM-nya kecil, jadi kita lewati fitur peramban dan kontrol layar.</p>
[[cmd: apt install -y git curl xz-utils]]
[[cmd: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash -s -- --skip-browser --skip-computer-use]]
<p>Di STB, pemasangan bisa memakan 10–20 menit. Setelah selesai:</p>
[[cmd: source ~/.bashrc]]
[[cmd: hermes model]]
<p>Pilih OpenRouter, tempel kunci API, lalu pilih model berakhiran <code class="i">:free</code>. Cara membuat kuncinya ada di <a href="/model-ai-gratis-untuk-hermes-agent-openrouter/">artikel model gratis</a>.</p>
<h2 id="pakai">6. Pakai dari HP</h2>
<p>Karena STB tidak punya layar, cara paling nyaman memakainya adalah lewat Telegram. Ikuti panduan <a href="/cara-menghubungkan-hermes-agent-ke-telegram/">menghubungkan Hermes ke Telegram</a>.</p>
<h2 id="masalah">Kalau ada masalah</h2>
<table><tr><th>Masalah</th><th>Solusi</th></tr>
<tr><td>STB tetap masuk Android</td><td>Tahan tombol reset lebih lama, coba port USB lain, atau pakai microSD.</td></tr>
<tr><td>SSH ditolak</td><td>Booting pertama butuh beberapa menit. Tunggu lalu coba lagi.</td></tr>
<tr><td>STB tidak menyala setelah armbian-install</td><td>Colokkan lagi flashdisk, nyalakan dengan tombol reset, lalu ulangi armbian-install.</td></tr>
<tr><td>Pemasangan Hermes sangat lambat</td><td>Wajar di STB. Pastikan memakai perintah versi ringan dan tidak ada program lain yang berjalan.</td></tr></table>
"""},

{"slug": "cara-install-hermes-agent-di-vps-hostinger", "cat": "Memasang Hermes", "date": D,
"title": "Cara Install Hermes Agent di VPS Hostinger",
"desc": "Dua cara memasang Hermes Agent di VPS Hostinger: template sekali klik dengan Docker, atau pemasangan langsung lewat terminal. Lengkap dengan cara menjalankannya 24 jam.",
"body": """
<p>Kalau Anda ingin Hermes Agent menyala 24 jam tanpa harus menyalakan komputer atau STB di rumah, VPS adalah pilihan paling praktis. Di artikel ini saya memakai VPS Hostinger, karena dari situlah agen Petra AI saya berjalan setiap hari.</p>
<h2 id="pilih">Dua cara memasang</h2>
<table><tr><th>Cara</th><th>Kelebihan</th><th>Cocok untuk</th></tr>
<tr><td>Template sekali klik (Docker)</td><td>Paling cepat, tanpa mengetik perintah pemasangan</td><td>VPS baru yang khusus untuk Hermes</td></tr>
<tr><td>Pemasangan langsung (native)</td><td>Lebih ringan, mudah digabung dengan program lain di VPS yang sama</td><td>VPS yang juga menjalankan situs atau aplikasi lain</td></tr></table>
<p>Hostinger menyarankan VPS yang lebih besar untuk cara Docker. Untuk pemasangan langsung dengan model AI dari OpenRouter, VPS kecil seperti KVM 1 sudah cukup karena pekerjaan berat dilakukan di server model, bukan di VPS Anda.</p>
<h2 id="template">Cara 1: Template sekali klik</h2>
<ol><li>Masuk ke hPanel Hostinger, buka menu VPS, lalu pilih server Anda.</li><li>Buka bagian sistem operasi atau Docker Manager, lalu cari template Hermes Agent.</li><li>Pasang template tersebut. Hostinger akan menyiapkan Hermes di dalam kontainer.</li><li>Setelah selesai, buka terminal web untuk kontainer Hermes dari Docker Manager. Wizard pengaturan akan menanyakan model AI yang ingin dipakai.</li></ol>
[[cmd: https://hpanel.hostinger.com]]
<div class="warn">Memasang ulang sistem operasi VPS lewat template akan <b>menghapus semua isi VPS</b>. Jangan pakai cara ini di VPS yang sudah berisi situs atau aplikasi Anda.</div>
<h2 id="native">Cara 2: Pemasangan langsung</h2>
<p>Buka terminal VPS dari hPanel (tombol Terminal di halaman VPS), lalu perbarui sistem:</p>
[[cmd: apt update && apt upgrade -y]]
[[cmd: apt install -y git curl xz-utils]]
<p>Jalankan pemasang resmi Hermes:</p>
[[cmd: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash]]
[[cmd: source ~/.bashrc]]
<p>Pilih model AI. Untuk mulai gratis, pilih OpenRouter dan model berakhiran <code class="i">:free</code>.</p>
[[cmd: hermes model]]
[[cmd: hermes doctor]]
<h2 id="24jam">Supaya menyala 24 jam</h2>
<p>Hermes di VPS paling enak dipakai lewat Telegram. Siapkan sambungannya dengan wizard bawaan:</p>
[[cmd: hermes gateway setup]]
<p>Supaya gateway tetap berjalan setelah terminal ditutup, jalankan di dalam sesi tmux:</p>
[[cmd: apt install -y tmux]]
[[cmd: tmux new -s hermes]]
[[cmd: hermes gateway run]]
<p>Keluar dari sesi tanpa mematikannya dengan menekan <code class="i">Ctrl+B</code> lalu <code class="i">D</code>. Untuk kembali ke sesi itu:</p>
[[cmd: tmux attach -t hermes]]
<p>Panduan lengkap Telegram ada di artikel <a href="/cara-menghubungkan-hermes-agent-ke-telegram/">Cara Menghubungkan Hermes Agent ke Telegram</a>.</p>
<h2 id="aman">Jaga keamanan VPS</h2>
<ul><li>Pakai kata sandi root yang kuat, atau lebih baik kunci SSH.</li><li>Jangan menaruh kunci API di dalam kode yang diunggah ke GitHub.</li><li>Perbarui sistem secara berkala dengan <code class="i">apt update && apt upgrade -y</code>.</li><li>Perbarui Hermes dengan <code class="i">hermes update</code>.</li></ul>
<p>Setelah Hermes berjalan, Anda bisa memberinya kantor sendiri. Lihat <a href="/cara-membuat-kantor-ai-dan-menyambungkan-hermes/">Cara Membuat Kantor AI</a>.</p>
"""},
]
