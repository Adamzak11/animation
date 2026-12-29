# The 11 layers in detail

Strength of a layer: `R.tahap.kabus = .5` (0 to 1), `R.set({ kabus: 0, lampu: 1 })`, or a ceiling for good with `new Realistik({ had: { filem: .45 } })`.
Settings per object go in the third argument of `poles`: `{ skala, warna, timbul, kasar, tembus, warnaTembus, tepi, asas, logam, arah, acak }`.

| Layer | Main settings | Common mistake and its fix |
|---|---|---|
| 1 `hingar` | `skala` (bigger = finer pattern), `warna` (how much the colour varies), `arah` for wood grain, `acak: true` for planks | Every plank identical: add `acak`. Only for things that never move, because it depends on position. |
| 2 `timbul` | `timbul` | Looks scratched: too high. Wood is right near .02. |
| 3 `kasar` | `kasar`, `asas` (base roughness), `logam`, `basah` on floors | Everything shiny looks like plastic. Keep most things dry. |
| 4 `celah` | comes from the renderer: many light directions per frame | Grainy or striped: raise the sample count, not the strength. |
| 5 `bayang` | `cahaya: { arah, warna, kuat, lebar }`, or `matahari` in `Studio` | Two suns. Use one main direction; `lebar` softens the edge (.06 is afternoon sun). |
| 6 `tembus` | `tembus`, `warnaTembus` | Only visible when the light is **behind** the leaf or cloth. |
| 7 `pantulan` | `R.lantai(mesh, jenis, { basah, aras })` | Reflection floats: `aras` must be the exact height of the floor surface. One floor height per scene. Hide helpers with `R.tidakPantul(...)`. |
| 8 `tepi` | `tepi` per object, colour in `new Realistik({ tepi })` | A glowing outline everywhere looks like a game. Keep under .3 except metal. |
| 9 `kabus` | `kabus: { warna, dekat, jauh, kuat }` in metres from the camera | Fog colour must match the sky colour behind it. Off inside rooms. |
| 10 `lampu` | `R.lampu(mesh, { warna, kuat, cahaya, jarak })` | Wall burns out: lower `cahaya` first, then `jarak`. |
| 11 `filem` | `cahaya: { dedah }`, `had: { filem }` | ACES darkens and adds contrast. On a black stage hold it at .4 to .5. In a bright room raise `dedah` to about 1.1. |

Surfaces that carry a picture or text (`material.map`) are protected automatically: no bump, and very little texture.

## Prompts in Malay
Our own wording, for use in another tool or a new session. Fill in the brackets.

1. **Tekstur:** "Tambah corak hingar prosedur pada [dinding kayu]: urat memanjang ikut papan, warna berubah 10 hingga 15%, setiap papan berlainan sedikit. Jangan guna gambar tekstur. Bentuk kekal."
2. **Timbul:** "Guna corak yang sama sebagai ketinggian untuk mengubah arah permukaan, supaya celah [papan/bata] nampak dalam. Bentuk sebenar tidak berubah."
3. **Basah dan kering:** "Beri setiap benda kekasaran sendiri: [baldi] licin, [tembikar] kusam, [lantai] ada tompok basah yang licin dan bahagian kering yang kasar."
4. **Celah gelap:** "Gelapkan sudut dan tempat dua benda bersentuh, terutamanya bawah [tempayan, tangga], supaya semuanya nampak duduk atas lantai."
5. **Bayang matahari:** "Satu matahari petang dari [belakang kiri], rendah, warna jingga lembut. Bayang panjang, tajam dekat benda dan lembut bila jauh."
6. **Tembus cahaya:** "Biar cahaya dari belakang menembusi [daun, kain], jadi hijau kekuningan di tempat nipis."
7. **Pantulan lopak:** "Tambah lopak air pada [jalan]. Pantulkan adegan sebenar secara terbalik pada aras lantai, sedikit beralun, dan hanya di tempat basah."
8. **Tepi menyala:** "Tepi benda yang membelakangi kamera tangkap sedikit cahaya hangat. Logam lebih kuat, kayu hampir tiada."
9. **Kabus jauh:** "Benda lebih jauh daripada [11 m] pudar perlahan ke warna langit di belakangnya. Benda dekat tidak terjejas."
10. **Lampu hidup:** "[Pelita] menyala: mentol lebih terang daripada skrin biasa, ada halo lembut, dan cahayanya jatuh pada dinding dan benda berdekatan."
11. **Warna filem:** "Guna pemetaan warna ACES pada gambar akhir. Bahagian terang jangan pecah, bahagian gelap masih ada butiran, warna jenama kekal."
