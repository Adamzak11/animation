# Watak MamatKilat 3D

Model blok yang dibina ikut `rujukan.png` (lembaran depan, kiri, kanan, belakang daripada pemilik). Semua bentuk dijana kod dengan Three.js, tiada fail model luar.

| Fail | Isi |
|---|---|
| `scene/mamat.js` | Watak dan kawalannya: `new Mamat()`, kemudian `mamat.set(gaya)` setiap bingkai |
| `scene/blok.js` | Blok bersegi bucu tajam (satah → muka rata, tepi serong) dan poligon tebal |
| `scene/sotong.js` | "Sotong" Claude, maskot Claude Code: `new Sotong()`, kemudian `sotong.set(gaya)` |
| `scene/pentas.js` | Pentas hitam dengan lantai grid emas, dan `papar({kam, sasar, fov, gaya, sotong, n})` (`gaya: null` sorok Mamat) |
| `scene/uji-cakap.js` | Contoh bercakap 7 saat dengan gerak tangan |
| `scene/uji-dua.js`, `tools/celoteh-sotong.py` | Contoh dua watak bercakap 7 saat, dengan celoteh kod (0 kredit) |
| `tools/mulut.py` | Suara + masa perkataan → bentuk mulut setiap bingkai |
| `tools/gambar.mjs`, `tools/klip.mjs`, `tools/lembar.mjs`, `tools/lembar-sotong.mjs` | Gambar pegun, bingkai video, lembaran |

## Kawalan `gaya`
- `kepala`, `dada`, `tubuh`: putaran `[x, y, z]`; `di`, `pusing`, `lompat`, `kaki: [N, K]`, `topi`
- `mata` (0 pejam, 1 biasa, 1.2 besar; `[N, K]` untuk kenyit), `pandang: [x, y]`
- `kening: { y, r }` atau `yN, rN, yK, rK`; `r` positif = garang, negatif = sedih
- `mulut: { o bukaan 0–.27, w separuh lebar .1–.28, s senyum, gigi 0–1, c condong }`
- `K` (kiri dia) dan `N` (kanan dia): `{ ke: [x,y,z] pergelangan, siku: arah siku, bentuk: genggam|tunjuk|jempol|buka, halakan: arah jari, telapak: arah tapak }`. Untuk `siku`, `halakan` dan `telapak`, x positif = keluar dari badan

- `besar` (saiz tangan) dan `ruas: [lengan atas, lengan bawah]` (panjang) untuk pose yang menghala ke kamera

Contoh ekspresi dan pose siap ada dalam `gaya.json`.

## Sotong Claude
Kadar ikut sprite dalam program Claude Code: badan 12×8 piksel, mata 1×2, tangan 2×2, empat kaki 1×2, warna `rgb(215,119,87)`. Bucu dibulatkan dan badan menyala atas permintaan pemilik. Kedalaman badan dan kedudukan dua kaki di belakang ialah tafsiran sendiri, sebab sprite asal rata.

- `mata`: `petak | senang | besar | geram | sedih | picing | pejam | silang` (X), atau `[N, K]`; `kelip` 0–1; `pandang: [x, y]`
- `mati` 0–1 (oren surut dari atas ke bawah jadi kelabu; turunkan `cahaya` sekali) dan `rebah` 0–1 (kaki terkangkang, badan jatuh)
- `mulut: { w, o }` dalam piksel sprite (separuh lebar, bukaan). Lalai `{ w: 2.5, o: 0 }` = garis panjang bila diam; bercakap: o 0.7–1.9, w 0.9–2.2 ikut vokal
- `K`, `N`: `{ a: sudut angkat, d: ke depan, p: panjang }`; `kaki: [depan N, depan K, belakang N, belakang K]`
- `picit`: positif kemek, negatif meninggi; `lompat`, `tubuh`, `pusing`, `di`, `saiz`
- `cahaya`: nyala badan, halo dan pantulan di lantai (0 padam, 1 biasa, 1.5 terang)
- Maskot asal tiada mulut; mulut di sini tambahan pemilik. Bila bercakap, mulut terbuka, badan memantul dan menyala ikut suku kata

Contoh siap ada dalam `gaya-sotong.json`. Maskot ini milik Anthropic: jangan guna sebagai logo MamatKilat atau tunjuk seolah-olah video itu rasmi.
