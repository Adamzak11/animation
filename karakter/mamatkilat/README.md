# Watak MamatKilat 3D

Model blok yang dibina ikut `rujukan.png` (lembaran depan, kiri, kanan, belakang daripada pemilik). Semua bentuk dijana kod dengan Three.js, tiada fail model luar.

| Fail | Isi |
|---|---|
| `scene/mamat.js` | Watak dan kawalannya: `new Mamat()`, kemudian `mamat.set(gaya)` setiap bingkai |
| `scene/blok.js` | Blok bersegi bucu tajam (satah → muka rata, tepi serong) dan poligon tebal |
| `scene/pentas.js` | Pentas hitam dengan lantai grid emas, dan `papar({kam, sasar, fov, gaya, n})` |
| `scene/uji-cakap.js` | Contoh bercakap 7 saat dengan gerak tangan |
| `tools/mulut.py` | Suara + masa perkataan → bentuk mulut setiap bingkai |
| `tools/gambar.mjs`, `tools/klip.mjs`, `tools/lembar.mjs` | Gambar pegun, bingkai video, lembaran |

## Kawalan `gaya`
- `kepala`, `dada`, `tubuh`: putaran `[x, y, z]`; `di`, `pusing`, `lompat`, `kaki: [N, K]`, `topi`
- `mata` (0 pejam, 1 biasa, 1.2 besar; `[N, K]` untuk kenyit), `pandang: [x, y]`
- `kening: { y, r }` atau `yN, rN, yK, rK`; `r` positif = garang, negatif = sedih
- `mulut: { o bukaan 0–.27, w separuh lebar .1–.28, s senyum, gigi 0–1, c condong }`
- `K` (kiri dia) dan `N` (kanan dia): `{ ke: [x,y,z] pergelangan, siku: arah siku, bentuk: genggam|tunjuk|jempol|buka, halakan: arah jari, telapak: arah tapak }`. Untuk `siku`, `halakan` dan `telapak`, x positif = keluar dari badan

- `besar` (saiz tangan) dan `ruas: [lengan atas, lengan bawah]` (panjang) untuk pose yang menghala ke kamera

Contoh ekspresi dan pose siap ada dalam `gaya.json`.
