import os,io,base64,pathlib,re
exec(''.join(open('/home/claude/medizin/termi/build_l1.py').readlines()[:26]))
from PIL import Image
LT='A-Za-zÄÖÜäöüß0-9₀-₉'
_r=re.compile(rf"-?[{LT}][{LT}.\-]*(?: ?[.,]? ?-?[{LT}][{LT}.\-]*)*")
def img(n):
    im=Image.open(f'/tmp/L/ps1/{n}.jpg').convert('RGB'); W,H=im.size; im=im.crop((0,0,W,int(H*0.93))); im.thumbnail((1000,1000))
    b=io.BytesIO(); im.save(b,'JPEG',quality=80); return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">'
def fig(*items):
    cells=''.join(f'<div class="sc">{img(n)}<div class="cde">👉 {de} <span style="color:#9aa6d6">(Folie {n[1:]}{" · Orga" if n[0]=="a" else ""})</span></div><div class="car" dir="rtl">{_w(ar)}</div></div>' for n,de,ar in items)
    return f'<figure class="slide {"one" if len(items)==1 else "two"}">{cells}</figure>'
body=f'''
<section class="part bi">
<div class="head pre"><div class="el"><small>Vorwissen</small><b>1</b></div><div><span class="lang">DEUTSCH · ORIENTIERUNG</span><h1>Was du über die Klausur wissen musst</h1></div></div>
<div class="vor"><ul style="margin:0">
<li>Klausur Med. Psychologie & Soziologie: <b>2.2.2027</b>, 20 MC-Fragen.</li>
<li>Die Fragen basieren auf dem <b>Gegenstandskatalog (GK)</b> bzw. einem Kurzlehrbuch, Schwerpunkt <b>Kapitel 1 „Entstehung und Verlauf von Krankheiten“</b>.</li>
<li>Sie ähneln den <b>Physikum-(M1-)Fragen</b> zu diesen Themen.</li>
<li>Details aus der Vorlesung, die nicht im Lehrbuch/GK stehen, sind <b>nicht</b> klausurrelevant. Die Folien dienen zur Eingrenzung der Themen.</li>
<li>Altklausuren helfen nur bedingt („Jein“): Themen ändern sich etwas, viele alte Fragen sind aber „typisch“.</li></ul></div>
{fig(('a21','Die Klausur orientiert sich am GK, Schwerpunkt Kapitel 1.','<b>الهدف:</b> تعرف الأسئلة جاية منين.<br><b>لازم تعرف:</b> الأسئلة من الـ <b>GK</b> وكتاب صغير، مش من السلايدات بالتفصيل، وشبه أسئلة الـ Physikum.'),('a24','FAQ: Folien nicht als Hauptquelle, Altklausuren nur bedingt.','<b>الهدف:</b> إزاي تذاكر المادة دي صح.<br><b>لازم تعرف:</b> السلايدات تحددلك الموضوع بس. ذاكر من الكتاب الصغير، وحل أسئلة MC.'))}
{A('دي مادة «سهلة لو ذاكرتها صح». الامتحان ٢٠ سؤال MC، وشبه أسئلة الـ Physikum (M1). ركّز على <b>المفاهيم والتعريفات والتجارب المشهورة</b>، مش على كل رقم في السلايد. كل محاضرة فيها كام فكرة أساسية، وهي دي اللي بتتسأل.')}

<div class="head" style="break-before:page;page-break-before:always"><div class="el"><small>VL 1</small><b>Ps</b></div><div><span class="lang">DEUTSCH</span><h1>Das biopsychosoziale Modell am Beispiel des Placebo-Effekts</h1><p>Prof. Dr. Sigrid Elsenbruch · Einführungsvorlesung · 20.10.2026</p></div></div>

<h2>1.1 Das Fach und das biopsychosoziale Modell</h2>
<p>Medizinische Psychologie und Soziologie ist ein <b>interdisziplinäres</b> Grundlagenfach (seit 1970 Pflicht, Prüfung im Physikum). Es zeigt, wie <b>psychosoziale Faktoren</b> alle Bereiche der Medizin beeinflussen: Entstehung und Verlauf von Krankheiten, Behandlung und Arzt-Patienten-Beziehung.</p>
<p>Das <b>biopsychosoziale Modell</b> (Engel, 1977) sagt: Krankheit und Gesundheit entstehen aus dem Zusammenspiel von</p>
<table class="t"><tr><th>Ebene</th><th>Beispiele</th></tr>
<tr><td><b>Bio</b></td><td>Körper, Gene, Gewebe, Nerven, Hormone</td></tr>
<tr><td><b>Psycho</b></td><td>Gedanken, Gefühle, Erwartungen, Verhalten</td></tr>
<tr><td><b>Sozial</b></td><td>Familie, Arzt-Patient-Beziehung, Kultur, Behandlungskontext</td></tr></table>
{fig(('a16','Die biopsychosoziale Perspektive: Körper, Gedanken, Gefühle und Verhalten hängen zusammen.','<b>الهدف:</b> الفكرة اللي المادة كلها مبنية عليها.<br><b>لازم تعرف:</b> المرض مش «جسم» بس. الجسم والنفس والمجتمع كلهم بيأثروا على بعض.'))}
{A('الـ <b>biopsychosoziales Modell</b> عكس النموذج «البيولوجي بس» (biomedizinisch). الفكرة إن أي مرض، وخصوصًا الألم، ليه ٣ أبعاد:<br>• <b>Bio</b> = الجسم (أنسجة، أعصاب).<br>• <b>Psycho</b> = إنت بتفكر وتحس إزاي (خوف، توقع).<br>• <b>Sozial</b> = اللي حواليك (الدكتور، العيلة، المكان).<br>📌 صاحب النموذج: <b>Engel (1977)</b>. ودي معلومة من الكتاب وبتتسأل كتير.')}

<h2>1.2 Schmerz – ein biopsychosoziales Phänomen</h2>
<div class="box merke"><b class="tt">Definition Schmerz (IASP)</b>Schmerz ist ein <b>unangenehmes Sinnes- und Gefühlserlebnis</b>, das mit einer <b>tatsächlichen oder potenziellen Gewebeschädigung</b> einhergeht oder einer solchen ähnelt.</div>
<p>Schmerz ist also nicht nur ein Signal aus dem Gewebe, sondern immer auch ein <b>Gefühl</b>. Beispiele für Bauch-/Unterleibsschmerzen: Reizdarmsyndrom, funktionelle Dyspepsie, Reizblase, Endometriose, Morbus Crohn, Colitis ulcerosa.</p>
{fig(('b4','Definition von Schmerz: Sinnes- UND Gefühlserlebnis.','<b>الهدف:</b> التعريف الرسمي للألم.<br><b>لازم تعرف:</b> الألم «إحساس + شعور»، وممكن يحصل من غير أي ضرر حقيقي في النسيج (potenziell / ähnelt).'))}
{A('⚠️ النقطة اللي بتتسأل: الألم <b>مش لازم</b> يكون فيه جرح أو ضرر حقيقي. التعريف بيقول «tatsächlich <b>oder potenziell</b>» أو «einer solchen <b>ähnelt</b>». وكمان الألم مش إحساس بس، ده <b>Gefühlserlebnis</b> كمان، يعني فيه جزء نفسي.')}

<h2>1.3 Die Macht des Behandlungskontexts</h2>
<p><b>Ulrich (Science, 1984):</b> Patienten nach einer Operation, deren Zimmerfenster auf einen <b>Park</b> zeigte, brauchten <b>weniger starke Schmerzmittel</b> und lagen <b>kürzer</b> im Krankenhaus als Patienten mit Blick auf eine <b>Wand</b>.</p>
<p><b>Beecher (1946):</b> Schwer verwundete Soldaten verlangten seltener Schmerzmittel als Zivilpatienten mit ähnlichen Verletzungen – die <b>Bedeutung</b> der Verletzung (Überleben, Heimkehr) beeinflusst den Schmerz.</p>
{fig(('b9','Ulrich 1984: Blick auf einen Park → weniger Schmerzmittel, kürzerer Krankenhausaufenthalt.','<b>الهدف:</b> يوريك إن المكان نفسه بيأثر على العلاج.<br><b>لازم تعرف:</b> المرضى اللي شباكهم على جنينة خدوا مسكنات أقل وخرجوا بدري. ده تأثير الـ <b>Kontext</b>، من غير أي دوا.'))}
{A('الـ <b>Kontext</b> (المكان، والكلام، وشكل العلاج، والدكتور) جزء من العلاج نفسه.<br>• تجربة <b>Ulrich</b>: الشباك اللي على جنينة قلّل المسكنات.<br>• تجربة <b>Beecher</b>: الجنود الجرحى طلبوا مسكنات أقل، لأن الجرح بالنسبالهم معناه «نجيت».<br>يعني <b>المعنى والتوقع</b> بيغيّروا الألم.')}

<h2>1.4 Placebo und Nocebo</h2>
<table class="t"><tr><th></th><th>Placebo-Effekt</th><th>Nocebo-Effekt</th></tr>
<tr><td><b>Was?</b></td><td>positive Wirkung durch <b>positive Erwartung</b> / Kontext</td><td>negative Wirkung (z. B. mehr Schmerz, Nebenwirkungen) durch <b>negative Erwartung</b></td></tr>
<tr><td><b>Beispiel</b></td><td>Placebo-Analgesie: Schmerz sinkt nach „Schmerzmittel“ (Kochsalz)</td><td>Nocebo-Hyperalgesie: Schmerz steigt nach „schmerzverstärkendem Mittel“</td></tr>
<tr><td><b>Folgen</b></td><td>Verbesserung, bessere Adhärenz</td><td>Verschlechterung, Nebenwirkungen, mangelnde Adhärenz, psychische Belastung</td></tr></table>
<p>Placebo- und Noceboeffekte entstehen über zwei Wege: <b>Erwartung</b> (durch Information/Kommunikation) und <b>Lernen</b> (Vorerfahrung, klassische Konditionierung). Sie haben <b>neurobiologische Korrelate</b> (z. B. veränderte Aktivität in Insula und somatosensorischem Kortex; bei Placebo-Analgesie beteiligt: endogene Opioide).</p>
{fig(('b14','Placebo-Analgesie (grün) und Nocebo-Hyperalgesie (rot) – sichtbar auch im Gehirn (Insula).','<b>الهدف:</b> إثبات إن الـ Placebo و Nocebo حقيقيين، مش «تخيل».<br><b>لازم تعرف:</b> نفس المحلول الملحي: لما قالوا «مسكن» الألم قل، ولما قالوا «بيزوّد الألم» الألم زاد. وده باين في المخ (Insula).'))}
{A('• <b>Placebo</b> = «هيرضيني» باللاتيني: توقّع حلو بيعمل تحسّن.<br>• <b>Nocebo</b> = «هيأذيني»: توقّع وحش بيعمل ألم أكتر أو أعراض جانبية.<br>والاتنين بييجوا من طريقين:<br>١) <b>Erwartung</b>: الكلام والمعلومة اللي الدكتور قالها.<br>٢) <b>Lernen / Konditionierung</b>: تجربة قبل كده، زي إن الحباية دي نفعتك المرة اللي فاتت.<br>⚠️ الـ Placebo ليه أساس بيولوجي حقيقي (مواد أفيونية داخلية في المخ)، ومش «وهم».')}

<h2>1.5 Placebo-Response in Studien</h2>
<p>In klinischen Studien ist die <b>Placebogruppe</b> Standard. Die Verbesserung in der Placebogruppe ist aber <b>nicht nur</b> echter Placeboeffekt:</p>
<ul><li><b>Spontanremission</b> (natürlicher Verlauf – die Krankheit bessert sich von selbst)</li>
<li><b>Regression zur Mitte</b> (extreme Werte bei der ersten Messung liegen später näher am Durchschnitt)</li>
<li><b>Ko-Interventionen</b> (andere Behandlungen nebenher)</li>
<li>der eigentliche <b>Placebo-Response</b> (Erwartung, Kontext)</li>
<li>Nebenwirkungen in der Placebogruppe = <b>Nocebo-Response</b></li></ul>
{fig(('b13','Was steckt in der Verbesserung der Placebogruppe? Nicht nur der Placeboeffekt.','<b>الهدف:</b> تفرق بين «التحسن في مجموعة البلاسيبو» و«تأثير البلاسيبو» نفسه.<br><b>لازم تعرف:</b> فيه ٣ حاجات تانية: <b>Spontanremission</b> و <b>Regression zur Mitte</b> و <b>Ko-Intervention</b>.'))}
{A('ده سؤال M1 كلاسيكي: «المرضى اللي خدوا Placebo اتحسنوا. إيه الأسباب غير الـ Placebo؟»<br>• <b>Spontanremission</b>: المرض خف لوحده.<br>• <b>Regression zur Mitte</b>: المريض بيروح للدكتور وهو في أسوأ حالاته، فالمرة الجاية غالبًا هيبقى أحسن «إحصائيًا».<br>• <b>Ko-Intervention</b>: كان بياخد حاجة تانية جنبه.<br>والأعراض الجانبية اللي بتحصل في مجموعة البلاسيبو اسمها <b>Nocebo</b>.')}

<h2>1.6 Die Macht der Kommunikation – offene vs. verdeckte Gabe</h2>
<p><b>Offene Gabe:</b> Der Patient sieht, dass ein Arzt das Medikament gibt und weiß davon. <b>Verdeckte Gabe:</b> Ein Computer/Pumpe gibt das Medikament, ohne dass der Patient es merkt. Ergebnis (Benedetti; Enck et al. 2013): Bei offener Gabe wirken Schmerzmittel (Metamizol, Tramadol, Buprenorphin) <b>deutlich stärker</b>. Die Differenz ist der <b>Erwartungseffekt</b> (Placebo-Anteil) – er steckt in jeder normalen Behandlung.</p>
{fig(('b17','Offene Gabe durch den Arzt vs. verdeckte Gabe durch eine Pumpe.','<b>الهدف:</b> شكل تجربة Open-Hidden.<br><b>لازم تعرف:</b> نفس الدوا ونفس الجرعة، الفرق الوحيد إن المريض <b>عارف</b> ولا لأ.'),('b20','Offen wirkt stärker: Erwartungseffekt + pharmakologischer Effekt.','<b>الهدف:</b> النتيجة.<br><b>لازم تعرف:</b> الدوا لما بيتدّي قدام المريض بيشتغل أحسن. الفرق ده هو الـ <b>Erwartungs-/Placebo-Effekt</b>.'))}
<p><b>Bingel et al. (2011), Remifentanil:</b> Bei gleicher Opioid-Infusion war der Schmerz mit <b>positiver Erwartung</b> am geringsten, mit <b>negativer Erwartung</b> wieder so hoch wie ohne Medikament – die Erwartung kann die Wirkung eines starken Opioids aufheben.</p>
{fig(('b22','Remifentanil: positive Erwartung verstärkt, negative Erwartung hebt die Wirkung auf.','<b>الهدف:</b> يوريك قد إيه التوقع قوي، حتى مع أفيون قوي.<br><b>لازم تعرف:</b> لما المريض توقّع إن الدوا وقف، الألم رجع زي الأول مع إن الدوا لسه شغال. ده Nocebo.'))}
{A('تجربة <b>Open–Hidden</b> أهم تجربة في المحاضرة:<br>• <b>offen</b> (الدكتور بيدّي الدوا والمريض عارف) ← الدوا بيشتغل أحسن.<br>• <b>verdeckt</b> (ماكينة بتدّي الدوا من غير ما يعرف) ← الدوا بيشتغل أقل.<br>الفرق بينهم = <b>تأثير التوقع</b>. يعني أي دوا إنت بتاخده جزء من مفعوله جاي من إنك <b>عارف إنك بتاخده</b>.<br>وفي تجربة <b>Remifentanil</b>: التوقع الوحش لغى مفعول أفيون قوي!')}

<h2>1.7 Placeboeffekte nutzen – Noceboeffekte vermeiden</h2>
<table class="t"><tr><th>Strategie</th><th>Beleg</th></tr>
<tr><td><b>Positive (realistische) Formulierungen</b></td><td>Lokalanästhesie: „Damit es angenehm wird, betäuben wir den Bereich“ statt „Stich und Brennen wie eine Biene – das Schlimmste“ → weniger Schmerz</td></tr>
<tr><td><b>Empathie und Zuwendung</b></td><td>Kaptchuk 2008 (Reizdarm): Schein-Akupunktur <b>mit</b> Zuwendung wirkte am besten → Zuwendung als „Wirkverstärker“</td></tr>
<tr><td><b>Wertschätzung der Therapie</b></td><td>Waber 2008: „teures“ Placebo (2,50 $) wirkte besser als „billiges“ (0,10 $); Originalmarke besser als Generikum</td></tr>
<tr><td><b>Offene Medikamentengabe</b>, Gestaltung des Behandlungssettings</td><td>siehe 1.3 und 1.6</td></tr></table>
{fig(('b25','Positive Formulierung bei der Aufklärung → weniger Schmerz bei der Lokalanästhesie.','<b>الهدف:</b> الكلمة بتفرق.<br><b>لازم تعرف:</b> لما الدكتور قال «عشان تبقى مرتاح هنخدّر المكان» بدل «هتحس بلسعة زي النحلة»، الألم كان أقل.'),('b27','Kaptchuk 2008: Zuwendung und einfühlsame Kommunikation als „Wirkverstärker“.','<b>الهدف:</b> تأثير الاهتمام بالمريض.<br><b>لازم تعرف:</b> نفس العلاج الوهمي، بس مع اهتمام ودفء من الدكتور، النتيجة بقت أحسن بكتير.'))}
{fig(('b28','Waber 2008: Das teure Placebo wirkt besser als das billige.','<b>الهدف:</b> السعر بيغيّر المفعول.<br><b>لازم تعرف:</b> الحباية «الغالية» (وهي Placebo) مسكّنة أكتر من «الرخيصة» (برضه Placebo). ده اسمه Wertschätzung.'),('b31','Unbeabsichtigte Nocebo-Induktion durch Worte im Gespräch.','<b>الهدف:</b> جمل لازم الدكتور يتجنبها.<br><b>لازم تعرف:</b> «Ihre Wirbelsäule ist ein Trümmerfeld» و«Sie sind ein Risikopatient» و«Probieren wir mal…» كلها بتعمل Nocebo.'))}
<div class="box falle"><b class="tt">Nocebo-Fallen im Gespräch</b>„Jetzt schläfern wir Sie ein, gleich ist alles vorbei.“ · „Ihre Wirbelsäule ist ein Trümmerfeld.“ · „Sie sind ein Risikopatient.“ · „Probieren wir mal dieses Medikament.“ · doppeldeutige Worte/Fachjargon („Das wirkt todsicher“, „Dann machen wir Sie jetzt fertig“).</div>
{A('٣ حاجات بتقوّي الـ Placebo وتحطّها في دماغك كقايمة:<br>١) <b>كلام إيجابي بس واقعي</b> (مش كدب).<br>٢) <b>Empathie و Zuwendung</b>: اهتمام ودفء (Kaptchuk).<br>٣) <b>Wertschätzung</b>: إن المريض يحس إن العلاج ده قيّم (Waber: الغالي أحسن من الرخيص).<br>وعشان تتجنب الـ Nocebo: متخوّفش المريض، ومتقولش كلام بمعنيين، ومتقولش «نجرّب كده».')}

<h2>1.8 Zusammenfassung</h2>
<ul><li>Placebo- und Noceboeffekte entstehen im <b>psychosozialen Therapiekontext</b>, werden durch <b>Erwartungen und Emotionen</b> vermittelt und haben <b>neurobiologische Korrelate</b>.</li>
<li>Psychosoziale Faktoren beeinflussen nicht nur die <b>Symptome</b>, sondern auch die <b>Wirkung</b> und Nebenwirkungen von Behandlungen.</li>
<li>Ärztliche Kommunikation ist ein Teil der Therapie.</li></ul>
<div class="box alt"><b class="tt">★ Typische MC-Fragen (Physikum-Stil)</b>
<ul style="margin:0"><li>Was erklärt die Besserung in der Placebogruppe <b>außer</b> dem Placeboeffekt? → Spontanremission, Regression zur Mitte, Ko-Interventionen</li>
<li>Nebenwirkungen unter Placebo heißen … → <b>Nocebo</b>-Effekt</li>
<li>Offene vs. verdeckte Gabe: Wann wirkt ein Analgetikum stärker? → <b>offen</b></li>
<li>Welche zwei Mechanismen erzeugen Placeboeffekte? → <b>Erwartung</b> (Instruktion) und <b>Lernen</b> (Konditionierung)</li>
<li>Wer formulierte das biopsychosoziale Modell? → <b>George L. Engel</b> (1977)</li>
<li>Schmerz nach IASP setzt eine tatsächliche Gewebeschädigung voraus? → <b>nein</b> (auch potenziell)</li></ul></div>
<p class="sol">Hinweis: Engel (1977), Konditionierung und endogene Opioide sind Lehrbuch-/GK-Wissen, das zu den Folien passt (nicht wörtlich auf den Folien).</p>
</section>
<section class="part bi" style="page-break-before:always">
<div class="ziel" style="direction:rtl;text-align:right;font-family:Amiri,serif;font-size:13.5pt;line-height:1.95;color:#f6e7bd;background:#231f1a;border:2px solid #f2b544;border-radius:4mm;padding:6mm 7mm">
<h3 style="font-family:Amiri,serif;color:#f2b544;font-size:17pt;margin:0 0 2mm">🎯 الخلاصة في ٦ سطور</h3>
<ol>
<li>المرض = <b>Bio + Psycho + Sozial</b> (Engel 1977).</li>
<li>الألم = <b>إحساس + شعور</b>، ومش لازم يكون فيه ضرر حقيقي.</li>
<li><b>Placebo</b> = توقع حلو بيعمل تحسن، و<b>Nocebo</b> = توقع وحش بيعمل ألم أو أعراض جانبية. وبييجوا من <b>التوقع</b> و<b>التعلّم</b>.</li>
<li>تحسّن مجموعة البلاسيبو = Placebo + <b>Spontanremission</b> + <b>Regression zur Mitte</b> + <b>Ko-Intervention</b>.</li>
<li>الدوا <b>offen</b> أقوى من <b>verdeckt</b>، والفرق بينهم هو تأثير التوقع.</li>
<li>زوّد الـ Placebo بـ: كلام إيجابي واقعي + Empathie + Wertschätzung. وابعد عن كلام التخويف.</li>
</ol></div></section>'''
cover=f'''<section class="dua"><div class="dbox">
<div class="ay">﴿ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي ۝ وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي ۝ يَفْقَهُوا قَوْلِي ﴾</div><div class="src">[طه: ٢٥–٢٨]</div>
<div class="ay">﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾</div><div class="src">[طه: ١١٤]</div>
<div class="hd">قال رسول الله ﷺ: «مَن سَلَكَ طريقًا يَلتَمِسُ فيه عِلْمًا، سَهَّلَ اللهُ له به طريقًا إلى الجنة»</div><div class="src">رواه مسلم</div>
<div class="mot">أول محاضرة سايكو… وأسهل بداية. يلا بسم الله 💪</div>
<div class="ttl">Med. Psychologie · VL 1 · Biopsychosoziales Modell & Placebo<br><small>Lernskript Deutsch + بالعربي</small></div></div></section>'''
out='/home/claude/chemie-trainer/pdf/psycho'; os.makedirs(out,exist_ok=True)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Psychologie VL 1 (DE + AR)</title><style>{css}{dark}</style></head><body>{cover}{body}</body></html>'
tmp=pathlib.Path('/tmp/ps1.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(700)
    pg.pdf(path=out+'/v1_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template='<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Med. Psychologie · VL 1 – Biopsychosoziales Modell & Placebo · Deutsch + بالعربي</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
