# Masjid Ittifaqiyah, Kuantan: storyboard versi 3.1

Video 3D gaya dron FPV, kira-kira 45 saat, 9:16. Dibina dengan Three.js. Rujukan gaya: `reports/threads-syukri-dun-sarawak/`.

- Helaian: `boards/storyboard.jpg`, gambar pegun: `boards/stills/`, teks panel: `boards/frames.json`
- Kamera dan suasana setiap panel: `scene/shots.json`
- Status: **diluluskan. Video akhir 45 s, 1080×1920, 60 fps.**

## Render video akhir

```bash
npm install && python3 tools/ambil-bahan.py          # tekstur, langit dan pokok (tidak disimpan dalam git)
python3 tools/muzik.py                               # susun muzik ikut bar, kira rentak
python3 tools/laluan.py                              # laluan dron + semakan langgar
node scene/filem.mjs 1080 renders/filem 0-2699       # bingkai; boleh disambung, boleh dibahagi kepada 3 proses
python3 tools/kabur.py renders/filem renders/filem-kabur   # kabur zum pada sentakan 6-7 s
node tools/tajuk.mjs && python3 tools/bunyi.py       # tajuk dan campuran bunyi
bash tools/gabung.sh renders/filem-kabur renders/masjid-ittifaqiyah-final.mp4
```

Muzik 120 BPM (1 rentak = 30 bingkai). Sentakan (`scene/sentak.mjs`): zum masuk ke menara pada 6.0, 6.5, 6.75 dan 6.875 s, pecah keluar pada 7.0 s.

Titik kunci dalam video: 7 s drop pertama dan warna merebak, 13 s ribut, 17 s dan 18.5 s kilat, 19 s hujan reda, 27 s drop kedua dan terjunan, 33 s pusing balik, 39 s pukulan akhir dan tajuk.

`laluan.py` dan masa dalam `bunyi.py` masih ikut garis masa asal 46 s. Saat 6-8 dipadatkan menjadi 6-7 dalam `filem.mjs` (gambar) dan di hujung `bunyi.py` (bunyi).

Peta jalan daripada OpenStreetMap (ODbL). Kredit "Peta © OpenStreetMap contributors" ditulis di bawah sekali pada babak akhir.

## Render gambar pegun

```bash
npm install
python3 -I tools/ambil-bahan.py                    # muat turun langit, tekstur dan pokok (kira-kira 400 MB, tidak dalam git)
export PW=$(node -e "console.log(require.resolve('playwright'))")
node scene/render.mjs 1080 renders/stills          # semua panel
node scene/render.mjs 540 renders/uji 05,06        # panel tertentu
node tools/board.cjs                                # susun helaian daripada boards/stills
```

Dalam container tanpa GPU, 12 gambar 1080x1920 siap dalam kira-kira 55 saat dengan 3 proses serentak (4 hingga 5 saat setiap gambar). Pertukaran suasana langit menambah masa bagi gambar pertama.

## Rupa realistik (versi 3)

- **Bumbung dan tanah**: warna diunjur daripada tiga bingkai rakaman dron ke atas model (`data/orto-*`). Kereta dan orang dibuang daripada tekstur tanah. Skrip: `tools/orto/` (dijalankan dari folder kerja yang ada bingkai dron, untuk rujukan).
- **Bahan**: tekstur PBR Poly Haven untuk batu bata, plaster, turapan, rumput dan genting. Zink ada alur dan kesan kotor.
- **Cahaya**: langit HDR foto menerangi model, dan matahari ikut kedudukan sebenar dalam langit itu. Bayang sudut dikira awal (`data/ao.png`).
- **Pokok**: model imbasan sebenar, dibakar jadi papan gambar (`scene/bakar.mjs`).
- **Hujan**: jalan basah memantulkan menara dan papan tanda.
- **Pondok kayu** di tepi gelanggang: bumbung zink dua belah, tiang kayu dan pangkin, ikut bingkai dron 32 dan 36 s. Tinggi pangkin dan cerun belakang ialah anggaran.
- **Papan tanda**: dialih ke hujung pagar selatan dan dikecilkan kepada kira-kira 3.6 m, ikut bingkai dron 30 s dan satelit.

## Diukur daripada rakaman dron

Ukuran dalam `data/ukur.json` (meter), dikira daripada tiga bingkai dron (30, 32 dan 36 s) serta satelit. Ralat median 1.3 hingga 1.9 piksel, paling besar kira-kira 9 piksel. `scene/mosque.js` membina bentuk terus daripada titik ini. `scene/semak.json` ialah kamera dron yang sama, untuk membandingkan model dengan rakaman.

- Menara: badan 14 m, hujung kubah kira-kira 18 m (versi 1 tersalah anggar 23 m).
- Bumbung dewan, serambi, kanopi, dua khemah, kabin, bangunan utara, gelanggang futsal dan kereta.

## Digugurkan daripada versi 1

- Sungai Belat: tiada gambar dekat.
- Syot dekat rumah: bentuk setiap rumah tidak disahkan.
- Lampu masjid waktu malam: tiada gambar rujukan malam.

## Masih anggaran

- Rumah dan kereta dipermudah. Jenis pokok bukan spesies sebenar di situ. Tiada orang.
- Dinding di bawah bumbung, tingkap dan pintu menara sebahagiannya terlindung dalam rakaman.
- Bilangan dan susunan motosikal.
- Bahagian bumbung yang tidak nampak dalam rakaman diisi dengan warna sekitarnya.
- Cuaca dan matahari terbenam ialah kesan cerita, bukan daripada rakaman.
