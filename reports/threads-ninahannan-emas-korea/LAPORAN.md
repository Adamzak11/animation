# Pecahan Video Syot demi Syot: "Korea Selatan & Kempen Kumpul Emas"

- **Sumber:** Threads @ninahannan, 30 Nov 2026 (https://www.threads.com/share/GlKqud7vg)
- **Kapsyen asal:** "Testing Claude x Eleven Labs. Edit pakai hyperframes & 100% pakai fon"
- **Fail:** 59.0 s, 720×1280 (9:16), 30 fps
- **Alat:** rea-video 0.1.0 (Gemini sebagai VLM, dapat jawab 6/9 syot), kemudian Claude semak setiap babak secara visual (9/9 syot)
- **Papan cerita:** `papan-cerita-0-30s.jpg`, `papan-cerita-30-59s.jpg` (satu bingkai setiap 0.5 s, ada cap masa)

---

## 1. Rumusan satu ayat

Video ini **grafik gerak 2D yang dijana dengan kod (HTML → video melalui HyperFrames)**, gaya kolaj kertas koyak yang rata. Tiada rakaman kamera dan tiada video AI. Satu-satunya bahan sebenar ialah **foto kreator yang dipotong** dalam babak CTA. Suara latar pula AI (kreator kata ElevenLabs) dengan muzik latar dan kesan bunyi "ding/klik".

Pecahan jenis visual (selepas semakan): **kod / templat ~100%**. Alat memberi 88% kod + 12% animasi 2D, tapi syot #5 sebenarnya kod juga (lihat §9).

## 2. Kandungan & watak

**Apa yang diceritakan:** Kisah Korea Selatan yang hampir muflis semasa Krisis Kewangan Asia 1997–98, kemudian kerajaan melancarkan *kempen kumpul emas*. 3.5 juta rakyat menyerahkan sekitar 227 tan emas, yang dieksport untuk mendapatkan mata wang asing. Penutupnya ialah pengajaran ("jangan tunggu krisis, mula simpan emas") dan CTA untuk follow kreator.

| Kod | Watak / elemen | Rupa | Babak |
|---|---|---|---|
| A | Lelaki Korea | Figura bulat, sut teal, lencana bendera Korea | 5 |
| B | Pegawai kerajaan | Sut gelap, topi, pegang pembesar suara merah | 6 |
| C | Rakyat | Barisan figura kecil pelbagai warna, ada yang bertudung | 7, 12 |
| D | Wanita bertudung di jeti | Figura vektor, tudung coklat | 10 |
| E | Kreator (ninahannan) | **Foto sebenar** yang dipotong, garis luar putih gaya pelekat | 15 |

**Gaya visual:** ilustrasi vektor rata berpalet vintaj (teal, kuning mustard, merah bata, krim). Ada lapisan *grain* kertas + vignet di seluruh video, latar *sunburst* (sinar matahari), dan peralihan **kertas koyak** (torn-paper wipe). Tanda air `@ninahannan` kekal di tengah bawah.

## 3. Garis naratif

| Langkah | Masa | Peranan | Isi |
|---|---|---|---|
| 1 | 0–7 s | **Cangkuk (hook)** | "Siapa sangka… Korea Selatan… pernah hampir MUFLIS?" Kontras antara negara maju hari ini dan hampir bankrap dulu |
| 2 | 7–12 s | Latar belakang | 1998, Krisis Kewangan Asia |
| 3 | 12–26 s | Tambah maklumat | Bantuan IMF → kempen kumpul emas → 3.5 juta rakyat, 227 tan |
| 4 | 26–32 s | Bukti emosi | Cincin kahwin, rantai, hadiah anak, pingat Olimpik turut diserahkan |
| 5 | 32–39 s | Tambah maklumat | Emas dibeli, dieksport, jadi mata wang asing |
| 6 | 39–42 s | **Pusingan (turn)** | "Bukan satu-satunya faktor…" (bersikap adil terhadap fakta) |
| 7 | 42–45 s | Emosi | "…tapi pengorbanan rakyat ini, SEJARAH LUAR BIASA" |
| 8 | 45–52 s | **Kesimpulan / pengajaran** | Jangan tunggu krisis; mula simpan sedikit demi sedikit |
| 9 | 52–59 s | **CTA** | Follow saya, saya bantu anda mula simpan emas hari ini |

> **Tip:** Struktur ini boleh diguna semula. Mulakan dengan fakta sejarah yang mengejutkan, sokong dengan angka, tambah butiran emosi, kemudian tukar menjadi pengajaran peribadi dan CTA. Ganti kisahnya dengan kes dan niche anda sendiri, jangan sekadar tukar watak.

---

## 4. Jadual syot demi syot

Alat mengesan 9 "syot" kerana kebanyakan peralihan ialah *wipe*, bukan potongan keras. Dari papan cerita 0.5 s, sebenarnya ada **15 babak**. Lajur "Syot alat" ialah nombor syot dalam laporan rea-video.

| # | Masa | Syot alat | Apa yang kelihatan | Teks di skrin | Peralihan masuk | Cara dibuat |
|---|---|---|---|---|---|---|
| 1 | 0:00–0:04.4 | #1 | Langit malam Seoul. Bangunan naik dari bawah, tingkap menyala, bendera Korea "pop" di menara tertinggi, bulan muncul | `Siapa sangka...` → `KOREA SELATAN` → `negara maju hari ini` | Mula | Kod (SVG/HTML + tween) |
| 2 | 0:04.4–0:07.0 | #1 | Bandar sama tapi gelap/pudar. Garis carta saham zig-zag jatuh, bendera senget | `...pernah hampir` → cop merah senget **`MUFLIS?`** → `28 TAHUN LALU` | Tukar warna / tona | Kod |
| 3 | 0:07.0–0:10.0 | #2 | Latar sunburst coklat. Kalendar koyak berputar **2026 → 1998** | `Pada tahun...` `TAHUN` `1998` | **Kertas koyak** dari kiri | Kod (pembilang nombor) |
| 4 | 0:10.0–0:12.3 | #2 | Kalendar mengecil ke atas, kad peta Asia "pop", anak panah merah jatuh ke arah Korea | `KRISIS KEWANGAN ASIA` (sepanduk merah) | Dalam babak | Kod (laluan SVG dilukis) |
| 5 | 0:12.3–0:15.3 | #3 | Latar krim. Lelaki Korea (A) di sebelah bangunan IMF, syiling emas bergerak kepadanya | `TERPAKSA DAPATKAN` → **`BANTUAN IMF`** | Kertas koyak | Kod |
| 6 | 0:15.3–0:18.4 | #3 | Sunburst kuning. Pegawai (B) dengan pembesar suara + gelombang bunyi, papan tanda tergantung jatuh | `Kerajaan melancarkan...` → **`KEMPEN KUMPUL EMAS`** | Kertas koyak (tepi hijau) | Kod |
| 7 | 0:18.4–0:22.4 | #3 | Langit teal, bukit hijau. Pembilang 0.0 → 3.5, barisan rakyat (C) meluncur masuk | `Lebih` **`3.5 JUTA`** `rakyat menyertai` | Kertas koyak | Kod (pembilang) |
| 8 | 0:22.4–0:26.2 | #3 | Rakyat keluar, jongkong emas jatuh dan bertimbun jadi piramid, cahaya di belakang | `berjaya kumpul sekitar` **`227`** `TAN EMAS` | Dalam babak | Kod (pembilang + fizik ringkas) |
| 9 | 0:26.2–0:31.8 | #4 | Latar merah gelap. Kad gaya polaroid "pop" satu demi satu: cincin, rantai, hadiah, pingat. Kotak `EMAS UNTUK NEGARA` naik, kad jatuh ke dalam | `Cincin kahwin` `Rantai` `Hadiah anak` `Pingat Olimpik` → `semua ini...` **`TURUT DISERAHKAN`** | Kertas koyak | Kod |
| 10 | 0:31.8–0:38.7 | #5 | Pelabuhan: jalur ombak, jeti, wanita bertudung (D) di sebelah emas. Kapal merah bawa emas pergi, kotak `RIZAB`, anak panah hijau naik | `1 · Dibeli daripada rakyat` `2 · Dieksport ke luar negara` **`MATA WANG ASING`** `bantu negara hadapi krisis` | **Potongan keras** | Kod (alat kata animasi 2D, lihat §9) |
| 11 | 0:38.7–0:42.3 | #6 | Sunburst pic, bulatan matahari besar. Kepingan teka-teki bercantum satu demi satu | `Bukan satu-satunya faktor...` `Bantuan IMF` `Reformasi` `Eksport` `Emas rakyat` `= pemulihan ekonomi` | Kertas koyak | Kod |
| 12 | 0:42.3–0:45.4 | #7 | Siluet bandar naik dari bawah, rakyat "pop" di depan, kilauan | `tapi pengorbanan rakyat ini...` **`SEJARAH LUAR BIASA`** | Dalam babak | Kod |
| 13 | 0:45.4–0:48.3 | #8 | Dinding krim, tanah coklat. Awan ribut dengan hujan dan kilat | **`JANGAN TUNGGU KRISIS`** `baru nak bina aset emas` | Kertas koyak | Kod |
| 14 | 0:48.3–0:52.0 | #8 | Balang kaca kosong jatuh masuk, syiling emas jatuh mengisi balang, jam pasir kecil | **`MULA SIMPAN`** `sedikit demi sedikit` `selagi masih ada peluang` | Dalam babak | Kod |
| 15 | 0:52.0–0:59.0 | #9 | Sunburst merah. **Foto kreator** dalam bulatan krim. Butang `+ FOLLOW SAYA` diklik kursor tangan jadi `✓ DIIKUTI`, syiling berputar, cop **`HARI INI!`** | `Nak belajar lebih banyak tentang` **`SIMPANAN EMAS?`** → `Saya bantu anda mula` **`SIMPAN EMAS`** | Kertas koyak | Kod + **foto sebenar** |

**Bukti ia dijana kod (bukan video AI / 3D / animasi tangan):**
- Bentuk vektor rata dan lapisan grain kertas yang sama setiap bingkai, tanpa tekstur "mendidih" atau berubah bentuk.
- Elemen masuk dengan tween *ease* (translate / scale / opacity) dan *spring pop*. Teks guna fon web yang tajam, tiada huruf rosak.
- Watak ialah potongan vektor tegar yang hanya meluncur, mengecil-membesar atau bergoyang. Tiada lukisan bingkai demi bingkai, tiada bayang 3D atau perspektif.
- Komponen yang sama (wipe kertas koyak, latar sunburst, label kotak gelap) berulang seperti komponen yang boleh diguna semula.
- Kapsyen kreator sendiri: "Edit pakai hyperframes" (HyperFrames: HTML dirender jadi MP4).

## 5. Rentak & suntingan

- **15 babak dalam 59 s**, purata ~4 s sebabak. Sentiasa ada pergerakan: elemen baharu masuk setiap ~0.5–1 s.
- **Peralihan:** 8 *wipe* kertas koyak (7.0, 12.3, 15.3, 18.4, 26.2, 38.7, 45.4, 52.0 s), 1 potongan keras (31.8 s), dan selebihnya perubahan dalam babak.
- **Teks muncul tepat pada kata kunci** yang disebut suara latar (contoh "MUFLIS?" pada 5.0 s, "227" pada 25 s).
- Tiada gerakan kamera sebenar; semua "gerakan" ialah elemen yang dianimasikan.

## 6. Pembungkusan teks (overlay)

Semua teks ialah sebahagian daripada lapisan grafik yang dijana kod, bukan sari kata yang ditambah selepas itu.

| Jenis | Gaya | Contoh |
|---|---|---|
| Label kecil | Kotak krim/gelap, teks kecil, masuk "hard in" | `Siapa sangka...`, `Pada tahun...`, `berjaya kumpul sekitar` |
| Tajuk utama | Huruf besar tebal, putih atau kuning emas dengan bayang | `KOREA SELATAN`, `3.5 JUTA`, `SEJARAH LUAR BIASA`, `MULA SIMPAN` |
| Sepanduk | Pita merah, teks putih | `KRISIS KEWANGAN ASIA`, `JANGAN TUNGGU KRISIS` |
| Cop senget | Kotak merah/oren, condong, "scale pop" | `MUFLIS?`, `HARI INI!` |
| Kad | Kad putih gaya polaroid dengan ikon | Cincin kahwin, Rantai, Hadiah anak, Pingat Olimpik |
| Butang UI | Pil gelap + kursor tangan | `+ FOLLOW SAYA` → `✓ DIIKUTI` |

Garis masa teks (OCR) ada dalam `teks-skrin.srt` (31 baris). OCR terlepas babak kuning 12–26 s, jadi teks babak itu diisi melalui semakan visual dalam jadual di atas.

## 7. Bunyi

**Skrip suara latar** (ditranskripsi oleh Gemini; semak semula ejaan):

| Masa | Ayat |
|---|---|
| 0.0–6.8 | Siapa sangka, Korea Selatan yang kita kenal sebagai negara maju hari ini, pernah hampir muflis 28 tahun lalu? |
| 6.8–16.2 | Pada tahun 1998, ketika krisis kewangan Asia melanda, Korea Selatan terpaksa mendapatkan bantuan IMF. |
| 16.2–26.5 | Kerajaan melancarkan kempen mengumpul emas rakyat. Lebih 3.5 juta rakyat menyertai dan berjaya mengumpulkan sekitar 227 tan emas. |
| 26.5–32.5 | Cincin kahwin, rantai, hadiah anak, malah pingat Olimpik turut diserahkan. |
| 32.5–39.5 | Emas ini dibeli daripada rakyat dan dieksport untuk mendapatkan mata wang asing bagi membantu negara menghadapi krisis. |
| 39.5–46.2 | Walaupun bukan satu-satunya faktor pemulihan ekonomi, pengorbanan rakyat ini menjadi sejarah yang luar biasa. |
| 46.2–52.5 | Jangan tunggu krisis baru nak bina aset emas. Mula menyimpan sedikit demi sedikit sementara masih ada peluang. |
| 52.5–59.0 | Nak belajar lebih banyak tentang simpanan emas? Follow saya rapat-rapat. Saya bantu anda mula menyimpan emas hari ini. |

- **Suara:** suara lelaki, nada bertenaga dan bercerita, ada pada ~66% durasi, pic ~145 Hz. Analisis gelombang alat condong ke **TTS (64%)**, dan kreator menyatakan guna **ElevenLabs**. Gemini yang "mendengar" audio menilai ia sangat semula jadi seperti manusia. Maksudnya, suara ElevenLabs ini cukup realistik sehingga sukar dibezakan.
- **Muzik latar:** sepanjang video (0–58.4 s), ~172 BPM (atau 86 BPM separuh masa), F major, mood dramatik/inspirasi, tamat serentak dengan video. **Sumber belum disahkan.** Mungkin muzik perpustakaan bebas royalti atau dijana AI (ElevenLabs juga ada penjana muzik). Untuk semak: lihat tag audio pada post asal, atau cuba Shazam.
- **Kesan bunyi** (dikesan daripada isyarat, keyakinan rendah; bunyi lembut mungkin terlepas):

| Masa | Jenis | Padanan visual |
|---|---|---|
| 7.0 s, 52.2 s | ding | Wipe kertas koyak |
| 10.9 s | ding | Peta / sepanduk krisis muncul |
| 15.8 s, 19.2 s | klik | Babak kempen / pembilang |
| 26.0 s, 42.3 s | ding | Masuk babak kad / siluet bandar |
| 31.4 s, 35.7 s, 49.4 s | ding | `TURUT DISERAHKAN`, `MATA WANG ASING`, syiling masuk balang |

- Suara dan muzik berterusan merentasi potongan, maksudnya diletak sebagai satu lapisan dalam pasca-produksi.

## 8. Bahan sebenar yang perlu anda sediakan

| Bahan | Di mana | Catatan |
|---|---|---|
| **Foto diri anda** (dipotong, latar telus) | Babak 15 (52–59 s) | Ini satu-satunya piksel sebenar. Foto statik, bukan video atau avatar bercakap |
| Skrip + suara latar | Sepanjang video | Jana di ElevenLabs |
| Muzik latar + kesan bunyi | Sepanjang video | Perpustakaan atau AI |

Semua ikon (bendera, IMF, emas, kapal, balang, awan) ialah grafik vektor yang dilukis. Tiada foto atau rakaman skrin lain.

## 9. Perkara belum pasti

- **Syot #5 (babak 10, pelabuhan):** laporan alat masih mengelaskannya sebagai *animasi 2D* (94%) kerana Gemini menilai begitu dan suara Gemini diberi berat semasa penggabungan. **Saya tidak bersetuju.** Gaya, tekstur, cara elemen bergerak (kapal meluncur lurus, ombak berulang, label pop) sama dengan babak lain, iaitu tween kod, bukan animasi tangan. Video ini dijana kod sepenuhnya.
- **Sumber muzik:** belum disahkan (lihat §7).
- **Suara:** kreator kata ElevenLabs. Saya sendiri tidak dapat mendengar audio, jadi penilaian datang daripada alat dan Gemini.
- Masa babak tepat pada ±0.25 s (daripada papan cerita 0.5 s).

## 10. Cara buat semula (ringkas)

Kerana semuanya grafik kod, **tiada model video AI diperlukan**:

1. **Skrip:** guna struktur naratif §3 dan tulis skrip anda sendiri (~130 patah perkataan untuk 60 s).
2. **Suara:** jana di ElevenLabs. Simpan MP3 dan dapatkan cap masa setiap ayat.
3. **Visual:** minta Claude tulis komposisi HyperFrames (HTML/CSS/GSAP) 1080×1920, satu "babak" setiap ayat. Gunakan komponen berulang: latar sunburst, wipe kertas koyak, label kotak, tajuk tebal, pembilang nombor, kad pop, dan lapisan grain + vignet. Gunakan jadual §4 sebagai senarai babak dan masa.
4. **Bahan:** letak foto diri anda yang sudah dipotong untuk babak CTA.
5. **Bunyi:** letak muzik latar dan "ding" pada setiap wipe atau tajuk besar (§7), kemudian render ke MP4.

---

*Fail penuh rea-video (laporan HTML Bahasa Inggeris, stem audio, klip, bingkai) dijana dalam sesi ini di direktori scratchpad. Hanya laporan Melayu ini, papan cerita dan fail SRT disimpan dalam repo.*
