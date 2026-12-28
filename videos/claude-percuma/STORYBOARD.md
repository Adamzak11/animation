# Claude PERCUMA boleh buat apa je?

Status: **storyboard versi 3, menunggu kelulusan.** Suara, muzik dan filem belum dijana.

Format soal jawab dua watak: **sotong Claude bertanya, MamatKilat menjawab** (permintaan pemilik). 9:16, kira-kira 41 saat, 8 babak. Watak daripada `karakter/mamatkilat/`.

| Fail | Isi |
|---|---|
| `data/naskah.json` | dialog. `s`: C = sotong, M = Mamat; `|` pecahan sari kata; `*` kata penting |
| `tools/masa.py` | masa setiap perkataan (sekarang dianggar) |
| `scene/filem.js` | kamera, gerak watak dan prop setiap babak |
| `scene/prop.js` | prop 3D: fail, carian, gelombang suara, game, kalendar, bateri, jadual |
| `boards/storyboard.jpg` | 18 panel: `node tools/papan.mjs 1` |

Selepas lulus: suara Mamat (Shahrul) dan sotong (Aisyah – Energetic Anime Character, `AHZrC3koSCQHU4zbOI0Z`, pilihan pemilik), gerak mulut ikut suara sebenar, muzik sedia ada, kemudian render 1080p 30 fps.

**Versi 2:** panel 15 ikut permintaan pemilik. Warna oren sotong surut jadi kelabu malap, cahaya padam, mata jadi X dan dia jatuh. Dia menyala semula pada awal panel 16. Urutan: `boards/panel15.jpg`.

**Versi 3:** sotong kini ada mulut (permintaan pemilik). Diam: garis panjang lurus. Bercakap: terbuka ikut suku kata. Pelekat RM0 dipindah ke dahi supaya tidak menutup mulut. Ujian dengan suara: `tools/uji-mulut.mjs`.
