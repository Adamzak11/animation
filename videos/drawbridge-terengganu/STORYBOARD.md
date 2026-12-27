# Drawbridge Kuala Terengganu: storyboard versi 3

Status: **siap dirender 24 Disember 2026** (versi terkini `renders/drawbridge-final-v2.mp4`, 44 s, 1080x1920, 60 fps, -13.9 LUFS, tidak masuk git). Gambar: `boards/storyboard.jpg`, `boards/dekat.jpg`.
44 saat, 9:16, 1080p 60 fps, 120 BPM. Drop pertama 6 s, drop kedua 26 s (lampu menyala), pukulan akhir 38 s.

| # | Masa | Babak | Apa yang berlaku | Bunyi |
|---|---|---|---|---|
| 1 | 0–6 s | Imbasan biru | Skrin gelap. Garisan cahaya biru naik dari air dan melukis menara satu demi satu. | Denyut bas, desir imbasan |
| 2 | 6 s | Warna merebak | DROP PERTAMA: gelombang cahaya pecah dari tengah jambatan dan menukar garisan biru kepada warna sebenar. | Drop, dentuman, desir gelombang |
| 3 | 7–9 s | Menuju jambatan | Terbang laju di atas jalan dari arah bandar, bersama Proton Waja dan kapcai. Tulisan KUALA TERENGGANU keluar. | Rentak penuh |
| 4 | 10–11 s | Bawah jambatan kaca | Menyelinap di bawah dua jambatan kaca berturut-turut. | Desir kiri kanan setiap kali lalu |
| 5 | 12–15 s | Ribut turun | Awan gelap, hujan lebat, titik air pada lensa. | Hujan, angin, dram laju |
| 6 | 16–17.5 s | Kilat | Dua kilat menyambar di belakang jambatan. Dalam hujan, dron nampak bot nelayan dengan bendera ADAMZAK11. | Guruh tepat pada kilat |
| 7 | 18–20 s | Bendera ADAMZAK11 | Hujan reda, matahari petang keluar. Bendera ADAMZAK11 berkibar betul-betul di depan jambatan. | Muzik perlahan, melodi mula, bunyi kain berkibar |
| 8 | 20–24 s | Jambatan diangkat | Kereta berhenti beratur dan jambatan mula terbuka. | Muzik membina, dram makin rapat |
| 9 | 24–26 s | Matahari terbenam | Matahari turun di belakang jambatan yang terbuka. Langit makin gelap. | Muzik naik, senyap sekejap sebelum drop |
| 10 | 26 s | LAMPU MENYALA | DROP KEDUA: malam. Lampu jambatan berkelip sekali, kemudian semuanya menyala. Bandar menyusul. | Drop paling besar, bunyi suis lampu |
| 11 | 27–28 s | Terjun di celah jambatan | Terbang di antara dua daun jambatan yang terangkat. Bot bendera bercahaya di depan. | Rentak penuh, desir |
| 12 | 29–30 s | Menara dari dekat | Warna lampu bertukar ikut rentak. Garisan LED dan corak bintang bercahaya. | Hentakan tepat pada tukar warna |
| 13 | 31–33 s | Pantulan di sungai | Jambatan ditutup semula. Warna lampu berkilau pada air. | Melodi utama |
| 14 | 34–35 s | Naik di sisi menara | Warna bertukar lagi, merah dan putih. Kereta bergerak semula dengan lampu menyala. | Dram makin laju |
| 15 | 36–38 s | Bandar bercahaya | Lampu Kuala Terengganu nampak sampai ke ufuk, lalu lintas mengalir di atas jambatan. | Kemuncak muzik |
| 16 | 38–44 s | Babak akhir | Pukulan akhir, dron undur. Jambatan penuh bercahaya dengan pantulan. Tajuk DRAWBRIDGE keluar, tanpa nama. | Pukulan akhir, gema panjang |

## Yang berubah daripada versi 2
- Bot nelayan laut dalam membawa bendera ADAMZAK11 (3.2 x 1.5 m) di buritan. Dron mengejarnya dari 17 s dan mengikut rapat 18-19.6 s, jarak 6-11 m.
- Nama Adamzak11 dibuang daripada tajuk akhir. Tajuk DRAWBRIDGE dan kredit peta kekal.
- Semua bot kini bot nelayan gaya Terengganu (`scene/bot-melayu.js`); kapal persiaran dibuang.
- Semua kereta kini Proton Waja (8 warna cat, dua tahap perincian). Kapcai dengan penunggang di lorong paling kiri.
- Hujan dan titik air pada lensa berhenti lebih awal (18.4 s) supaya nama pada bendera jelas.

## Yang berubah daripada versi 1
- Tajuk akhir: DRAWBRIDGE. Struktur, warna, bayang dan lampu malam disuai semula pada foto sebenar.

## Diukur atau disahkan
- Bentuk menara, tingkap, balkoni, jambatan kaca, kon bumbung dan kedudukan pier: disuai pada 6 gambar pelawat, kamera setiap gambar dikira semula.
- Ukuran asas daripada sumber: panjang 638 m, lebar 23 m, tinggi 89.1 m, ruang bawah 12.5 m.
- Jalan, tebing sungai, muara dan tapak bangunan: OpenStreetMap.
- Warna lampu malam: tiga set warna, setiap satu disalin daripada satu gambar malam sebenar.

## Anggaran
- Bahagian bawah dek, mekanisme angkat dan belakang pier.
- Rupa bangunan bandar, pokok, lampu jalan dan lampu rumah.
- Bot dibina ikut foto berita bot di Terengganu, tetapi bukan salinan bot tertentu; saiznya anggaran.
- Penunggang kapcai bentuk ringkas buatan sendiri. Hanya satu model kereta (Waja), jadi lalu lintas tidak menggambarkan campuran kereta sebenar.
- Susunan warna antara menara boleh berbeza daripada program lampu sebenar pada sesuatu malam.

## Kesan cerita, bukan rakaman
- Ribut, kilat, matahari terbenam, laju jambatan diangkat dan masa lampu menyala atau bertukar warna.

## Muzik dan bunyi
- Muzik: ElevenLabs `eleven_music_v2_5`, satu versi, trailer epik 120 BPM tanpa vokal. Mentah: `assets/audio/muzik-mentah.mp3`, susunan dalam `tapak.json` (`muzik.potong`).
- Hentakan pada 6, 26 dan 38 s. Pembukaan asal muzik tidak digunakan kerana kedengaran seram.
- Kain bendera, suis lampu dan deru jambatan dijana dengan kod dalam `tools/bunyi.py`.
- `data/laluan.json` dalam git ialah laluan yang dirender.

## Versi 2 (24 Disember 2026)
- Bendera Terengganu dan Malaysia pada bot kini kain yang berkibar (`kain()` dalam `scene/bot-melayu.js`), 1.6 m lebar. Bumbung jaring bot tidak lagi bergerigi.
- Hujan ialah titisan 3D (`scene/hujan.js`): terlindung oleh jambatan, kabur ikut laju, tirai hujan jauh, percikan di air. Hujan lama yang ditampal atas gambar dibuang.
- Bingkai yang dirender semula: 727-1205 dan 1785-2100. Muzik, bunyi, tajuk dan laluan dron tidak berubah.
