# Kenapa bank asyik OFFLINE?

**Status: diluluskan 25 Dis 2026, render akhir `renders/app-bank-offline-final.mp4` (MP4 tidak masuk git).** Jenama: MamatKilat.

- 43 s, 9:16, kartun 3D gaya tanah liat, 120 BPM. Rujukan gaya: `reports/threads-zafran-oren/`.
- Watak sendiri: **Mamat** (ikut foto pemilik) dan **Kilat** (maskot). Budak dan Oren tidak disalin.
- Logo TikTok MamatKilat yang diberi pemilik (`gambar/logo-tiktok.png`) ialah gambar profil dalam babak Follow.
- Tiada narator. Watak berceloteh "ek ok ok ek", satu bunyi 135 ms bagi setiap suku kata, dijana oleh `tools/celoteh.py` tanpa kredit.
- Teks utama dalam zon selamat TikTok (atas 160, bawah 480, kiri 60, kanan 140 px).

| # | Masa | Babak | Dialog |
|---|---|---|---|
| 1 | 0–4 | Warung malam, app tersangkut | Alamak… tak boleh bayar teh tarik! |
| 2–4 | 4–9.5 | Kilat jatuh dari atas | Takpe, meh Kilat cerita! / Bank kena hack AI ke? / Bank tak sahkan pun. |
| 5 | 9.5–14.5 | 1 · Apa jadi? | App Bank Islam tergendala. Bank buat semakan keselamatan. |
| 7 | 14.5–19.5 | 2 · Mana AI? Bot jahat cari lubang | AI disalah guna cari lubang sistem. Jauh lebih laju! |
| 8–9 | 19.5–25 | 3 · Duit selamat? Peti besi | Habis, duit saya? / Menteri kata, setakat ni tiada simpanan dicuri. |
| 10–13 | 25–34 | 4 · Jaga diri. Kilat menyambar telefon | Tapi jaga-jaga scammer! / JANGAN TEKAN! / …okey. |
| 14 | 34–37 | Malam jadi siang | Bayar tunai je lah! / Haa, pandai! |
| 15 | 37–43 | Follow | Follow MamatKilat untuk info AI lagi! |

## Arahan

```bash
export PW=$(node -e "console.log(require.resolve('playwright'))")
npm install                                   # three 0.188
node tools/masa.mjs && python3 tools/celoteh.py
node tools/bingkai.mjs 1080 boards/stills 20 2.8,6.15   # gambar pada saat tertentu
node tools/watak.mjs && node tools/papan.mjs            # helaian watak dan papan cerita
```

Render akhir (30 fps, dalaman 864 px, 12 sampel cahaya, 4 pekerja; boleh disambung):

```bash
python3 tools/bunyi.py                        # muzik + celoteh + kesan bunyi, -14 LUFS
for k in 0 1 2; do node tools/filem.mjs 864 renders/filem 12 $k 3 & done; node tools/filem.mjs 864 renders/filem 12 0 1 balik & wait
bash tools/gabung.sh renders/filem renders/app-bank-offline-final.mp4
```

Muzik: ElevenLabs `eleven_music_v2_5`, 120 BPM, 338 kredit. Kesan bunyi dijana kod atau diguna semula daripada projek lain.

Dialog dan masa: `scene/skrip.js`. Gerakan: `scene/filem.js`. Watak: `scene/watak.js`. Set: `scene/set.js`. Kad: `scene/lapisan.js`. Enjin: `scene/liat.js`.
