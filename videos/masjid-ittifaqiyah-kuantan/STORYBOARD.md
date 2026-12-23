# Masjid Ittifaqiyah, Kuantan: storyboard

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

## Anggaran dalam model

- Tinggi menara (kira-kira 23 m) dianggar daripada gambar.
- Rumah, pokok, kereta dan orang dipermudah; kedudukan setiap rumah tidak tepat.
- Tebing dan lebar Sungai Belat dianggar daripada peta dan satelit.
