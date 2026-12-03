import json,datetime as dt
exec(open('gen2.py').read().split("PH=[")[0])  # AN, BI, CH, dd helper fehlen evtl.
def dd(s): d,m,y=s.split('.'); return dt.date(2000+int(y),int(m),int(d))
D0=dt.date(2026,10,1)
# ---------- Queues: (verfügbar ab, Name, Fach-Kurzname für Wiederholung)
Q={k:[] for k in ('an','bi','ch','ph','ps')}
n=0
for ds,ts in AN:
    for t in ts:
        n+=1
        if n<=3: continue
        Q['an'].append((dd(ds),f'Einheit {n} · {t}',f'Ana E{n}'))
Q['an'].insert(0,(D0,'Einheit 1–3 · Bauplan + Einführung Histologie (Bauplan = Wiederholung)','Ana E1–3'))
ZB=[('ZB Teil I · Mikroskopie, Pro-/Eukaryonten, Membran (zu Ende lernen)','Bio ZB I'),('ZB Teil II (1/2) · Zytoskelett I+II','Bio ZB II'),('ZB Teil II (2/2) · Zellkontakte I+II','Bio ZB II'),('ZB Teil III (1/2) · Zellkern, ER','Bio ZB III'),('ZB Teil III (2/2) · Ribosomen, Golgi, Sekretion','Bio ZB III'),('ZB Teil IV (1/2) · Lysosom, Endozytose, Peroxisom, Mitochondrien','Bio ZB IV'),('ZB Teil IV (2/2) · Zellzyklus, Mitose, Zelltod','Bio ZB IV')]
for t,k in ZB: Q['bi'].append((D0,t,k))
for a,b in ((1,2),(3,4),(5,6),(7,None)):
    Q['bi'].append((D0,f'Wiederholung VL {a}'+(f' + {b}' if b else '')+' (Platta – schon gesehen, Lücken füllen)',f'Bio VL {a}'+(f'+{b}' if b else '')))
n=0
for ds,ts in BI:
    for t in ts:
        n+=1
        if n>=23: Q['bi'].append((dd(ds),f'VL {n} · {t}',f'Bio VL {n}'))
CHL=[(k,dd(ds),t) for k,ds,t in CH]
for k,d,t in CHL:
    if k>=7: Q['ch'].append((d,f'Stunde {k} · {t}',f'Chemie {k}'))
PH=['Leben messen','Statik & Dynamik','Biegen, Brechen, Strömen','Wärme & Stoffwechsel','Akustik bis Sonographie','Bioelektrizität','Induktion bis MRT','Licht in der Medizin','Ionisierende Strahlung']
for i,t in enumerate(PH): Q['ph'].append((D0,f'Kapitel {i+1} · {t}',f'Physik K{i+1}'))
PSD=[dt.date(2026,10,20)+dt.timedelta(7*i) for i in range(15)]
PSD=[x for x in PSD if x not in (dt.date(2026,12,22),dt.date(2026,12,29))]
for i,x in enumerate(PSD): Q['ps'].append((x,f'VL {i+1}',f'Psycho {i+1}'))
PER={'an':1,'bi':1,'ch':1,'ph':1,'ps':1}
N={'an':'Anatomie','ch':'Chemie','bi':'Biologie','ph':'Physik','ps':'Psychologie','te':'Terminologie','rv':'🔁 Wiederholen','buf':'Puffer'}
TPL={0:['bi','an','ch'],1:['ps'],2:['bi','an','ch'],3:['bi','an','ch'],4:[],5:['ph','an','ch'],6:['bi','an','ch','ps']}
HOL={1:['ch','an'],4:['ph','bi']}
FALL=['an','bi','ps','ph','ch']
NOTE={dt.date(2026,12,3):'Neustart 💪 freier Tag – voller Lerntag',dt.date(2026,12,8):'Chemie-Praktikum',dt.date(2026,12,9):'EidKM 16:15 – voller Lerntag bis nachmittags',dt.date(2027,1,13):'EidKM 16:15'}
for i in range(8):
    x=dt.date(2026,12,4)+dt.timedelta(7*i)
    if not (dt.date(2026,12,19)<=x<=dt.date(2027,1,6)): NOTE[x]='Physik-Praktikum (+ POL) – leichter Tag'
for i in range(8):
    x=dt.date(2026,12,1)+dt.timedelta(7*i)
    if not (dt.date(2026,12,19)<=x<=dt.date(2027,1,6)): NOTE.setdefault(x,'Halber Tag – Puffer + Wiederholen')
NOTE[dt.date(2026,12,8)]='Chemie-Praktikum – leichter Tag'
OLDCH=[(f'Chemie Stunde {a}+{a+1} (Altfragen ★ + Merke)',f'Chemie {a}+{a+1}') for a in (1,3,5)]
def take(f,d):
    if Q[f] and Q[f][0][0]<=d: return Q[f].pop(0)
te=['Lektion 1 (1/2) · Grammatik + erste Hälfte Wörter','Lektion 1 (2/2) · restliche Wörter + Übungen']
for l in range(2,15): te+=[f'Lektion {l} · Grammatik + Fachbegriffe',f'Lektion {l} · Wörter wiederholen + Übungen']
import math,re
def refs(k):
    m=re.match(r'Ana E(\d+)(?:–(\d+))?',k)
    if m:
        a=int(m.group(1)); b=int(m.group(2) or a); us=sorted({math.ceil(i/2) for i in range(a,b+1) if i<=28}); return ('anatomie',us)
    m=re.match(r'Bio ZB (I+V?|IV)',k)
    if m: return ('bio',[{'I':8,'II':9,'III':10,'IV':11}[m.group(1)]])
    m=re.match(r'Bio VL (\d+)(?:\+(\d+))?',k)
    if m:
        us=[int(x) for x in m.groups() if x]; us=[u if u<=7 else (12 if u<=30 else 13 if u<=36 else 14) for u in us]; return ('bio',sorted(set(us)))
    m=re.match(r'Chemie (\d+)(?:\+(\d+))?',k)
    if m: return ('chemie',[int(x) for x in m.groups() if x])
    m=re.match(r'Psycho (\d+)',k)
    if m: return ('psycho',[int(m.group(1))])
    m=re.match(r'Physik K(\d+)',k)
    if m: return ('physik',[int(m.group(1))])
    return None
ti=0; REV={}   # Datum -> Liste Kurzwiederholungen
def addrev(d,lab):
    for gi,off in enumerate((1,3,7,21)):
        x=d+dt.timedelta(off)
        REV.setdefault(x,[]).append((lab,gi+1))
Days=[]; d=dt.date(2026,12,3)
while d<=dt.date(2027,1,22):
    wd=d.weekday(); t=[]
    slots=(['bi','ch','ps'] if d==dt.date(2026,12,3) else list(TPL[wd]))+(HOL.get(wd,[]) if dt.date(2026,12,21)<=d<=dt.date(2027,1,6) else [])+(['an'] if ((dt.date(2026,12,21)<=d<=dt.date(2027,1,6) or (d>=dt.date(2027,1,7) and wd in (5,6))) and len([x for x in Q['an'] if x[0]<=d])>=2) else [])
    for f in slots:
        cnt=lambda g:sum(1 for x in t if x[0]==g)
        got=take(f,d) if cnt(f)<2 else None; g=f
        if not got:
            for g in FALL:
                if cnt(g)>=1: continue
                got=take(g,d)
                if got: break
            if not got:
                for g in FALL:
                    if cnt(g)>=2: continue
                    got=take(g,d)
                    if got: break
        if got:
            rf=refs(got[2]); t.append([g,got[1],'']+([{'f':rf[0],'r':[[u,0] for u in rf[1]]}] if rf else [])); addrev(d,got[2])
        else: t.append(['buf','Rückstand nachholen / Altfragen mischen',''])
    if wd==1 and not (dt.date(2026,12,19)<=d<=dt.date(2027,1,6)): t.append(['buf','Puffer: Rückstand nachholen',''])
    if wd==4 and not (dt.date(2026,12,19)<=d<=dt.date(2027,1,6)): t.append(['buf','Altfragen mischen (30 Min.) – nur wenn Energie übrig',''])
    if True:
        r=REV.get(d,[])
        if OLDCH:
            o=OLDCH.pop(0) if wd in (1,4) else None
            if o:
                rf=refs(o[1]); t.append(['ch',o[0],'alt · ~60 Min.',{'f':rf[0],'r':[[u,0] for u in rf[1]]}]); addrev(d,o[1])
        by={}
        for lab,gi in r:
            rf=refs(lab); key=rf[0] if rf else 'psycho'
            by.setdefault(key,[]).append((lab,gi,rf))
        for key,L in by.items():
            item=['rv',' · '.join(f'{l} (Runde {g})' for l,g,_ in L),f'je 5–10 Min.']
            rr=[[u,g] for l,g,rf in L if rf for u in rf[1]]
            if rr: item.append({'f':key,'r':rr})
            t.append(item)
        if ti<len(te) and d!=dt.date(2026,12,3): t.append(['te',te[ti],'30 Min.']); ti+=1
    Days.append({'d':d.isoformat(),'t':t,'n':NOTE.get(d,'')}); d+=dt.timedelta(1)
left={k:[x[1] for x in v] for k,v in Q.items()}
print({k:len(v) for k,v in left.items()},left['ps'][:2],'te',ti)
R=json.load(open('/tmp/lp_backup.json'))['days']
LO=[(k,x) for k,v in Q.items() for x in v if k!='ps']
for x in R:
    if x['d']>='2027-01-23':
        if LO and x['d']<='2027-01-25':
            k,it=LO.pop(0); rf=refs(it[2]); x['t'].insert(0,[k,it[1]+' (letzte neue Einheit)','']+([{'f':rf[0],'r':[[u,0] for u in rf[1]]}] if rf else []))
        Days.append(x)
json.dump({'v':10,'ver':10,'start':'2026-12-03','N':N,'days':Days},open('/home/claude/chemie-trainer/src/lernplan.json','w'),ensure_ascii=False)
for x in Days[:10]: print(x['d'],x['n'],' | '.join(f"{a}:{b[:40]}" for a,b,*c in x["t"]))
