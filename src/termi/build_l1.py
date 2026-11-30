import json,re,pathlib,os
exec(open('/home/claude/medizin/termi/ar_l1.py').read())
V=json.load(open('/home/claude/medizin/termi/v1.json'))
css=open('/home/claude/chemie/pdf/parts/base.css').read()
bc=open('/home/claude/medizin/chem_bi/buildchem.py').read()
dark=re.search(r"dark='''(.*?)'''",bc,re.S).group(1)
dark+='''
bdi.L{direction:ltr;unicode-bidi:isolate;font-family:Inter,sans-serif;font-size:10pt}
.la{font-style:italic;color:#ffe08a}.end{color:#f2b544;font-weight:700}
table.t.v td{padding:1.1mm 2mm;font-size:9.2pt}table.t.v td.a{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:11pt;color:#f6e7bd}
table.t.v{break-inside:auto}table.t.v tr{break-inside:avoid}
.grp{font:700 10pt Inter;color:#0f1633;background:#f2b544;border-radius:99px;display:inline-block;padding:.8mm 3.5mm;margin:4mm 0 1mm}
.ex li{margin-bottom:1.2mm}.sol{font-size:9.4pt;color:#9aa6d6}
'''
LT="A-Za-zÄÖÜäöüß0-9"
_r=re.compile(rf"-?[{LT}][{LT}.\-]*(?: ?[.,]? ?-?[{LT}][{LT}.\-]*)*")
def _w(t):
    parts=re.split(r'(<[^>]+>)',t); out=[]; inf=0
    for p in parts:
        if p.startswith('<'):
            if 'class="f"' in p: inf=1
            elif p=='</span>' and inf: inf=0
            out.append(p)
        else: out.append(p if inf else _r.sub(lambda m:f'<bdi class="L">{m.group(0)}</bdi>',p))
    return ''.join(out)
A=lambda s:f'<div class="arn" dir="rtl"><span class="ari">بالعربي</span>{_w(s)}</div>'
L=lambda s:f'<span class="f">{s}</span>'
def stem(w,g): return w[:-1] if g=='ae' else w[:-2]
def end(w,g):
    s=stem(w,g); e=w[len(s):]; return f'{s}<span class="end">{e}</span>'
def vt(rows):
    return '<table class="t v"><tr><th>Latein</th><th>Deutsch</th><th style="text-align:right">بالعربي</th></tr>'+''.join(
      f'<tr><td><b class="la">{w}</b>, {g} {s}.</td><td>{de}</td><td class="a">{AR_V[w]}</td></tr>' for w,g,s,de in rows)+'</table>'

body=f'''
<section class="part bi">
<div class="head pre"><div class="el"><small>Vorwissen</small><b>1</b></div><div><span class="lang">DEUTSCH · VORWISSEN</span><h1>Das brauchst du für Lektion 1</h1></div></div>
<div class="vor"><ul style="margin:0">
<li><b>Nominativ</b> fragt: <i>wer? was?</i> – <b>Genitiv</b> fragt: <i>wessen?</i> (das Auge → des Auges)</li>
<li><b>Singular</b> = Einzahl, <b>Plural</b> = Mehrzahl</li>
<li>Deutsche Artikel: der (maskulin), die (feminin), das (neutrum)</li>
</ul></div>
{A('محتاج تعرف حاجتين بس: <b>Nominativ</b> = الكلمة في حالتها العادية (مين؟ إيه؟)، و<b>Genitiv</b> = الإضافة/الملكية (بتاع مين؟). يعني «العين» Nominativ، و«بتاع العين» Genitiv.')}

<div class="head" style="margin-top:8mm"><div class="el"><small>Lektion 1</small><b>Te</b></div><div><span class="lang">DEUTSCH</span><h1>a- und o-Deklination · Genitivattribut</h1><p>Wie lateinische Substantive ihre Endung verändern – und wie daraus Fachbegriffe werden.</p></div></div>

<h2>1.1 Kasus, Numerus, Genus</h2>
<p>Wie im Deutschen unterscheidet man bei lateinischen Substantiven <b>Fall (Kasus)</b>, <b>Zahl (Numerus)</b> und <b>Geschlecht (Genus)</b>.</p>
<table class="t"><tr><th></th><th>Begriff</th><th>Was ist wichtig?</th></tr>
<tr><td><b>Kasus</b></td><td>Nominativ (wer? was?) · Genitiv (wessen?)</td><td>Nur diese zwei musst du lernen.</td></tr>
<tr><td><b>Numerus</b></td><td>Singular (Sg.) · Plural (Pl.)</td><td>Einzahl und Mehrzahl</td></tr>
<tr><td><b>Genus</b></td><td>masculinum (m.) · femininum (f.) · neutrum (n.)</td><td>männlich · weiblich · sächlich</td></tr></table>
<p>Andere Kasus (Dativ <i>wem?</i>, Akkusativ <i>wen?</i>, Ablativ <i>womit? wodurch?</i>) kommen in der Fachsprache nur selten vor. Beispiel aus der Frakturlehre: <b class="la">Dislocatio ad longitudinem cum contractione</b> = Verschiebung der Bruchenden in Längsrichtung mit Verkürzung. „ad“ verlangt den Akkusativ (<i>longitudinem</i>), „cum“ den Ablativ (<i>contractione</i>). Solche Ausdrücke lernt man einfach als <b>Redewendungen</b>.</p>
{A('اللاتيني فيه حالات كتير، بس إنت في المادة دي محتاج <b>اتنين بس</b>: Nominativ و Genitiv. أي حالة تانية (زي Dislocatio ad longitudinem cum contractione) احفظها جملة جاهزة زي ما هي، ومتدخلش في قواعدها.')}

<h2>1.2 Endung statt Artikel</h2>
<p>Im Deutschen zeigen <b>Artikel + Endung</b> Kasus, Numerus und Genus. Das Lateinische hat <b>keinen Artikel</b> – alles steckt in der <b>Flexionsendung</b>, die an den <b>Wortstamm</b> gehängt wird. Der Stamm trägt die Bedeutung, die Endung die grammatische Funktion.</p>
<table class="t"><tr><th></th><th>Deutsch Sg.</th><th>Latein Sg.</th><th>Deutsch Pl.</th><th>Latein Pl.</th></tr>
<tr><td><b>Nom.</b></td><td>das Auge</td><td class="la">ocul<span class="end">us</span></td><td>die Augen</td><td class="la">ocul<span class="end">i</span></td></tr>
<tr><td><b>Gen.</b></td><td>des Auges</td><td class="la">ocul<span class="end">i</span></td><td>der Augen</td><td class="la">ocul<span class="end">orum</span></td></tr></table>
<div class="box merke"><b class="tt">Vorsicht</b>
<ul style="margin:0"><li>Endungen sind nicht immer eindeutig: <b class="la">oculi</b> = Gen. Sg. <b>oder</b> Nom. Pl.</li>
<li>Das Genus stimmt nicht immer mit dem Deutschen überein: <b class="la">oculus</b> ist m., „das Auge“ ist n.</li>
<li>Man erkennt das Genus nicht immer an der Endung: <b class="la">crus</b> (Unterschenkel) endet wie oculus, ist aber <b>n.</b></li></ul>
→ Das Genus brauchst du später für Adjektive (sie müssen in Kasus, Numerus und Genus passen). <b>Lerne es von Anfang an mit!</b></div>
{A('في الألماني بنعرف الكلمة مذكر ولا مؤنث من الـ Artikel (der/die/das). اللاتيني <b>مفيهوش Artikel خالص</b>، فكل المعلومات موجودة في <b>آخر الكلمة</b> (Endung). أول الكلمة (Stamm) هو المعنى، والآخر هو القاعدة.<br>⚠️ خلي بالك: الجنس في اللاتيني مش لازم يبقى زي الألماني (oculus مذكر بس das Auge محايد). عشان كده <b>احفظ الجنس مع كل كلمة</b>، هتحتاجه في Lektion 2 لما نضيف الصفات.')}

<h2>1.3 Die fünf Deklinationen</h2>
<p>Substantive werden nach <b>fünf Schemata</b> dekliniert. Benannt sind sie nach dem Stammauslaut im <b>Gen. Pl.</b>:</p>
<table class="t"><tr><th>Deklination</th><th>Beispiel</th><th>Gen. Pl.</th></tr>
<tr><td><b>1. oder a-Deklination</b></td><td class="la">costa</td><td class="la">cost-<span class="end">a</span>-rum</td></tr>
<tr><td><b>2. oder o-Deklination</b></td><td class="la">oculus</td><td class="la">ocul-<span class="end">o</span>-rum</td></tr>
<tr><td>3. konsonantische und i-Deklination</td><td class="la">tendo · febris</td><td class="la">tendi-<span class="end">n</span>-um · febr-<span class="end">i</span>-um</td></tr>
<tr><td>4. oder u-Deklination</td><td class="la">manus</td><td class="la">man-<span class="end">u</span>-um</td></tr>
<tr><td>5. oder e-Deklination</td><td class="la">facies</td><td class="la">faci-<span class="end">e</span>-rum</td></tr></table>
<p>In Lektion 1 lernst du nur die <b>1.</b> und <b>2.</b> Deklination.</p>
{A('الـ Deklination يعني «نظام تصريف» الكلمة. فيه ٥ أنظمة، وكل واحد اسمه جاي من الحرف اللي قبل آخر الكلمة في الـ Gen. Pl. (<span class="f">cost<b>a</b>rum</span> ← a-Deklination، <span class="f">ocul<b>o</b>rum</span> ← o-Deklination). النهارده محتاج <b>الأول والتاني بس</b>.')}

<h2>1.4 Die 1. oder a-Deklination</h2>
<p>Fast alle Wörter dieser Deklination sind <b>weiblich (f.)</b>.</p>
<table class="t"><tr><th></th><th>Singular</th><th>Plural</th></tr>
<tr><td><b>Nominativ</b></td><td class="end">-a</td><td class="end">-ae</td></tr>
<tr><td><b>Genitiv</b></td><td class="end">-ae</td><td class="end">-arum</td></tr></table>
<div class="box bsp"><b class="tt">Beispiel: costa, ae f. – die Rippe</b>
<table class="t" style="margin:0"><tr><td>Nom. Sg.</td><td class="la">cost<span class="end">a</span></td><td>die Rippe</td><td>Nom. Pl.</td><td class="la">cost<span class="end">ae</span></td><td>die Rippen</td></tr>
<tr><td>Gen. Sg.</td><td class="la">cost<span class="end">ae</span></td><td>der Rippe</td><td>Gen. Pl.</td><td class="la">cost<span class="end">arum</span></td><td>der Rippen</td></tr></table></div>
<p><b>Den Stamm findest du so:</b> Vom <b>Gen. Sg.</b> die Endung abstreichen: cost-ae → Stamm <b class="la">cost-</b>. An den Stamm hängt man Flexionsendungen, aber auch Silben, die aus einem Substantiv ein Adjektiv machen (Lektion 2). Deshalb lernst du zu jeder Vokabel <b>Bedeutung, Genus und Gen. Sg.</b> – am Gen. Sg. erkennst du auch die Deklination.</p>
<p class="sol">* Genau genommen ist das der „Wortstock“ (der unveränderliche Wortteil). Im Skript heißt er vereinfacht „Stamm“.</p>
{A('الـ a-Deklination: الكلمات اللي بتخلص بـ <b>-a</b> وأغلبها <b>مؤنث</b>. احفظ الجدول الصغير ده زي جدول الضرب:<br><span class="f">-a / -ae / -ae / -arum</span><br>⚠️ الفخ: <b>-ae</b> ممكن تكون Gen. Sg. (بتاع الضلع) أو Nom. Pl. (الضلوع). بتعرف من الجملة.<br>عشان تطلع الـ Stamm: خد الـ Gen. Sg. وشيل آخره (cost-ae ← cost-).')}

<h2>1.5 So liest du die Vokabelliste</h2>
<div class="box bsp"><b class="la" style="font-size:12pt">costa, ae f.</b> &nbsp;die Rippe<br>
① Nom. Sg. (<i>costa</i>) · ② Endung Gen. Sg. (<i>ae</i> → costae) · ③ Genus (<i>f.</i>) · ④ deutsche Bedeutung.<br>
Ist der Stamm schwer zu erkennen, steht der ganze Gen. Sg. da.</div>
<p>Beispiele a-Deklination: <b class="la">aorta, ae f.</b> die Hauptschlagader · <b class="la">arteria, ae f.</b> die Schlagader · <b class="la">bucca, ae f.</b> die Backe</p>
{A('كل كلمة في الليستة مكتوبة كده: <b>الكلمة، آخر الـ Genitiv، الجنس، المعنى</b>. يعني <span class="f">costa, ae f.</span> معناها: costa، والـ Genitiv بتاعها costae، ومؤنث، ومعناها ضلع. <b>احفظ الكلمة دايمًا بالشكل الكامل ده</b> مش costa لوحدها.')}

<h2>1.6 Die 2. oder o-Deklination</h2>
<p>Fast nur <b>maskuline</b> und <b>neutrale</b> Wörter. Maskulina enden im Nom. Sg. auf <b>-us</b> (Pl. <b>-i</b>), Neutra auf <b>-um</b> (Pl. <b>-a</b>). Im Genitiv sind beide gleich.</p>
<table class="t"><tr><th></th><th>Sg. m.</th><th>Sg. n.</th><th>Pl. m.</th><th>Pl. n.</th></tr>
<tr><td><b>Nominativ</b></td><td class="end">-us</td><td class="end">-um</td><td class="end">-i</td><td class="end">-a</td></tr>
<tr><td><b>Genitiv</b></td><td class="end" colspan="2" style="text-align:center">-i</td><td class="end" colspan="2" style="text-align:center">-orum</td></tr></table>
<div class="box bsp"><b class="tt">Beispiele</b>
<table class="t" style="margin:0"><tr><th></th><th>Sg.</th><th>Pl.</th></tr>
<tr><td>Nom.</td><td><span class="la">muscul<span class="end">us</span></span> der Muskel</td><td><span class="la">muscul<span class="end">i</span></span> die Muskeln</td></tr>
<tr><td>Gen.</td><td><span class="la">muscul<span class="end">i</span></span> des Muskels</td><td><span class="la">muscul<span class="end">orum</span></span> der Muskeln</td></tr>
<tr><td>Nom.</td><td><span class="la">ligament<span class="end">um</span></span> das Band</td><td><span class="la">ligament<span class="end">a</span></span> die Bänder</td></tr>
<tr><td>Gen.</td><td><span class="la">ligament<span class="end">i</span></span> des Bandes</td><td><span class="la">ligament<span class="end">orum</span></span> der Bänder</td></tr></table></div>
<div class="box merke"><b class="tt">Merke</b>Neutra enden im Nom. Pl. <b>immer auf -a</b> – egal, zu welcher Deklination sie gehören.</div>
<p>Beispiele auf -us: <b class="la">angulus, i m.</b> der Winkel · <b class="la">anus, i m.</b> der Ring, der After<br>Beispiele auf -um: <b class="la">brachium, i n.</b> der Arm · <b class="la">cerebrum, i n.</b> das Gehirn</p>
{A('الـ o-Deklination فيها نوعين:<br>• المذكر بيخلص بـ <b>-us</b> ← الجمع <b>-i</b> (musculus ← musculi)<br>• المحايد بيخلص بـ <b>-um</b> ← الجمع <b>-a</b> (ligamentum ← ligamenta)<br>والاتنين في الـ Genitiv زي بعض: <span class="f">-i</span> مفرد و <span class="f">-orum</span> جمع.<br>⚠️ أشهر فخ في الامتحان: <b>ligamenta</b> شكلها زي كلمة مؤنثة من الـ a-Deklination، بس هي <b>جمع محايد</b>! أي محايد جمعه بيخلص بـ <b>-a</b> دايمًا.<br>⚠️ وكمان <b>-i</b> ممكن تكون Gen. Sg. أو Nom. Pl. للمذكر (musculi = بتاع العضلة أو العضلات).')}

<h2>1.7 Alle Endungen auf einen Blick</h2>
<table class="t"><tr><th></th><th>a-Dekl. f.</th><th>o-Dekl. m.</th><th>o-Dekl. n.</th></tr>
<tr><td><b>Nom. Sg.</b></td><td class="la">cost<span class="end">a</span></td><td class="la">nerv<span class="end">us</span></td><td class="la">coll<span class="end">um</span></td></tr>
<tr><td><b>Gen. Sg.</b></td><td class="la">cost<span class="end">ae</span></td><td class="la">nerv<span class="end">i</span></td><td class="la">coll<span class="end">i</span></td></tr>
<tr><td><b>Nom. Pl.</b></td><td class="la">cost<span class="end">ae</span></td><td class="la">nerv<span class="end">i</span></td><td class="la">coll<span class="end">a</span></td></tr>
<tr><td><b>Gen. Pl.</b></td><td class="la">cost<span class="end">arum</span></td><td class="la">nerv<span class="end">orum</span></td><td class="la">coll<span class="end">orum</span></td></tr></table>
{A('ده أهم جدول في الدرس كله، صوّره واحفظه. القاعدة السهلة: <b>Gen. Pl. دايمًا فيه -rum</b> (-arum للمؤنث، -orum للمذكر والمحايد).')}

<h2>1.8 Das Genitivattribut</h2>
<p>Viele Fachbegriffe werden mit einem <b>Genitivattribut</b> gebildet. Es steht in der Regel <b>hinter</b> seinem Bezugswort:</p>
<div class="box bsp"><b class="la">Valva aortae</b> – die Klappe der Aorta = die <b>Aortenklappe</b><br>
Bezugswort <b class="la">Valva</b> im Nominativ → Attribut <b class="la">aortae</b> im Genitiv.</div>
<p>Im Deutschen sieht man diese Abhängigkeit oft nicht mehr, weil man <b>zusammengesetzte Wörter (Komposita)</b> bildet („Aortenklappe“). Beide Übersetzungen sind richtig. Bei der <b>Rückübersetzung ins Lateinische</b> musst du die Abhängigkeit aber wiederherstellen, um den richtigen Kasus zu finden.</p>
<p>Ein Genitivattribut kann selbst wieder ein Genitivattribut enthalten:</p>
<div class="box bsp"><b class="la">Ligamentum colli costae</b> – das Rippenhalsband = das Band des Rippenhalses = das Band des Halses der Rippe (alle drei richtig).</div>
{A('ده أهم حتة في الدرس للامتحان. الفكرة زي «الإضافة» في العربي بالظبط: <b>الكلمة الأساسية الأول</b> (Nominativ)، وبعدها <b>اللي بتملكها</b> (Genitiv).<br>• Valva aortae = صمام <b>الأورطي</b> ← aortae في الـ Genitiv.<br>• Ligamentum colli costae = رباط <b>رقبة</b> <b>الضلع</b> ← كل كلمة بعد الأولى Genitiv.<br>🔁 <b>الترجمة العكسية</b> (من ألماني للاتيني) هي اللي بتوقّع الناس: «Aortenklappe» كلمة واحدة في الألماني. فككها الأول: Klappe <b>der</b> Aorta ← valva (Nom.) + aortae (Gen.). <b>ابدأ من آخر الكلمة الألمانية</b> (Klappe) فهي الأساسية.')}

<h2>1.9 Vokabeln Lektion 1 ({len(V)} Wörter)</h2>
<p class="sol">Lerne jede Vokabel als <b>Nom. Sg., Endung Gen. Sg., Genus</b> – z. B. „costa, ae f.“. Klausurrelevant laut Moodle-Kurs.</p>
{A('أحسن طريقة للحفظ: قسّم الكلمات على يومين (المؤنث النهارده، والمذكر والمحايد بكرة). غطّي العمود الألماني وحاول تفتكر، واللي تغلط فيه علّم عليه وارجعله بعد ساعة وبكرة. العمود العربي مساعدة بس، <b>الامتحان بالألماني</b>.')}
<div class="grp">a-Deklination · feminin (-a, ae f.) · {sum(1 for v in V if v[2]=='f')} Wörter</div>
{vt([v for v in V if v[2]=='f'])}
<div class="grp">o-Deklination · maskulin (-us, i m.) · {sum(1 for v in V if v[2]=='m')} Wörter</div>
{vt([v for v in V if v[2]=='m'])}
<div class="grp">o-Deklination · neutrum (-um, i n.) · {sum(1 for v in V if v[2]=='n')} Wörter</div>
{vt([v for v in V if v[2]=='n'])}

<h2>1.10 Selbsttest</h2>
<ol class="ex">
<li>Bilde Gen. Sg., Nom. Pl. und Gen. Pl. von <b class="la">vertebra</b>.</li>
<li>Bilde Gen. Sg., Nom. Pl. und Gen. Pl. von <b class="la">nervus</b>.</li>
<li>Bilde Nom. Pl. und Gen. Pl. von <b class="la">ostium</b>.</li>
<li>Welche zwei Formen kann <b class="la">rami</b> sein?</li>
<li>Übersetze: <b class="la">Fundus uteri</b></li>
<li>Übersetze: <b class="la">Rami arteriarum</b></li>
<li>Ins Lateinische: <b>der Hals der Rippe</b></li>
<li>Ins Lateinische: <b>die Wurzel</b> … nein – <b>der Boden der Blase</b></li>
<li>Ins Lateinische: <b>die Muskeln des Rückens</b></li>
<li>Ins Lateinische: <b>das Band des Halses der Rippe</b></li>
</ol>
<p class="sol"><b>Lösungen:</b> 1) vertebrae · vertebrae · vertebrarum – 2) nervi · nervi · nervorum – 3) ostia · ostiorum – 4) Gen. Sg. „des Astes“ oder Nom. Pl. „die Äste“ – 5) der Boden der Gebärmutter – 6) die Äste der Arterien – 7) collum costae – 8) fundus vesicae – 9) musculi dorsi – 10) ligamentum colli costae</p>
{A('حل الأسئلة دي من غير ما تبص على الحل، وبعدين قارن. لو غلطت في ٨ أو ٩: ارجع لـ 1.8 (ابدأ من الكلمة الأساسية، واللي بعدها Genitiv). وبعد كده حل <b>Übung 1.1 لحد 1.5</b> من Moodle.')}
</section>'''
body=body.replace('<li>Ins Lateinische: <b>die Wurzel</b> … nein – <b>der Boden der Blase</b></li>','<li>Ins Lateinische: <b>der Boden der Blase</b></li>')
cover=f'''<section class="dua"><div class="dbox">
<div class="ay">﴿ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي ۝ وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي ۝ يَفْقَهُوا قَوْلِي ﴾</div><div class="src">[طه: ٢٥–٢٨]</div>
<div class="ay">﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾</div><div class="src">[طه: ١١٤]</div>
<div class="hd">قال رسول الله ﷺ: «مَن سَلَكَ طريقًا يَلتَمِسُ فيه عِلْمًا، سَهَّلَ اللهُ له به طريقًا إلى الجنة»</div><div class="src">رواه مسلم</div>
<div class="mot">كل صفحة بتذاكرها النهارده خطوة لقدّام… ابدأ بسم الله، وربنا معاك 💪</div>
<div class="ttl">Terminologie · Lektion 1 · a- und o-Deklination<br><small>Lernskript Deutsch + بالعربي</small></div></div></section>'''
R='/home/claude/chemie-trainer'; os.makedirs(R+'/src/termi',exist_ok=True); os.makedirs(R+'/pdf/termi',exist_ok=True)
open(R+'/src/termi/l1_bi.html','w').write(cover+body)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Terminologie – Lektion 1 (DE + AR)</title><style>{css}{dark}</style></head><body>{cover}{body}</body></html>'
tmp=pathlib.Path('/tmp/te1_bi.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(600)
    pg.pdf(path=R+'/pdf/termi/l1_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template='<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Terminologie · Lektion 1 – a- und o-Deklination · Deutsch + بالعربي</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
