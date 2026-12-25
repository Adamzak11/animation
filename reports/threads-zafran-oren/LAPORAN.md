# Pecahan video: "Nak buat video macam ni?" (budak dan Oren)

- **Sumber:** [@zafran.hakimi di Threads](https://www.threads.com/@zafran.hakimi/post/DhVz1WdkpbC)
- **Format:** 9:16, 720×1280 (versi Threads), 30 fps, 38 s
- **Papan cerita:** `papan-cerita.jpg`
- Post itu ada dua video lain daripada orang yang membalas. Laporan ini hanya tentang video utama.

## 1. Kesimpulan

Video ini ialah **kartun 3D gaya tanah liat** (macam patung mainan lembut) dengan dua watak yang berbual: seorang budak berhoodie putih, dan **Oren**, maskot berbentuk kotak oren berdaun. Ia tutorial 5 langkah, dan video itu sendiri ialah contoh hasilnya.

Semuanya nampak dijana dengan kod. Saya tidak nampak tanda model video AI.

- **Bentuk kekal tepat.** Kedudukan lampu, tingkap yang menyala, poster dan logo pada laptop sama dalam semua babak.
- **Muka ialah grafik rata** (mata, kening, mulut) yang bertukar bentuk di atas kepala 3D.
- **Petunjuk dalam video:** kad eksport menulis `frame 2,280`. 38 saat × 60 fps = 2,280, sama dengan panjang video ini. Jadi versi asalnya mungkin 60 fps.
- **Alat:** pembuat sendiri menyebut Claude Code dalam post dan video. Enjin 3D tidak dinyatakan.

## 2. Penemuan paling menarik: watak tidak bercakap

**Tiada narator dan tiada perkataan sebenar.** Watak mengeluarkan bunyi "celoteh" pendek, macam dalam permainan Animal Crossing, dan penonton membaca sari kata.

Saya ukur trek suara itu:

| | Budak | Oren |
|---|---|---|
| Nada | kira-kira 230 Hz (rendah) | kira-kira 430 Hz (tinggi) |
| Panjang setiap bunyi | 130 ms, sentiasa sama | 130 ms, sentiasa sama |
| Kaitan dengan sari kata | satu bunyi untuk hampir setiap suku kata | sama |

Contoh: "Guna app apa?" ada 5 suku kata dan 5 bunyi. "Takpe. Meh saya ajar!" ada 7 dan 7.

Kelebihannya: tiada kos suara, tiada masalah sebutan, dan watak terasa comel. Kelemahannya: penonton yang tidak membaca skrin tidak akan faham apa-apa.

## 3. Babak demi babak

| # | Masa | Apa yang kelihatan | Teks dan kad | Sari kata |
|---|---|---|---|---|
| 1 | 0:00–0:04 | Dekat muka budak yang sedih di depan laptop, bilik waktu malam | **Nak buat video macam ni?** | Budak: "Nak, tapi saya tak pandai edit…" |
| 2 | 0:04–0:09 | Kamera undur, Oren **melompat masuk** dari kanan | – | Oren: "Takpe. Meh saya ajar!" · "Guna app apa?" · "Claude Code je." |
| 3 | 0:09–0:13 | Dekat pada Oren | `LANGKAH 1 · REFERENCE`, 4 gambar dipilih satu demi satu | "Satu. Cari video yang korang suka. Screenshot 3 ke 4 scene." |
| 4 | 0:13–0:17 | Dekat pada budak | `LANGKAH 2 · CERITA`, prompt ditaip dalam tetingkap Claude Code | "Dua. Upload, lepas tu cerita kat Claude." |
| 5 | 0:17–0:21 | Dekat pada Oren | `LANGKAH 3 · PLAN`: Watak, Skrip, Scene, Lagu 120 BPM | "Tiga. Minta plan dulu. Jangan terus buat." |
| 6 | 0:21–0:27 | **Jenaka:** mata Oren jadi titik kecil, kemudian membesar semula | `LANGKAH 4 · TEGUR`: "0:22 mata Oren kecil sangat, besarkan" → `✓ Dah besarkan` | "Empat. Tengok, lepas tu tegur." · "Mata dia kecil sangat." · "Ha, baru comel!" |
| 7 | 0:27–0:30 | Dua watak bersama | `LANGKAH 5 · EXPORT`: 8 gambar kecil penuh satu demi satu, bar 0% ke 100% | "Lima. Minta export jadi mp4." |
| 8 | 0:30–0:32 | **Malam jadi siang.** Dua-dua mengangkat tangan | – | "Eh, dah siap!" · "Kan dah cakap." |
| 9 | 0:32–0:38 | Sama, kad profil turun, kursor menekan butang | **Follow Zafran**, `Follow` → `Following` | "Follow Zafran kalau nak banyak lagi tips & step by step!" |

Prompt yang ditunjukkan dalam babak 4:

> Buat video 3D comel, 9:16. Dua watak: budak & Oren. Ikut mood gambar ni, tapi jangan tiru. Tanya dulu kalau tak jelas.

## 4. Resipi gaya

| Unsur | Cara |
|---|---|
| **Bentuk** | Bulat dan lembut. Rambut ialah gumpalan bola yang bercantum, kaki Oren mencair ke badan |
| **Cahaya** | Satu lampu hangat dari kiri atas, bayang lembut, tepi terang nipis |
| **Warna** | Hampir satu keluarga warna sahaja: oren, perang gelap, krim. Hijau pada daun sahaja |
| **Set** | Satu bilik untuk seluruh video: meja, poster, lampu hiasan, tingkap bandar |
| **Muka** | Mata bujur hitam dengan dua titik putih. Sedih, berkelip, senyum, mata `^ ^`, mulut bergerak masa berceloteh |
| **Kamera** | Tiga jarak: dekat budak, dekat Oren, berdua. Tiada bingkai yang betul-betul pegun |
| **Peralihan** | Bulatan bercahaya oren membesar dari muka watak seterusnya, kira-kira 0.3 s. Enam kali |
| **Kad** | Kotak hitam bucu bulat di atas kepala, dengan label langkah dan bar 5 bahagian |
| **Sari kata** | Putih, garis hitam tebal, satu perkataan muncul setiap kali. Kata kunci oren |

## 5. Bunyi

- **Muzik:** 120 BPM (diukur). Perlahan pada 3 saat pertama, **hampir senyap pada 3.0–3.7 s, kemudian drop kira-kira pada saat ke-4**, sejurus sebelum Oren melompat masuk (4.4 s).
- **Kelantangan:** −14.1 LUFS. Puncak +0.8 dBFS, jadi ada risiko bunyi pecah sedikit.
- **Kesan bunyi:** Gemini mendengar beberapa bunyi pop dan geseran piring hitam. Masanya tidak saya sahkan.

## 6. Kenapa ia berkesan

1. **Video itu bukti kepada janjinya.** "Nak buat video macam ni?" dijawab oleh video itu sendiri.
2. **Penonton nampak diri mereka** dalam budak yang sedih, bukan dalam guru.
3. **Jenaka mengajar.** Mata Oren yang mengecil menunjukkan maksud "tegur" tanpa penerangan.
4. **Satu set, satu keluarga warna.** Murah untuk dibina dan mudah dikenali.
5. **Ada perubahan yang jelas:** malam jadi siang bila video siap.
6. **Bar 5 langkah** membuat penonton tahu berapa lama lagi.

## 7. Yang boleh diperbaiki

- **Kad langkah 3 kosong kira-kira setengah saat** sebelum isinya muncul.
- **Teks dalam kad kecil.** Prompt di langkah 2 paling berguna, tetapi paling susah dibaca di telefon. Ia hilang kurang daripada setengah saat selepas habis ditaip.
- **Sari kata menutup kaki Oren dan laptop.**
- **CTA kira-kira 5.5 saat**, agak panjang untuk video 38 saat.
- **Langkah dalam video dan post tidak sama.** Post menyuruh beri link, video menyuruh ambil screenshot.

## 8. Cara buat semula

1. **Watak sendiri.** Budak, Oren, poster tin dan logo ialah jenama Zafran, jadi jangan salin. Ambil gayanya sahaja.
2. **Skrip dialog** kira-kira 75 patah perkataan: masalah, 5 langkah, satu jenaka, hasil.
3. **Watak 3D** daripada bentuk yang bercantum lembut. Dua cara: shader SDF (bentuk matematik dalam kad grafik), atau Blender.
4. **Muka 2D** di atas kepala: 6 hingga 8 ekspresi.
5. **Satu bilik** dengan dua tetapan cahaya: malam dan siang.
6. **Celoteh:** satu bunyi pendek 130 ms bagi setiap suku kata, dua nada berbeza. Boleh dijana dengan kod, tanpa kredit ElevenLabs.
7. **Muzik 120 BPM** yang senyap sekejap, kemudian drop bila watak kedua masuk.
8. **Kad, bar langkah dan sari kata** sebagai lapisan HTML.

## 9. Cara semakan dan perkara belum pasti

- **Disemak sendiri:** satu bingkai setiap saat, 10 saat pertukaran secara rapat, teks di skrin, nada dan masa celoteh, tempo dan kelantangan.
- **Cara bentuk dibina** ialah tafsiran. Cantuman lembut pada rambut, hoodie dan kaki menunjukkan SDF atau metaball, tetapi kodnya tidak dikongsi.
- **Celoteh:** Gemini pada mulanya memberi transkrip yang direka dan tidak sepadan dengan video. Bila ditanya semula, ia kata tiada perkataan Melayu. Ukuran saya menyokong jawapan kedua, tetapi saya sendiri tidak boleh mendengar.
- **Sumber muzik** tidak diketahui.
- **rea-video:** mengesan 7 syot, dan sempadannya sama dengan enam peralihan yang saya jumpa. Semua syot dinilai **3D**, dengan keyakinan sederhana (52–54%). Semakan Gemini di dalamnya gagal kerana kuota habis, jadi penilaian itu daripada ukuran sahaja. Jadual di atas ada 9 babak sebab saya asingkan kemasukan Oren dan kad Follow.
