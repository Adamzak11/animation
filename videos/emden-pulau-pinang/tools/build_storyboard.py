import os,html,sys
proj=sys.argv[1]
F=[
("Tarikh cangkuk","0.0–3.3","Pagi, 28 Oktober 1914.","28 OKTOBER + 1914","Hon kapal jauh, muzik masuk","frame-00-at-0.8s.png"),
("Pulau Pinang","3.3–6.0","Pelabuhan Pulau Pinang masih sunyi...","PULAU PINANG / masih sunyi...","Ombak, matahari naik","frame-01-at-5.6s.png"),
("Kapal masuk","6.0–10.8","...bila sebuah kapal perang masuk perlahan-lahan, dengan empat cerobong asap.","Kapal meluncur dari kiri, lencana 1-2-3-4, 4 CEROBONG ASAP","Pop pada setiap nombor","frame-02-at-10.4s.png"),
("Kapal British?","10.8–13.65","Semua sangka, itu kapal British.","Cop kuning KAPAL BRITISH? + bendera Union Jack","Cop","frame-03-at-13.3s.png"),
("Cerobong palsu","13.65–17.0","Tapi cerobong keempat itu... palsu.","Zoom ke 4 cerobong, bulatan merah, cop PALSU!, cerobong terhuyung","Cop + koyak kertas","frame-04-at-16.45s.png"),
("Poster: SMS Emden","17.0–20.6","Ia sebenarnya SMS Emden. Kapal perang Jerman...","Poster 'dikehendaki', siluet jadi kapal, bendera Jerman","Koyak kertas","frame-05-at-19.8s.png"),
("Paling diburu","20.6–22.7","...yang paling diburu di Lautan Hindi.","Cop merah PALING DIBURU","Cop","frame-06-at-21.7s.png"),
("Torpedo","22.7–28.3","Dalam beberapa minit, torpedo dilepaskan ke arah kapal Rusia, Zhemchug...","Malam biru, jejak torpedo, tag ZHEMCHUG","Koyak kertas","frame-07-at-26.8s.png"),
("Tenggelam","28.3–32.4","Zhemchug tenggelam. Lebih lapan puluh kelasinya terkorban.","Kilat letupan, kapal karam, cop TENGGELAM, kaunter 80+","Letupan + cop","frame-08-at-31.5s.png"),
("Kapal kedua","32.4–38.3","Ketika keluar, Emden bertembung pula dengan kapal Perancis, Mousquet... dan menenggelamkannya juga.","Mousquet datang dari kanan, letupan, cop KAPAL KEDUA","Letupan kecil + cop","frame-09-at-37.6s.png"),
("Pusingan: menyelamat","38.3–44.8","Tapi yang ramai tak tahu... Emden berhenti. Dan menyelamatkan tiga puluh enam kelasi musuh dari laut.","Sunburst kuning, pelampung timbul, kaunter 36","Muzik lembut","frame-10-at-43.6s.png"),
("Ditewaskan di Cocos","44.8–51.9","Dua belas hari kemudian, Emden akhirnya ditewaskan oleh kapal Australia, HMAS Sydney, di Kepulauan Cocos.","Kalendar 28 OKT → 9 NOV, +12 HARI, cop DITEWASKAN, peta laluan","Cop","frame-11-at-50.4s.png"),
("Kubur kelasi","51.9–56.6","Dan sampai hari ini, kubur kelasi Rusia itu masih ada di Pulau Pinang.","Senja ungu, batu nisan 1914 + bendera Rusia, bunga","Muzik reda","frame-12-at-55.5s.png"),
("CTA Follow","56.6–60.4","Follow untuk lebih banyak kisah sejarah yang ramai tak tahu.","Butang + FOLLOW → klik → ✓ DIIKUTI, KISAH SEJARAH","Klik tetikus, muzik tutup","frame-13-at-59.6s.png"),
]
e=html.escape
cards="".join(f'''<div class="frame"><img src="stills/{img}"><div class="meta"><div class="title">{i+1:02d}: {e(t)}</div><div class="time">{tm} s</div><div class="words">“{e(vo)}”</div><div class="act"><b>Skrin:</b> {e(sc)}</div><div class="act"><b>Bunyi:</b> {e(sd)}</div></div></div>''' for i,(t,tm,vo,sc,sd,img) in enumerate(F))
page=f'''<!doctype html><html lang="ms"><head><meta charset="utf-8"><title>Storyboard — Emden di Pulau Pinang</title><style>
body{{margin:0;background:#1f1b19;color:#f4eee0;font-family:Poppins,system-ui,sans-serif;padding:48px}}
h1{{font-size:44px;margin:0 0 6px}} .sub{{opacity:.75;font-size:20px;margin-bottom:32px}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:22px}}
.frame{{background:#2c2622;border-radius:12px;overflow:hidden}}
.frame img{{width:100%;display:block;aspect-ratio:9/16}}
.meta{{padding:12px 14px 16px}} .title{{font-weight:800;font-size:19px;color:#f2b544}}
.time{{font-size:15px;opacity:.7;margin:2px 0 8px}} .words{{font-size:15px;line-height:1.35;font-style:italic;margin-bottom:8px}}
.act{{font-size:13.5px;line-height:1.35;opacity:.85;margin-top:4px}}
</style></head><body><h1>Emden di Pulau Pinang, 1914 — Storyboard</h1>
<div class="sub">9:16 · 60.4 s · Suara: ElevenLabs “Zulfikar – Expressive Narrator” · Gaya: kolaj kertas retro, koyak kertas, sunburst, cop · 14 panel</div>
<div class="grid">{cards}</div></body></html>'''
open(os.path.join(proj,'boards/storyboard.html'),'w').write(page)
md=['---','format: 9:16 (1080×1920)','duration: 60.4s','message: Kapal Jerman SMS Emden menyamar dengan cerobong palsu, menyerang Pulau Pinang 1914 — tapi berhenti menyelamatkan musuh.','arc: cangkuk tarikh → penyamaran → pendedahan → serangan → pusingan (belas kasihan) → kesudahan → jejak hari ini → CTA','---','','# Storyboard — Emden di Pulau Pinang, 1914','']
for i,(t,tm,vo,sc,sd,img) in enumerate(F):
    md+= [f'## Frame {i+1} — {t}',f'- scene: {sc}',f'- duration: {tm} s',f'- voiceover: “{vo}”',f'- reads: boards/stills/{img}',f'- sound: {sd}','- status: draf, menunggu kelulusan','']
open(os.path.join(proj,'STORYBOARD.md'),'w').write("\n".join(md))
