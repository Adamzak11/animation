// TOPIK: tajuk, susunan babak dan dialog. Tukar semuanya untuk video baharu.
export const TAMAT = 19;                                   // panjang video (saat)
export const TAJUK = ['Tajuk video', 'di *SINI'];           // cangkuk, satu baris setiap teks; * = kuning
export const PROFIL = { nama: ['Mamat', 'Kilat'], bio: 'Info AI & teknologi' };
export const SUSUNAN = [['cangkuk', 0], ['masuk', 4], ['satu', 8.5], ['follow', 13]];   // [id, saat mula]; guna gandaan 0.5 s (120 BPM)
// [siapa, saat, ayat]  M = Mamat, K = Kilat, * = kata kuning, | = potong sari kata (paling panjang kira-kira 20 huruf). Semua huruf besar = menjerit
export const DIALOG = [
  ['M', .9, 'Alamak… | ayat *contoh pertama!'],
  ['K', 4.7, 'Takpe, | meh Kilat *cerita!'], ['M', 6.6, 'Betul ke *ni?'],
  ['K', 8.8, 'Satu. | Ini langkah *contoh. | Tukar *ayat ini.'],
  ['K', 13.4, 'Follow *MamatKilat | untuk info *AI lagi!']];
export const SUKU = {};                                     // betulkan bilangan suku kata kalau perlu, cth { chip: 1 }
