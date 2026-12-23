# Masjid Ittifaqiyah, Kuantan: storyboard versi 2

Video 3D gaya dron FPV, kira-kira 45 saat, 9:16. Dibina dengan Three.js. Rujukan gaya: `reports/threads-syukri-dun-sarawak/`.

- Helaian: `boards/storyboard.jpg`, gambar pegun: `boards/stills/`, teks panel: `boards/frames.json`
- Kamera dan suasana setiap panel: `scene/shots.json`
- Status: **menunggu kelulusan. Belum ada animasi, muzik atau video.**

## Render gambar pegun

```bash
npm install
export PW=$(node -e "console.log(require.resolve('playwright'))")
node scene/render.mjs 1080 renders/stills          # semua panel
node scene/render.mjs 540 renders/uji 05,06        # panel tertentu
node tools/board.cjs                                # susun helaian daripada boards/stills
```

Dalam container tanpa GPU, 3 proses serentak mengambil kira-kira 2.3 saat bagi setiap gambar 1080x1920.

## Diukur daripada rakaman dron

Ukuran dalam `data/ukur.json` (meter), dikira daripada tiga bingkai dron (30, 32 dan 36 s) serta satelit. Ralat median 1.3 hingga 1.9 piksel, paling besar kira-kira 9 piksel. `scene/mosque.js` membina bentuk terus daripada titik ini. `scene/semak.json` ialah kamera dron yang sama, untuk membandingkan model dengan rakaman.

- Menara: badan 14 m, hujung kubah kira-kira 18 m (versi 1 tersalah anggar 23 m).
- Bumbung dewan, serambi, kanopi, dua khemah, kabin, bangunan utara, gelanggang futsal dan kereta.

## Digugurkan daripada versi 1

- Sungai Belat: tiada gambar dekat.
- Syot dekat rumah: bentuk setiap rumah tidak disahkan.
- Lampu masjid waktu malam: tiada gambar rujukan malam.

## Masih anggaran

- Rumah, pokok dan orang dipermudah, dan hanya jadi latar.
- Dinding di bawah bumbung, tingkap dan pintu menara sebahagiannya terlindung dalam rakaman.
- Motosikal belum dimasukkan.
- Tompok warna pada bumbung kuning dan hijau dipermudah.
- Cuaca dan matahari terbenam ialah kesan cerita, bukan daripada rakaman.
