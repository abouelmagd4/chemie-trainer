import os,io,base64,pathlib,re
exec(''.join(open('/home/claude/medizin/termi/build_l1.py').readlines()[:26]))
from PIL import Image
LT='A-Za-zÄÖÜäöüß0-9₀-₉'
_r=re.compile(rf"-?[{LT}][{LT}.\-]*(?: ?[.,]? ?-?[{LT}][{LT}.\-]*)*")
dark+='''
.tr{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:12pt;line-height:1.85;color:#e9dcc0;border-right:3px solid #5b6bb0;padding:0.5mm 3mm 1mm;margin:-1mm 0 3mm;background:rgba(91,107,176,.08);border-radius:1.5mm}
.tr b{color:#f2b544}
.es{border:1.5px solid #6fd3c1;border-radius:3mm;padding:3mm 4mm;margin:4mm 0;background:rgba(111,211,193,.06);break-inside:auto}
.es .lab{display:inline-block;background:#6fd3c1;color:#0f1633;font:700 9pt Inter;border-radius:99px;padding:.6mm 3mm;margin-bottom:2mm}
.es h3{margin-top:1mm;break-after:avoid;page-break-after:avoid}
.es .lab{break-after:avoid;page-break-after:avoid}
.es table.t{break-before:avoid}
.imp{background:rgba(242,181,68,.18);border-radius:1mm;padding:0 1mm}
table.t td.a2{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:11pt;color:#e9dcc0}
'''
def T(ar): return f'<div class="tr">{_w(ar)}</div>'
def P(de,ar): return f'<p>{de}</p>'+T(ar)
def ES(title,inner):
    m=re.search(r'(</table>|</div>)',inner); k=m.end() if m else len(inner)
    return f'<div class="es"><div style="break-inside:avoid;page-break-inside:avoid"><span class="lab">📘 aus dem Lehrbuch · Endspurt PsychSoz (Thieme 2015)</span><h3>{title}</h3>{inner[:k]}</div>{inner[k:]}</div>'
def img(n):
    im=Image.open(f'/tmp/L/ps1/{n}.jpg').convert('RGB'); W,H=im.size; im=im.crop((0,0,W,int(H*0.93))); im.thumbnail((1000,1000))
    b=io.BytesIO(); im.save(b,'JPEG',quality=80); return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">'
def fig(*items):
    cells=''.join(f'<div class="sc">{img(n)}<div class="cde">👉 {de} <span style="color:#9aa6d6">(Folie {n[1:]}{" · Orga" if n[0]=="a" else ""})</span></div><div class="car" dir="rtl">{_w(ar)}</div></div>' for n,de,ar in items)
    return f'<figure class="slide {"one" if len(items)==1 else "two"}">{cells}</figure>'
def TB(rows,head):
    return '<table class="t"><tr>'+''.join(f'<th>{h}</th>' for h in head)+'<th style="text-align:right">بالعربي</th></tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r[:-1])+f'<td class="a2">{_w(r[-1])}</td></tr>' for r in rows)+'</table>'
H2=lambda de,ar:f'<h2>{de} <span style="font-family:Amiri;font-weight:400;color:#9aa6d6;font-size:12pt" dir="rtl">· {ar}</span></h2>'

body=f'''
<section class="part bi">
<div class="head pre"><div class="el"><small>Klausur</small><b>!</b></div><div><span class="lang">DEUTSCH + ARABISCH · ORIENTIERUNG</span><h1>Was du über die Klausur wissen musst</h1></div></div>
<div class="vor"><ul style="margin:0">
<li>Klausur Med. Psychologie & Soziologie: <b>2.2.2027</b>, 20 MC-Fragen.</li>
<li>Die Fragen basieren auf dem <b>Gegenstandskatalog (GK)</b> bzw. einem Kurzlehrbuch, Schwerpunkt <b>Kapitel 1 „Entstehung und Verlauf von Krankheiten“</b>, und ähneln den <b>Physikum-Fragen</b>.</li>
<li>Details, die nicht im Lehrbuch/GK stehen, sind nicht klausurrelevant. Die Folien dienen zur Eingrenzung der Themen.</li></ul></div>
{T('• امتحان علم النفس الطبي وعلم الاجتماع الطبي: يوم <b>2.2.2027</b>، وفيه ٢٠ سؤال اختيار من متعدد (MC).<br>• الأسئلة مبنية على <b>كتالوج الموضوعات (GK)</b> أو كتاب مختصر، والتركيز على <b>الفصل الأول «نشأة الأمراض ومسارها»</b>، وهي شبه أسئلة الـ <b>Physikum</b>.<br>• التفاصيل اللي مش موجودة في الكتاب أو الـ GK مش داخلة في الامتحان. والسلايدات بتحدد الموضوعات بس.')}
{fig(('a21','Die Klausur orientiert sich am GK, Schwerpunkt Kapitel 1.','<b>الهدف:</b> تعرف الأسئلة جاية منين.<br><b>لازم تعرف:</b> من الـ GK والكتاب المختصر، مش من تفاصيل السلايدات.'),('a24','FAQ: Folien nicht als Hauptquelle, Altklausuren nur bedingt.','<b>الهدف:</b> إزاي تذاكر صح.<br><b>لازم تعرف:</b> ذاكر من الكتاب (Endspurt) وحل أسئلة MC، والسلايدات للتحديد بس.'))}

<div class="head" style="break-before:page;page-break-before:always"><div class="el"><small>VL 1</small><b>Ps</b></div><div><span class="lang">DEUTSCH + ARABISCH (VOLLSTÄNDIG ÜBERSETZT)</span><h1>Das biopsychosoziale Modell am Beispiel des Placebo-Effekts</h1><p>Prof. Dr. Sigrid Elsenbruch · 20.10.2026 · <span style="color:#6fd3c1">📘 = Zusatz aus Endspurt</span></p></div></div>

{H2('1.1 Das Fach und das biopsychosoziale Modell','المادة والنموذج الحيوي النفسي الاجتماعي')}
{P('Medizinische Psychologie und Soziologie ist ein <b>interdisziplinäres</b> Grundlagenfach. Es ist seit 1970 Pflicht im Medizinstudium und wird im <b>Physikum</b> geprüft. Es zeigt, wie <b>psychosoziale Faktoren</b> alle Bereiche der Medizin beeinflussen: die Entstehung und den Verlauf von Krankheiten, die Behandlung und die Arzt-Patienten-Beziehung.',
'علم النفس الطبي وعلم الاجتماع الطبي مادة أساسية <b>متعددة التخصصات</b> (interdisziplinär). وهي مادة إجبارية في دراسة الطب من سنة ١٩٧٠، وبتتمتحن في الـ <b>Physikum</b>. المادة بتوضح إزاي <b>العوامل النفسية والاجتماعية</b> (psychosoziale Faktoren) بتأثر على كل مجالات الطب: نشأة الأمراض ومسارها، والعلاج، والعلاقة بين الدكتور والمريض.')}
{P('Das <b>biopsychosoziale Modell</b> (George L. Engel, 1977) besagt: Krankheit und Gesundheit entstehen durch das <b>Zusammenwirken</b> von biologischen, psychischen und sozialen Faktoren. Es ist ein Gegenmodell zum rein <b>biomedizinischen Modell</b>, das Krankheit nur als körperlichen Defekt sieht.',
'<b>النموذج الحيوي النفسي الاجتماعي</b> (biopsychosoziales Modell) لـ George L. Engel سنة ١٩٧٧ بيقول: المرض والصحة بيحصلوا من <b>تفاعل</b> (Zusammenwirken) العوامل البيولوجية والنفسية والاجتماعية مع بعض. وهو عكس <b>النموذج الطبي الحيوي</b> (biomedizinisches Modell) اللي بيشوف المرض مجرد عطل في الجسم.')}
{TB([['<b>Bio</b>','Körper, Gene, Gewebe, Nerven, Hormone','بيولوجي: الجسم، والجينات، والأنسجة، والأعصاب، والهرمونات'],['<b>Psycho</b>','Gedanken, Gefühle, Erwartungen, Verhalten','نفسي: الأفكار، والمشاعر، والتوقعات، والسلوك'],['<b>Sozial</b>','Familie, Arzt-Patient-Beziehung, Kultur, Behandlungskontext','اجتماعي: العيلة، وعلاقة الدكتور بالمريض، والثقافة، وظروف العلاج']],['Ebene','Beispiele'])}
{fig(('a16','Die biopsychosoziale Perspektive: Körper, Gedanken, Gefühle und Verhalten hängen zusammen.','<b>الهدف:</b> الفكرة اللي المادة كلها مبنية عليها.<br><b>لازم تعرف:</b> الجسم والأفكار والمشاعر والسلوك كلهم مرتبطين ببعض.'))}
{ES('Verhaltensmodelle und Verhaltensmedizin',
P('Es gibt keine allumfassende Theorie des menschlichen Verhaltens. Das <b>lerntheoretische Modell</b> erklärt Verhalten durch klassische und operante Konditionierung. Das <b>kognitive Modell</b> betont Gedanken und Bewertungen: Wir haben z. B. nur Angst vor Spinnen, wenn wir sie als gefährlich bewerten. Der <b>kognitiv-behaviorale Ansatz</b> verbindet beides.',
'مفيش نظرية واحدة بتفسر كل سلوك الإنسان. <b>النموذج القائم على نظرية التعلم</b> (lerntheoretisches Modell) بيفسر السلوك عن طريق الإشراط الكلاسيكي والإشراط الإجرائي (Konditionierung). و<b>النموذج المعرفي</b> (kognitives Modell) بيركز على الأفكار والتقييمات: يعني مثلًا إحنا بنخاف من العنكبوت بس لو قيّمناه إنه خطر. والـ <b>kognitiv-behavioral</b> بيجمع بين الاتنين.')+
P('Die <b>Verhaltensmedizin</b> ist ein interdisziplinärer Forschungsbereich, der Verhaltens- und medizinische Wissenschaften verbindet, um den Zusammenhang zwischen Verhalten und körperlichen Krankheiten zu verstehen.',
'<b>طب السلوك</b> (Verhaltensmedizin) مجال بحثي متعدد التخصصات، بيربط علوم السلوك بالعلوم الطبية عشان يفهم العلاقة بين السلوك والأمراض الجسدية.'))}

{H2('1.2 Schmerz – ein biopsychosoziales Phänomen','الألم: ظاهرة حيوية نفسية اجتماعية')}
<div class="box merke"><b class="tt">Definition Schmerz (IASP)</b>Schmerz ist ein <b>unangenehmes Sinnes- und Gefühlserlebnis</b>, das mit einer <b>tatsächlichen oder potenziellen Gewebeschädigung</b> einhergeht oder einer solchen ähnelt.</div>
{T('<b>تعريف الألم</b> (حسب الجمعية الدولية لدراسة الألم IASP): الألم <b>تجربة حسية وشعورية مزعجة</b> (Sinnes- und Gefühlserlebnis)، بتكون مصاحبة لـ <b>ضرر فعلي أو محتمل في الأنسجة</b> (tatsächliche oder potenzielle Gewebeschädigung)، أو بتشبهه.')}
{P('Schmerz ist also nicht nur ein Signal aus dem Gewebe, sondern immer auch ein <b>Gefühl</b>. Beispiele für Bauch- und Unterleibsschmerzen: Reizdarmsyndrom, funktionelle Dyspepsie, Reizblase, Endometriose, Morbus Crohn, Colitis ulcerosa.',
'يعني الألم مش مجرد إشارة جاية من النسيج، ده كمان دايمًا <b>شعور</b>. أمثلة على آلام البطن وأسفل البطن: متلازمة القولون العصبي (Reizdarmsyndrom)، وعسر الهضم الوظيفي (funktionelle Dyspepsie)، والمثانة العصبية (Reizblase)، وبطانة الرحم المهاجرة (Endometriose)، ومرض كرون (Morbus Crohn)، والتهاب القولون التقرحي (Colitis ulcerosa).')}
{fig(('b4','Definition von Schmerz: Sinnes- UND Gefühlserlebnis.','<b>الهدف:</b> التعريف الرسمي للألم.<br><b>لازم تعرف:</b> «إحساس + شعور»، وممكن يحصل من غير ضرر حقيقي.'))}
{ES('Die fünf Komponenten des Schmerzes',
TB([['<b>sensorisch-diskriminativ</b>','Intensität und Ort des Schmerzes; Leitung über Aδ-Fasern (schnell, Oberflächenschmerz) und C-Fasern (langsam, Tiefenschmerz) zum Gyrus postcentralis','الحسية التمييزية: شدة الألم ومكانه. بيتنقل عن طريق ألياف Aδ (سريعة، ألم سطحي) وألياف C (بطيئة، ألم عميق) لحد Gyrus postcentralis'],
['<b>kognitiv</b>','Bewertung des Schmerzes; z. B. <b>Katastrophisieren</b> („Das wird sicher wieder Migräne“)','المعرفية: تقييمك للألم. مثلًا <b>التهويل</b> (Katastrophisieren): «أكيد ده صداع نصفي تاني»'],
['<b>motivational-affektiv</b>','Gefühle wie Angst, Wut, Verzweiflung; Teufelskreis Schmerz ↔ Angst','الدافعية الوجدانية: مشاعر زي الخوف والغضب واليأس. وفيه حلقة مفرغة: الألم بيزوّد الخوف، والخوف بيزوّد الألم'],
['<b>vegetativ</b>','Aktivierung des vegetativen Nervensystems (wie eine Stressreaktion)','اللاإرادية: تنشيط الجهاز العصبي اللاإرادي (زي رد فعل الضغط النفسي)'],
['<b>motorisch</b>','Schutzreflexe, Wegdrehen, Mimik','الحركية (السلوكية): ردود فعل الحماية، والابتعاد، وتعبيرات الوش']],['Komponente','Bedeutung'])+
P('<b>Biopsychosoziales Schmerzmodell:</b> Biologische, psychische und soziale Faktoren wirken bei der Entstehung des Schmerzes zusammen. <b>Lerntheoretisches Schmerzmodell:</b> Schmerz wird durch positive Konsequenzen (<b>sekundärer Krankheitsgewinn</b>, z. B. Zuwendung, Schonung) <b>operant</b> aufrechterhalten.',
'<b>النموذج الحيوي النفسي الاجتماعي للألم:</b> العوامل البيولوجية والنفسية والاجتماعية بتشتغل مع بعض في نشأة الألم. <b>نموذج التعلم للألم:</b> الألم بيستمر بالإشراط الإجرائي (operant) بسبب نتايج إيجابية بيجيبها، واسمها <b>المكسب الثانوي من المرض</b> (sekundärer Krankheitsgewinn)، زي إن الناس تهتم بيك أو إنك ترتاح من الشغل.')+
P('Die Messung von Schmerzen heißt <b>Algesimetrie</b>: <b>subjektiv</b> (Fragebögen, Schmerzskalen) oder <b>experimentell</b> (definierte Reize, z. B. Eiswasser-Test zur <b>Schmerztoleranz</b>). Die <b>Schmerzschwelle</b> ist erreicht, wenn ein Reiz als unangenehm empfunden wird.',
'قياس الألم اسمه <b>Algesimetrie</b>، وبيبقى إما <b>ذاتي</b> (استبيانات ومقاييس للألم)، أو <b>تجريبي</b> (منبهات محددة، زي اختبار المية المتلجة عشان نقيس <b>تحمّل الألم</b> Schmerztoleranz). و<b>عتبة الألم</b> (Schmerzschwelle) هي اللحظة اللي المنبه بيبتدي يتحس فيها إنه مزعج.'))}

{H2('1.3 Die Macht des Behandlungskontexts','قوة سياق العلاج')}
{P('<b>Ulrich (Science, 1984):</b> Patienten nach einer Operation, deren Fenster auf einen <b>Park</b> zeigte, brauchten <b>weniger starke Schmerzmittel</b> und lagen <b>kürzer</b> im Krankenhaus als Patienten mit Blick auf eine <b>Wand</b>.',
'<b>تجربة Ulrich (مجلة Science سنة ١٩٨٤):</b> المرضى بعد العمليات اللي شباكهم كان بيبص على <b>جنينة</b> احتاجوا <b>مسكنات أضعف</b>، وقعدوا في المستشفى <b>مدة أقصر</b>، مقارنة بالمرضى اللي شباكهم بيبص على <b>حيطة</b>.')}
{P('<b>Beecher (1946):</b> Schwer verwundete Soldaten verlangten seltener Schmerzmittel als Zivilpatienten mit ähnlichen Verletzungen. Die <b>Bedeutung</b> der Verletzung (Überleben, Heimkehr) beeinflusst den Schmerz.',
'<b>تجربة Beecher (١٩٤٦):</b> الجنود اللي اتصابوا إصابات خطيرة طلبوا مسكنات أقل من المرضى المدنيين اللي عندهم إصابات شبهها. يعني <b>معنى</b> الإصابة بالنسبة للشخص (إنه نجي، وإنه هيرجع بيته) بيأثر على الألم.')}
{fig(('b9','Ulrich 1984: Blick auf einen Park → weniger Schmerzmittel, kürzerer Aufenthalt.','<b>الهدف:</b> المكان نفسه بيأثر على العلاج.<br><b>لازم تعرف:</b> جنينة = مسكنات أقل وخروج أبدر.'))}

{H2('1.4 Placebo und Nocebo','البلاسيبو والنوسيبو')}
{TB([['<b>Placebo-Effekt</b>','positive Wirkung durch <b>positive Erwartung</b> und Kontext; z. B. Placebo-Analgesie','تأثير إيجابي سببه <b>توقع إيجابي</b> وظروف العلاج. مثال: تسكين الألم بالبلاسيبو (Placebo-Analgesie)'],['<b>Nocebo-Effekt</b>','negative Wirkung durch <b>negative Erwartung</b>: mehr Schmerz (Nocebo-Hyperalgesie), Nebenwirkungen, schlechtere Adhärenz','تأثير سلبي سببه <b>توقع سلبي</b>: ألم أكتر (Nocebo-Hyperalgesie)، وأعراض جانبية، والمريض مش بيلتزم بالعلاج (Adhärenz)']],['Begriff','Erklärung'])}
{P('Placebo- und Noceboeffekte entstehen über zwei Mechanismen: <b>Erwartung</b> (durch Information und Kommunikation) und <b>Lernen</b> (Vorerfahrung, klassische Konditionierung). Sie haben <b>neurobiologische Korrelate</b>: Die Aktivität in schmerzverarbeitenden Arealen (z. B. <b>Insula</b>, somatosensorischer Kortex) verändert sich.',
'تأثير البلاسيبو والنوسيبو بيحصلوا عن طريق آليتين: <b>التوقع</b> (Erwartung)، اللي بييجي من المعلومات والكلام، و<b>التعلم</b> (Lernen)، اللي بييجي من التجارب اللي فاتت والإشراط الكلاسيكي. وليهم <b>أساس عصبي بيولوجي</b> (neurobiologische Korrelate): نشاط مناطق المخ اللي بتعالج الألم بيتغير، زي الـ <b>Insula</b> والقشرة الحسية الجسدية.')}
{fig(('b14','Placebo-Analgesie (grün) und Nocebo-Hyperalgesie (rot), sichtbar in der Insula.','<b>الهدف:</b> إثبات إنهم حقيقيين.<br><b>لازم تعرف:</b> نفس المحلول الملحي: «مسكن» = ألم أقل، و«بيزوّد الألم» = ألم أكتر. وده باين في المخ.'))}
{ES('Placebo als konditionierter Reiz (klassische Konditionierung)',
TB([['unkonditionierter Stimulus (UCS)','Reiz, der <b>ohne Lernen</b> eine Reaktion auslöst (z. B. echter Wirkstoff)','المنبه غير الشرطي: منبه بيعمل رد فعل <b>من غير تعلم</b> (زي المادة الفعالة الحقيقية)'],['konditionierter Stimulus (CS)','ursprünglich neutraler Reiz, der nach mehrfacher Kopplung mit dem UCS dieselbe Reaktion auslöst – <b>z. B. Placebo-Medikament</b>','المنبه الشرطي: منبه كان محايد في الأول، وبعد ما اتربط بالمنبه غير الشرطي كذا مرة بقى يعمل نفس رد الفعل. <b>مثال: حباية البلاسيبو</b>'],['konditionierte Reaktion (CR)','Reaktion auf den konditionierten Stimulus','الاستجابة الشرطية: رد الفعل اللي بيحصل على المنبه الشرطي'],['Löschung','CS ohne UCS über längere Zeit → Reaktion wird schwächer','الانطفاء: لو المنبه الشرطي جه لوحده من غير غير الشرطي مدة طويلة، رد الفعل بيضعف لحد ما يختفي']],['Begriff','Erklärung'])+
T('💡 <b>بالمصري:</b> لو خدت مسكن حقيقي كذا مرة في نفس الشكل (حباية بيضا)، جسمك «بيتعلم». ومع الوقت الحباية البيضا لوحدها (Placebo) بتسكّن. يعني البلاسيبو هنا = <b>منبه شرطي</b> (konditionierter Stimulus)، وده سؤال IMPP بيتكرر.'))}

{H2('1.5 Placebo-Response in klinischen Studien','الاستجابة للبلاسيبو في الدراسات الإكلينيكية')}
{P('In klinischen Studien ist eine <b>Placebogruppe</b> Standard. Die Verbesserung in der Placebogruppe ist aber <b>nicht nur</b> echter Placeboeffekt. Sie entsteht auch durch:',
'في الدراسات الإكلينيكية، وجود <b>مجموعة بلاسيبو</b> (Placebogruppe) شيء أساسي. بس التحسن اللي بيحصل في مجموعة البلاسيبو <b>مش بس</b> تأثير بلاسيبو حقيقي. بيحصل كمان بسبب:')}
{TB([['<b>Spontanremission</b>','Krankheit bessert sich von selbst (natürlicher Verlauf)','الشفاء التلقائي: المرض بيتحسن لوحده (المسار الطبيعي للمرض)'],['<b>Regression zur Mitte</b>','extreme Werte bei der ersten Messung liegen später näher am Durchschnitt','الانحدار نحو المتوسط: القيم المتطرفة في أول قياس بتبقى بعد كده أقرب للمتوسط'],['<b>Ko-Interventionen</b>','andere Behandlungen nebenher','علاجات تانية بياخدها المريض في نفس الوقت'],['<b>Placebo-Response</b>','der eigentliche Effekt durch Erwartung und Kontext','تأثير البلاسيبو الحقيقي، بسبب التوقع وظروف العلاج'],['<b>Nocebo-Response</b>','Nebenwirkungen in der Placebogruppe','الأعراض الجانبية اللي بتحصل في مجموعة البلاسيبو']],['Faktor','Erklärung'])}
{fig(('b13','Was steckt in der Verbesserung der Placebogruppe?','<b>الهدف:</b> تفرق بين «تحسن مجموعة البلاسيبو» و«تأثير البلاسيبو».<br><b>لازم تعرف:</b> Spontanremission، و Regression zur Mitte، و Ko-Intervention.'))}
{ES('Blindversuch, Doppelblindversuch und Versuchsfehler',
P('<b>Blindversuch:</b> Die Kontrollgruppe bekommt ein Placebo und weiß nicht, dass es ein Placebo ist. <b>Doppelblindversuch:</b> Auch der Versuchsleiter weiß nicht, wer Placebo und wer Medikament bekommt.',
'<b>التجربة العمياء</b> (Blindversuch): مجموعة المقارنة بتاخد بلاسيبو ومش عارفة إنه بلاسيبو. <b>التجربة مزدوجة التعمية</b> (Doppelblindversuch): حتى الباحث نفسه مش عارف مين خد بلاسيبو ومين خد الدوا.')+
TB([['<b>Hawthorne-Effekt</b> (Versuchspersonenfehler)','Probanden verhalten sich anders, weil sie wissen, dass sie untersucht werden → ausgleichen durch <b>Blindversuch</b>','أثر Hawthorne (خطأ من المشاركين): المشاركين بيتصرفوا بشكل مختلف عشان عارفين إنهم في تجربة. والحل: <b>تجربة عمياء</b>'],['<b>Rosenthal-Effekt</b> (Versuchsleiterfehler)','Erwartungen des Versuchsleiters beeinflussen das Ergebnis → ausgleichen durch <b>Doppelblindversuch</b>','أثر Rosenthal (خطأ من الباحث): توقعات الباحث بتأثر على النتيجة. والحل: <b>تجربة مزدوجة التعمية</b>']],['Effekt','Erklärung'])+
P('Bei der Evaluation von Therapien ist die <b>Spontanremissionsrate</b> die Basis: Eine Therapie muss <b>signifikant besser</b> sein als die Spontanremission.',
'لما بنقيّم أي علاج، <b>معدل الشفاء التلقائي</b> (Spontanremissionsrate) هو الأساس: العلاج لازم يكون <b>أحسن بشكل واضح إحصائيًا</b> (signifikant) من الشفاء التلقائي.'))}

{H2('1.6 Die Macht der Kommunikation','قوة التواصل')}
{P('<b>Offene Gabe:</b> Der Patient sieht, dass der Arzt das Medikament gibt. <b>Verdeckte Gabe:</b> Eine Pumpe gibt das Medikament, ohne dass der Patient es merkt. Ergebnis: Bei offener Gabe wirken Schmerzmittel (Metamizol, Tramadol, Buprenorphin) <b>deutlich stärker</b>. Die Differenz ist der <b>Erwartungseffekt</b>.',
'<b>الإعطاء المكشوف</b> (offene Gabe): المريض شايف الدكتور وهو بيديله الدوا. <b>الإعطاء الخفي</b> (verdeckte Gabe): ماكينة (مضخة) بتدي الدوا من غير ما المريض يحس. النتيجة: المسكنات (Metamizol وTramadol وBuprenorphin) بتشتغل <b>أقوى بكتير</b> في الإعطاء المكشوف. والفرق بين الاتنين هو <b>تأثير التوقع</b> (Erwartungseffekt).')}
{fig(('b17','Offene Gabe durch den Arzt vs. verdeckte Gabe durch eine Pumpe.','<b>الهدف:</b> شكل تجربة Open–Hidden.<br><b>لازم تعرف:</b> نفس الدوا، والفرق إن المريض عارف ولا لأ.'),('b20','Offen wirkt stärker: Erwartungseffekt + pharmakologischer Effekt.','<b>الهدف:</b> النتيجة.<br><b>لازم تعرف:</b> المكشوف = تأثير الدوا + تأثير التوقع.'))}
{P('<b>Bingel et al. (2011):</b> Bei gleicher Infusion des Opioids <b>Remifentanil</b> war der Schmerz mit <b>positiver Erwartung</b> am geringsten. Mit <b>negativer Erwartung</b> war er wieder so hoch wie ohne Medikament.',
'<b>تجربة Bingel وزملائه (٢٠١١):</b> مع نفس جرعة المحلول من الأفيوني <b>Remifentanil</b>، الألم كان أقل حاجة لما المريض كان <b>متوقع إن الدوا شغال</b>. ولما كان <b>متوقع إن الدوا وقف</b>، الألم رجع زي ما يكون مفيش دوا خالص.')}
{fig(('b22','Remifentanil: positive Erwartung verstärkt, negative Erwartung hebt die Wirkung auf.','<b>الهدف:</b> قوة التوقع حتى مع أفيون قوي.<br><b>لازم تعرف:</b> التوقع السلبي لغى مفعول الدوا.'))}

{H2('1.7 Placeboeffekte nutzen, Noceboeffekte vermeiden','استغلال البلاسيبو وتجنب النوسيبو')}
{TB([['<b>Positive, realistische Formulierungen</b>','Lokalanästhesie: „Damit es angenehm wird, betäuben wir den Bereich“ statt „Stich und Brennen wie eine Biene“ → weniger Schmerz','كلام إيجابي وواقعي: في التخدير الموضعي «عشان تبقى مرتاح هنخدّر المكان» بدل «هتحس بلسعة وحرقان زي النحلة»، والنتيجة ألم أقل'],['<b>Empathie und Zuwendung</b>','Kaptchuk 2008 (Reizdarm): Schein-Akupunktur <b>mit</b> Zuwendung wirkte am besten','التعاطف والاهتمام: تجربة Kaptchuk ٢٠٠٨ على القولون العصبي: الإبر الصينية الوهمية <b>مع</b> اهتمام ودفء جابت أحسن نتيجة'],['<b>Wertschätzung der Therapie</b>','Waber 2008: „teures“ Placebo (2,50 $) wirkte besser als „billiges“ (0,10 $)','تقدير قيمة العلاج: تجربة Waber ٢٠٠٨: البلاسيبو «الغالي» (٢٫٥٠ دولار) اشتغل أحسن من «الرخيص» (١٠ سنت)'],['<b>Offene Gabe, gutes Setting</b>','Medikamente sichtbar geben, angenehme Umgebung','الإعطاء المكشوف ومكان مريح: الدوا يتدّي قدام المريض، والمكان يبقى مريح']],['Strategie','Beleg'])}
{fig(('b25','Positive Formulierung → weniger Schmerz bei der Lokalanästhesie.','<b>الهدف:</b> الكلمة بتفرق.<br><b>لازم تعرف:</b> الصياغة الإيجابية = ألم أقل.'),('b27','Kaptchuk 2008: Zuwendung als „Wirkverstärker“.','<b>الهدف:</b> تأثير الاهتمام.<br><b>لازم تعرف:</b> الاهتمام بيقوّي مفعول العلاج.'))}
{fig(('b28','Waber 2008: Das teure Placebo wirkt besser.','<b>الهدف:</b> السعر بيغيّر المفعول.<br><b>لازم تعرف:</b> الحباية الغالية أقوى (الاتنين بلاسيبو).'),('b31','Nocebo-Induktion durch Worte.','<b>الهدف:</b> جمل لازم تتجنبها.<br><b>لازم تعرف:</b> كلام التخويف والكلام اللي ليه معنيين بيعمل نوسيبو.'))}
<div class="box falle"><b class="tt">Nocebo-Fallen im Gespräch</b>„Jetzt schläfern wir Sie ein, gleich ist alles vorbei.“ · „Ihre Wirbelsäule ist ein Trümmerfeld.“ · „Sie sind ein Risikopatient.“ · „Probieren wir mal dieses Medikament.“ · „Das wirkt todsicher.“</div>
{T('<b>فخاخ النوسيبو في الكلام:</b> «دلوقتي هننيمك، وكله هيخلص حالًا» · «عمودك الفقري بقى حطام» · «إنت مريض عالي الخطورة» · «خلينا نجرب الدوا ده» · «ده بيشتغل مضمون زي الموت» (كلمة todsicher فيها كلمة «الموت»).')}

{H2('1.8 Zusammenfassung','الخلاصة')}
{P('Placebo- und Noceboeffekte entstehen im <b>psychosozialen Therapiekontext</b>, werden durch <b>Erwartungen und Emotionen</b> vermittelt und haben <b>neurobiologische Korrelate</b>. Psychosoziale Faktoren beeinflussen nicht nur die <b>Symptome</b>, sondern auch die <b>Wirkung</b> und Nebenwirkungen von Behandlungen.',
'تأثير البلاسيبو والنوسيبو بيحصلوا في <b>السياق النفسي الاجتماعي للعلاج</b>، وبيتنقلوا عن طريق <b>التوقعات والمشاعر</b>، وليهم <b>أساس عصبي بيولوجي</b>. والعوامل النفسية والاجتماعية مش بتأثر على <b>الأعراض</b> بس، كمان بتأثر على <b>مفعول</b> العلاج وأعراضه الجانبية.')}
<div class="box alt"><b class="tt">★ Typische MC-Fragen (Physikum-Stil)</b>
<ul style="margin:0"><li>Besserung in der Placebogruppe <b>außer</b> Placeboeffekt? → Spontanremission, Regression zur Mitte, Ko-Interventionen</li>
<li>Nebenwirkungen unter Placebo → <b>Nocebo</b>-Effekt</li>
<li>Offene vs. verdeckte Gabe: wann stärker? → <b>offen</b></li>
<li>Placebo im Sinne der klassischen Konditionierung? → <b>konditionierter Stimulus</b> 📘</li>
<li>Hawthorne-Effekt ausgleichen → <b>Blindversuch</b>; Rosenthal-Effekt → <b>Doppelblindversuch</b> 📘</li>
<li>Katastrophisieren gehört zur … → <b>kognitiven</b> Schmerzkomponente 📘</li>
<li>Sekundärer Krankheitsgewinn → <b>lerntheoretisches (operantes)</b> Schmerzmodell 📘</li>
<li>Biopsychosoziales Modell → <b>G. L. Engel (1977)</b></li></ul></div>
{T('<b>ترجمة الأسئلة:</b> التحسن في مجموعة البلاسيبو <b>غير</b> تأثير البلاسيبو؟ ← الشفاء التلقائي، والانحدار نحو المتوسط، والعلاجات المصاحبة · الأعراض الجانبية مع البلاسيبو ← نوسيبو · الإعطاء المكشوف ولا الخفي أقوى؟ ← المكشوف · البلاسيبو في الإشراط الكلاسيكي ← منبه شرطي · أثر Hawthorne بيتحل بالتجربة العمياء، وأثر Rosenthal بالتجربة مزدوجة التعمية · التهويل تبع المكوّن <b>المعرفي</b> للألم · المكسب الثانوي من المرض تبع نموذج التعلم (الإجرائي) للألم · النموذج الحيوي النفسي الاجتماعي ← Engel ١٩٧٧.')}
</section>'''
cover=f'''<section class="dua"><div class="dbox">
<div class="ay">﴿ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي ۝ وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي ۝ يَفْقَهُوا قَوْلِي ﴾</div><div class="src">[طه: ٢٥–٢٨]</div>
<div class="ay">﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾</div><div class="src">[طه: ١١٤]</div>
<div class="hd">قال رسول الله ﷺ: «مَن سَلَكَ طريقًا يَلتَمِسُ فيه عِلْمًا، سَهَّلَ اللهُ له به طريقًا إلى الجنة»</div><div class="src">رواه مسلم</div>
<div class="mot">المادة دي درجاتها كتير في الفيزيكوم… افهمها مرة صح وهتفضل معاك 💪</div>
<div class="ttl">Med. Psychologie · VL 1 · Biopsychosoziales Modell & Placebo<br><small>Deutsch + vollständige arabische Übersetzung · 📘 mit Endspurt</small></div></div></section>'''
out='/home/claude/chemie-trainer/pdf/psycho'; os.makedirs(out,exist_ok=True)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Psychologie VL 1 (DE + AR)</title><style>{css}{dark}</style></head><body>{cover}{body}</body></html>'
tmp=pathlib.Path('/tmp/ps1b.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(700)
    pg.pdf(path=out+'/v1_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template='<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Med. Psychologie · VL 1 · Deutsch + Arabisch · 📘 Endspurt PsychSoz (Thieme 2015)</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
