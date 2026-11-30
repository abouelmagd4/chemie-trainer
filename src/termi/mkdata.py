import json,random
random.seed(7)
exec(open('/home/claude/medizin/termi/ar_l1.py').read())
V=json.load(open('/home/claude/medizin/termi/v1.json'))
G={'f':'f.','m':'m.','n':'n.'}
import re
def M(d): return {re.sub(r'^\((der|die|das)\) ','',x.strip()).replace(' (paarig)','') for x in d.split(',')}
def d2(d): return ', '.join([re.sub(r'^\((der|die|das)\) ','',x.strip()) for x in d.split(',')][:2])
def de1(d): return d.split(',')[0].strip()
def forms(w,g,s):
    st=w[:-1] if g=='ae' else w[:-2]
    if s=='f': return dict(ns=w,gs=st+'ae',np=st+'ae',gp=st+'arum')
    if s=='m': return dict(ns=w,gs=st+'i',np=st+'i',gp=st+'orum')
    return dict(ns=w,gs=st+'i',np=st+'a',gp=st+'orum')
Q=[]
def add(q,o,a,e,ea):
    idx=list(range(len(o))); random.shuffle(idx); o2=[o[i] for i in idx]
    Q.append({"s":1,"q":q,"o":o2,"a":idx.index(a),"e":e,"ea":ea})
# Latein -> Deutsch
for w,g,s,d in random.sample(V,24):
    others=random.sample([d2(x[3]) for x in V if x[0]!=w and not (M(x[3])&M(d))],4)
    add(f'Was bedeutet „{w}, {g} {G[s]}“?',[d2(d)]+others,0,
        f'{w}, {g} {G[s]} = {d}',f'{w} = {AR_V[w]}')
# Deutsch -> Latein
for w,g,s,d in random.sample(V,14):
    others=random.sample([x for x in V if x[0]!=w and not (M(x[3])&M(d))],4)
    add(f'Wie heißt „{de1(d).split(") ")[-1]}“ auf Latein?',[f'{w}, {g} {G[s]}']+[f'{x[0]}, {x[1]} {G[x[2]]}' for x in others],0,
        f'{de1(d)} = {w}, {g} {G[s]}',f'{AR_V[w]} = {w}')
# Formen
FN={'gs':'Genitiv Singular','np':'Nominativ Plural','gp':'Genitiv Plural'}
pick=[v for v in V if v[0] in ('vertebra','nervus','ostium','vena','ramus','ligamentum','fossa','musculus','atrium','scapula','gyrus','cavum')]
for w,g,s,d in pick:
    f=forms(w,g,s); st=w[:-1] if g=='ae' else w[:-2]
    k='gp' if s=='f' else random.choice(['np','gp'])
    if s=='n': k='np' if w in('ostium','cavum','atrium') else 'gp'
    pool=[st+x for x in ['a','ae','arum','i','orum','um','us','is','is']]
    wrong=[x for x in dict.fromkeys(pool) if x!=f[k]][:]; random.shuffle(wrong)
    add(f'Wie lautet der {FN[k]} von „{w}, {g} {G[s]}“ – {d2(d).split(", ")[0]}?',[f[k]]+wrong[:4],0,
        f'{["a","o","o"]["fmn".index(s)]}-Deklination, {G[s]}: Nom. Sg. {f["ns"]} · Gen. Sg. {f["gs"]} · Nom. Pl. {f["np"]} · Gen. Pl. {f["gp"]}.',
        {'f':'مؤنث: -a / -ae / -ae / -arum','m':'مذكر: -us / -i / -i / -orum','n':'محايد: -um / -i / -a / -orum'}[s])
# Genus
for w in ['uterus','prostata','cranium','condylus','ischium','labium']:
    v=next(x for x in V if x[0]==w)
    add(f'Welches Genus hat „{w}“ – {d2(v[3]).split(", ")[0]}?',['maskulin (m.)','feminin (f.)','neutrum (n.)'],'mfn'.index(v[2]),
        f'{w}, {v[1]} {G[v[2]]}',{'m':'مذكر (‎-us)','f':'مؤنث (‎-a)','n':'محايد (‎-um)'}[v[2]].replace('‎',''))
# Grammatik
G2=[
('Welche zwei Kasus brauchst du in der medizinischen Terminologie vor allem?',['Nominativ und Genitiv','Nominativ und Akkusativ','Genitiv und Dativ','Dativ und Ablativ','Akkusativ und Ablativ'],0,'Nominativ (wer? was?) und Genitiv (wessen?). Andere Kasus lernt man als Redewendungen.','Nominativ و Genitiv بس.'),
('„oculi“ kann sein …',['Gen. Sg. oder Nom. Pl.','nur Nom. Pl.','nur Gen. Sg.','Gen. Pl.','Nom. Sg.'],0,'o-Deklination m.: Gen. Sg. und Nom. Pl. enden beide auf -i.','-i ممكن تبقى Gen. Sg. أو Nom. Pl.'),
('„costae“ kann sein …',['Gen. Sg. oder Nom. Pl.','nur Gen. Pl.','nur Nom. Sg.','Nom. Sg. oder Gen. Sg.','Gen. Pl. oder Nom. Pl.'],0,'a-Deklination: -ae = Gen. Sg. oder Nom. Pl.','-ae ممكن تبقى Gen. Sg. أو Nom. Pl.'),
('Wie findest du den Wortstamm eines lateinischen Substantivs?',['Vom Gen. Sg. die Endung abstreichen','Vom Nom. Sg. den ersten Buchstaben streichen','Vom Nom. Pl. die Endung abstreichen','Der Stamm ist immer der Nom. Sg.','Vom Gen. Pl. -rum abstreichen'],0,'Gen. Sg. minus Endung: cost-ae → cost-.','خد الـ Gen. Sg. وشيل آخره.'),
('Auf welche Endung enden Neutra im Nominativ Plural?',['immer auf -a','auf -i','auf -ae','auf -orum','auf -us'],0,'Neutra enden im Nom. Pl. immer auf -a, egal welche Deklination.','أي محايد جمعه بيخلص بـ -a.'),
('Nach welcher Form sind die Deklinationen benannt?',['nach dem Stammauslaut im Gen. Pl.','nach dem Nom. Sg.','nach dem Genus','nach dem Gen. Sg.','nach dem Nom. Pl.'],0,'z. B. cost-a-rum → a-Deklination, ocul-o-rum → o-Deklination.','اسمها جاي من الحرف اللي قبل -rum في الـ Gen. Pl.'),
('„ligamenta“ ist …',['Nom. Pl. von ligamentum (n.)','Nom. Sg., feminin','Gen. Sg. von ligamentum','Gen. Pl. von ligamentum','Nom. Sg. der a-Deklination'],0,'ligamentum, i n. → Nom. Pl. ligamenta.','فخ: شكلها مؤنث، بس هي جمع محايد.'),
('Was bedeutet „Valva aortae“?',['die Aortenklappe','die Aorten (Plural)','die Klappen der Aorten','die Aorta der Klappe','die Hauptschlagader'],0,'Valva (Nom.) + aortae (Gen.) = die Klappe der Aorta = Aortenklappe.','صمام الأورطي.'),
('Was bedeutet „Ligamentum colli costae“?',['das Band des Rippenhalses','der Hals des Rippenbandes','die Rippe des Halsbandes','die Bänder der Rippenhälse','das Halsband'],0,'Ligamentum (Nom.) + colli (Gen.) + costae (Gen.) = Band des Halses der Rippe.','رباط رقبة الضلع.'),
('Wie heißt „der Boden der Gebärmutter“?',['fundus uteri','uterus fundi','fundus uterorum','fundi uterus','fundus uterus'],0,'Bezugswort fundus (Nom.) + uteri (Gen. Sg. von uterus, i m.).','الأساسي الأول (fundus) وبعده Genitiv (uteri).'),
('Wie heißt „die Muskeln des Rückens“?',['musculi dorsi','musculus dorsi','musculorum dorsum','musculi dorsorum','dorsi musculi'],0,'musculi (Nom. Pl. m.) + dorsi (Gen. Sg. von dorsum, i n.).','musculi جمع، dorsi = بتاع الضهر.'),
('Wie heißt „die Äste der Arterien“?',['rami arteriarum','ramus arteriae','rami arteriae','ramorum arteriae','rami arteriorum'],0,'rami (Nom. Pl.) + arteriarum (Gen. Pl. a-Dekl.).','arteria مؤنث ← Gen. Pl. ‎-arum.'.replace('‎','')),
('Wie heißt „die Spitze“ … nein: „der Hals der Rippe“?',['collum costae','costa colli','collum costarum','colli costae','collum costa'],0,'collum (Nom.) + costae (Gen. Sg.).','collum الأول وبعده costae.'),
('Wo steht das Genitivattribut in der Regel?',['hinter seinem Bezugswort','vor seinem Bezugswort','am Anfang des Terminus','es gibt keine feste Regel','immer am Ende des Satzes'],0,'z. B. Valva aortae – das Attribut aortae steht hinter Valva.','الـ Genitiv بييجي بعد الكلمة الأساسية.'),
]
for q,o,a,e,ea in G2: add(q.replace(' „die Spitze“ … nein:',''),o,a,e,ea)
D={"stunden":[{"n":1,"sym":"Dk","name":"a- und o-Deklination","sub":"Nominativ, Genitiv, Genitivattribut · 88 Vokabeln"}],"fragen":Q,"x":[]}
open('/home/claude/chemie-trainer/termi/data.js','w').write('window.TERMI='+json.dumps(D,ensure_ascii=False)+';')
print(len(Q))
