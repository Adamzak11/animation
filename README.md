# animation

| Folder | Isi |
|---|---|
| `videos/emden-pulau-pinang/` | Video A1 pertama: "Emden di Pulau Pinang, 1914" (HyperFrames + ElevenLabs) |
| `videos/tahajud/` | "Tahajud: dua rakaat, malam ini": 3D semi-real (Blender), peringkat storyboard |
| `videos/app-bank-offline/` | "Kenapa bank asyik OFFLINE?": kartun 3D tanah liat MamatKilat, tanpa narator (Three.js), siap |
| `videos/claude-quick-write/` | "4 trik Claude ramai tak tahu": papan kekunci 3D + tetingkap kod (Three.js), suara Shahrul, 52 s |
| `videos/claude-percuma/` | Claude percuma boleh buat apa je? Soal jawab sotong Claude dan MamatKilat 3D, suara Aisyah dan Shahrul, 45 s 60 fps |
| `karakter/mamatkilat/` | Watak MamatKilat 3D (blok, topi terbalik): model, ekspresi, pose dan mulut ikut suara |
| `reports/` | Laporan pecahan video rujukan (rea-video) |
| `.claude/skills/3d-lawa/` | Skill **3D Lawa**: papan kekunci 3D, tetingkap terapung, suara Shahrul, sari kata ikut suara |
| `.claude/skills/3d-building/` | Skill **3D Building**: filem dron 3D bangunan sebenar |
| `.claude/skills/kartun-kilat/` | Skill **Kartun Kilat**: kartun 3D tanah liat MamatKilat, tanpa narator, suara "ek ok" |
| `.claude/skills/soal-jawab/` | Skill **Soal Jawab**: Mamat dan sotong Claude berbual, suara Shahrul dan Aisyah, prop 3D, 60 fps |
| `.claude/skills/realistik/` | Skill **Realistik**: 11 lapisan rupa filem (tekstur, bayang, lopak, kabus, lampu) untuk video penceritaan |
| `.claude/skills/a1/` | Skill **A1**: gaya dan aliran kerja siri "Sejarah Yang Ramai Tak Tahu" |

## Buat video 3D Lawa baharu
```
/3d-lawa <topik>
```

Aliran kerjanya: semak fakta → naskah → babak → **storyboard untuk kelulusan** → suara ElevenLabs (Shahrul) → bunyi → render → semak → caption. Masa setiap babak ikut suara secara automatik; muzik sedia ada boleh diguna semula tanpa kredit.

## Buat video soal jawab baharu
```
/soal-jawab <topik>
```

Sotong Claude bertanya, Mamat menjawab. Aliran kerjanya: semak fakta → dialog → **storyboard untuk kelulusan** → dua suara ElevenLabs (Aisyah dan Shahrul) → bunyi → render 60 fps → semak → caption. Selepas ayat diubah, hanya bingkai yang berubah dirender semula.

## Beri rupa filem pada video penceritaan
```
/realistik <grafik mana, dan apa yang anda mahu>
```

Dipakai terus untuk video **penceritaan gaya filem**. Video jenis lain tidak disentuh, kecuali anda sebut sendiri, contohnya `/realistik babak hujan: lopak air dan lampu sahaja, tanpa kabus`. Bentuk model tidak diubah, dan tiada kredit digunakan.

## Buat kartun MamatKilat baharu
```
/kartun-kilat <topik>
```

Aliran kerjanya: semak fakta → dialog → babak dan kad → **storyboard untuk kelulusan** → render → semak → caption. Suara dan kesan bunyi percuma; muzik sedia ada boleh diguna semula.

## Buat video A1 baharu
Dalam sesi Claude Code baharu pada repo ini, taip:

```
/a1 <topik atau "pilih kisah sejarah yang menarik">
```

Aliran kerjanya: kaji dan sahkan fakta → skrip Melayu 60 s → suara ElevenLabs (Zulfikar) → babak HyperFrames gaya kolaj kertas → **storyboard untuk kelulusan** → muzik dan kesan bunyi → preview draf → render akhir → caption, SEO dan prompt cover.
