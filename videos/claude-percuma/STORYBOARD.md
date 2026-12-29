# Claude PERCUMA boleh buat apa je?

Status: **siap** (`renders/claude-percuma-final.mp4`: 45.5 s, 1080x1920, 60 fps, 12 Mbps, -14 LUFS). MP4 tidak masuk git.

Format soal jawab dua watak: **sotong Claude bertanya, MamatKilat menjawab** (permintaan pemilik). 9:16, 45.5 saat, 8 babak. Watak daripada `karakter/mamatkilat/`.

| Fail | Isi |
|---|---|
| `data/naskah.json` | dialog. `s`: C = sotong, M = Mamat; `|` pecahan sari kata; `*` kata penting |
| `tools/masa.py` | masa setiap perkataan (sekarang dianggar) |
| `scene/filem.js` | kamera, gerak watak dan prop setiap babak |
| `scene/prop.js` | prop 3D: fail, carian, gelombang suara, game, kalendar, bateri, jadual |
| `boards/storyboard.jpg` | 18 panel: `node tools/papan.mjs 1` |

Render: `python3 tools/suara.py` (masa dan mulut ikut suara sebenar), `python3 tools/bunyi.py`, `bash tools/render.sh`, `bash tools/gabung.sh renders/filem renders/claude-percuma-final.mp4`.

Suara: Mamat = Shahrul (`1uDSnuWUOvbosqTWAzfW`), sotong = Aisyah – Energetic Anime Character (`AHZrC3koSCQHU4zbOI0Z`), eleven_v4, kira-kira 351 kredit (termasuk ayat penutup baharu). Muzik `muzik-teknologi.mp3` diguna semula dan kesan bunyi dijana kod: 0 kredit.

**Versi 2:** panel 15 ikut permintaan pemilik. Warna oren sotong surut jadi kelabu malap, cahaya padam, mata jadi X dan dia jatuh. Dia menyala semula pada awal panel 16. Urutan: `boards/panel15.jpg`.

**Versi 3:** sotong kini ada mulut (permintaan pemilik). Diam: garis panjang lurus. Bercakap: terbuka ikut suku kata. Pelekat RM0 dipindah ke dahi supaya tidak menutup mulut. Ujian dengan suara: `tools/uji-mulut.mjs`.

**Penutup:** ayat akhir ditukar atas permintaan pemilik kepada "Follow untuk tahu lebih lagi tentang AI!", dan "Nak tahu caranya?" dibuang.
