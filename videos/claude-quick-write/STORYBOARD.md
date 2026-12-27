# 4 trik Claude ramai tak tahu

Status: **storyboard diluluskan 25 Dis 2026 dengan suara Shahrul.** Video akhir: `renders/claude-4-trik-final.mp4` (tidak masuk git).

- Format: 9:16, 1080×1920, 30 fps, 52.5 saat
- Gaya: pentas papan kekunci 3D, tetingkap terapung, sari kata rata kiri, peralihan kabur + zum
- Warna: hitam, kayu gelap, krim, satu aksen kuning MamatKilat
- Suara: "Shahrul – Energetic Social Media Creator" (ElevenLabs `1uDSnuWUOvbosqTWAzfW`, `eleven_v4`), 312 kredit
- Muzik: `eleven_music_v2_5`, 120 BPM, 405 kredit. Kesan bunyi dijana kod (`tools/bunyi.py`), 0 kredit

## Skrip (kira-kira 100 patah perkataan)
1. Quick Write dalam Claude boleh menaip di hampir semua aplikasi. Ini empat trik yang ramai tak tahu.
2. Satu. Tersilap cakap? Betulkan terus. "Jumpa pukul tiga, eh silap, pukul empat." Claude tulis yang betul saja.
3. Dua. Segan bercakap depan orang? Tahan Alt kanan, kemudian taip arahan. Claude siapkan balasannya.
4. Tiga. Ada ayat panjang berjela? Highlight dahulu, kemudian suruh Claude pendekkan.
5. Empat. Nama selalu salah eja? Masukkan dalam Words to recognize, supaya Claude kenal.
6. Pasal privasi, audio tidak disimpan. Arahan pula masuk senarai, dan boleh dipadam.
7. Save dulu video ni. Follow MamatKilat untuk trik AI lagi.

## Rantaian gambar
Kekunci menaip sendiri → Ctrl kanan menyala → kad suara kuning → mesej siap → Alt kanan menyala → arahan ditaip → balasan → perenggan dihighlight → ayat pendek → "Mama Kilat" → tetapan → "MamatKilat" → privasi → senarai 4 trik → kekunci kilat dan butang Follow.

## Fail
`scene/skrip.js` (masa dan sari kata), `scene/babak.js` (kamera dan kekunci), `scene/lapisan.js` (tetingkap), `scene/kekunci.js` (papan kekunci). Storyboard: `node tools/papan.mjs 1`.

Ubah masa: `data/ayat.json` → `python3 tools/suara.py` → `node tools/masa.mjs` → `python3 tools/bunyi.py` → `bash tools/render.sh <keluar.mp4>` → `bash tools/gabung.sh renders/filem <keluar.mp4>` → `python3 tools/semak.py <keluar.mp4>`.

Masa panel dalam `boards/` ialah anggaran sebelum suara dijana; masa sebenar ada dalam `scene/skrip.js`.
