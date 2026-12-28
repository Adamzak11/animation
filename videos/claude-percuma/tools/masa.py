"""Naskah -> masa setiap perkataan. python3 tools/masa.py   (tiada suara lagi: dianggar ikut kadar Shahrul; C = sotong, M = Mamat)
'|' memecah sari kata, '*' menandakan kata penting. Menulis data/masa.json dan scene/masa.js"""
import json,math,re
J=json.load(open('data/naskah.json')); suku=lambda w:{'AI':2,'PDF':3}.get(re.sub(r'\W','',w),max(1,len(re.findall('[aeiou]+',re.sub('(?<=[aeiou])(?=[ao])','-',w.lower()))))); t=0; B=[]; A=[]; R=lambda x:round(x,3)
for b in J['babak']:
    t0=math.ceil(t*4-1e-6)/4 if B else 0
    if B: B[-1]['t1']=t0
    B.append({'id':b['id'],'t0':t0,'t1':0}); t=t0+(.12 if len(B)>1 else .15); s0=None
    for a in b['ayat']:
        P=a['teks'].split('|'); W=[(w,i) for i,p in enumerate(P) for w in p.split()]; S=(a.get('sebut') or a['teks'].replace('*','').replace('|',' ')).split(); assert len(S)==len(W),a
        t+=0 if s0 is None else (.2 if s0==a['s'] else .22); s0=a['s']; O=[]
        for (w,i),q in zip(W,S):
            d=.12+.096*suku(q); O.append({'w':w.replace('*',''),'k':w[0]=='*','p':i,'n':suku(q),'a':R(t),'b':R(t+d-(0 if q[-1] in ',.!?…' else .05))}); t+=d+(.2 if q[-1]==',' else .3 if q[-1] in '.!?…' else 0)
        t-=.3; A.append({'babak':b['id'],'s':a['s'],'W':O})
    t+=.35
T=math.ceil((t+1.2)*4)/4; B[-1]['t1']=T; D={'TAMAT':T,'BABAK':B,'AYAT':A}; json.dump(D|{'anggaran':True,'tajuk':J['tajuk']},open('data/masa.json','w'),ensure_ascii=False); open('scene/masa.js','w').write('// dijana oleh tools/masa.py\nexport const DATA = '+json.dumps(D,ensure_ascii=False)+';\n')
n=sum(len(a['W']) for a in A); C=sum(len(w['w'])+1 for a in A for w in a['W']); print(f'{T} saat, {n} patah kata, {C} aksara')
for b in B: print(f"  {b['id']:8} {b['t0']:5.2f}-{b['t1']:<5.2f}",' / '.join(a['s']+': '+' '.join(w['w'] for w in a['W'])+f" ({a['W'][0]['a']:.1f}-{a['W'][-1]['b']:.1f})" for a in A if a['babak']==b['id']))
