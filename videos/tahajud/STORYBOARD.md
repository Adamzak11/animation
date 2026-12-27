# Tahajud: dua rakaat, malam ini

Video 60 saat, 9:16, 3D semi-real (Blender Cycles). Status: **ditangguhkan atas permintaan pemilik (25 Dis 2026). Storyboard versi 1 siap, belum diluluskan.** Belum ada render filem, suara atau bunyi.

Helaian: `boards/storyboard.jpg`

| Syot | Masa | Babak | Suara (Zulfikar, belum dijana) |
|---|---|---|---|
| 1 | 0–4 s | Tiga pagi | Tiga pagi. Satu taman sedang tidur. |
| 2 | 4–8 s | Satu lampu | Tapi ada satu rumah… lampunya menyala. |
| 3 | 8–13 s | Jam berbunyi | Beberapa minit tadi, jamnya berbunyi. Selimut terasa berat. |
| 4 | 13–17 s | Dia bangun | Dia boleh saja sambung tidur. Tapi dia bangun. |
| 5 | 17–22 s | Wuduk | Air wuduk sejuk. Mata terbuka, hati perlahan-lahan tenang. |
| 6 | 22–25 s | Sejadah | Satu sejadah. Satu niat. |
| 7 | 25–30 s | Berdiri solat | Tak ada orang tengok. Tak ada siapa puji. |
| 8 | 30–33 s | Hanya dia | Hanya dia… dan Tuhannya. |
| 9 | 33–41 s | Dalil | “Dan bangunlah pada sebahagian dari waktu malam, serta kerjakanlah sembahyang tahajud padanya, sebagai sembahyang tambahan bagimu.” |
| 10 | 41–46 s | Sujud | Dalam sujud, dia luahkan semua yang dia tak mampu cerita pada manusia. |
| 11 | 46–50 s | Berdoa | Dia mengadu. Dia meminta. Dan hatinya lega. |
| 12 | 50–55 s | Nak mula? | Nak mula? Tidur awal. Kunci jam. Bangun sebelum Subuh, mula dengan dua rakaat. |
| 13 | 55–60 s | Fajar | Malam ni… giliran kita. |

## Keputusan gaya
- Tenang: kamera perlahan, sambungan pudar, tiada cop, emoji atau kilauan putih.
- Watak dari belakang, dari sisi atau sebagai bayang. Muka tidak ditonjolkan; sisi muka nampak sedikit dalam syot 10 dan 11.
- Tiada azan, bacaan al-Quran atau nyanyian yang dijana AI.
- Teks dalam zon selamat TikTok (160 atas, 480 bawah, 60 kiri, 140 kanan pada 1080x1920).

## Belum tepat atau anggaran
- Setiap syot solat ialah satu kedudukan yang dipegang. Watak tidak bertukar gerakan solat di depan kamera.
- Taman, bilik dan masjid ialah reka bentuk umum, bukan tempat sebenar.
- Kedudukan bulan dipilih untuk cahaya, bukan kiraan waktu atau arah kiblat sebenar.
- Skrip dan kedudukan solat perlu disemak oleh ustaz sebelum disiarkan.

## Bina semula
Aset besar (`aset/`) tidak masuk git. Senarai ada dalam `RUJUKAN.md`.
`scene/figur.py` (badan dan jubah, simulasi kain) → `scene/barang.py` (selimut) → `scene/syot.py <syot> <lebar> <sampel> <folder>` → `tools/papan.cjs`.
`tools/py.sh` menunjuk kepada Python yang ada `bpy` 5.3.1; tukar laluannya jika persekitaran lain.

## Masa render (diukur pada 4 teras CPU, tiada GPU)
- Panel 720x1280, 40 sampel: 71 hingga 279 s setiap satu, dua serentak.
- Ujian: bingkai antara dua bingkai kunci boleh dibina daripada kedalaman (33 dB berbanding render sebenar, peta kedalaman suku saiz; tepi masih bergerigi dan perlu kedalaman saiz penuh). Jadi filem tidak perlu merender semua bingkai.
- Kecuali syot 5: air bergerak, jadi perlu dirender bingkai demi bingkai.
