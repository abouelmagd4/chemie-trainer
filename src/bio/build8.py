import bs4,io,base64,os,subprocess,pathlib
from PIL import Image
PDF='/mnt/user-data/uploads/a64913f2-Vorlesung20Zellbiologie_Napirei20Teil201202026-27.pdf.pdf'
D=bs4.BeautifulSoup(open('/home/claude/chemie-trainer/src/bio/v8_de.html').read(),'html.parser')
dc=[c for c in (D.section or D).children if getattr(c,'name',None)]
css=open('/home/claude/chemie/pdf/parts/base.css').read()
F=lambda x:f'<span class="f">{x}</span>'
AR={
1:f'الوحدات مهمة جداً هنا: المللي = 1000 ميكرو، والميكرو = 1000 نانو. الخلية العادية {F("10–30 µm")}، والبكتيريا حوالي {F("1 µm")}، والريبوسوم {F("25 nm")}. الضوء موجة، والمرئي منه طوله الموجي من {F("400")} لـ {F("700 nm")}، والرقم ده هو اللي هيحدد الميكروسكوب الضوئي يقدر يشوف لحد فين.',
4:f'الخلية هي أصغر حاجة تقدر تعيش وتتكاثر لوحدها. الفرق الأساسي اللي لازم تحفظه: الـ {F("Prokaryont")} مالوش نواة، والـ {F("Eukaryont")} ليه نواة ({F("karyon")} = نواة). وجسم الإنسان حوالي 30 تريليون خلية من حوالي 210 نوع.',
8:f'فيه فرق مهم بين التكبير والتحليل. التكبير ({F("Vergrößerung")}) معناه الصورة كبرت قد إيه. أما التحليل ({F("Auflösung")}) فمعناه أقل مسافة بين نقطتين أقدر أشوفهم منفصلين. لو كبّرت من غير ما التحليل يتحسن، هتشوف صورة كبيرة ومغبشة، ودي اسمها «تكبير فاضي».<br>القانون: {F("d = λ / (2·NA)")}، و {F("NA = n · sin α")}. عشان الـ {F("d")} يصغر (يعني تحليل أحسن) محتاج حاجتين: طول موجي أقصر (أزرق، أو إلكترونات)، أو {F("NA")} أكبر (زيت بدل الهوا، وزاوية فتح أكبر).<br><b>فخ الامتحان:</b> «كل ما الطول الموجي يزيد، التحليل يتحسن» ← دي غلط.',
10:f'المثال ده بيطلع حد الميكروسكوب الضوئي، حوالي {F("0,2 µm")}. ومعناه إن الريبوسوم ({F("25 nm")}) أو الغشاء ({F("5 nm")}) مستحيل تشوفهم بالضوئي، ومحتاج ميكروسكوب إلكتروني.',
12:f'احفظ كل طريقة بتستخدمها إمتى:<br>• <b>{F("Hellfeld")}</b>: لقطاعات متصبغة (العادي في الهيستولوجي).<br>• <b>{F("Phasenkontrast")}</b>: لخلايا <b>حية</b> من غير صبغ، لأنه بيحوّل فرق الكثافة لفرق في الإضاءة.<br>• <b>{F("Fluoreszenz")}</b>: الصبغة بتمتص ضوء وتطلّع ضوء <b>طوله أطول</b> (مثلاً تمتص أزرق وتطلّع أخضر).<br>• <b>{F("Konfokal / LSM")}</b>: ليزر بيمسح طبقة طبقة، فتطلع صورة 3D.',
14:f'فيه طريقتين للصبغ بالفلورسنت:<br>• <b>direkt</b>: الصبغة نفسها بترتبط بالهدف، زي الـ {F("DAPI")} اللي بيصبغ الـ DNA أزرق.<br>• <b>indirekt</b>: بنستخدم جزيء بيحب الهدف، زي {F("Phalloidin")} للأكتين.<br>وفي الـ Immunfluoreszenz: الـ direkt معناها إن الصبغة على الجسم المضاد الأول، والـ indirekt معناها إن الصبغة على الجسم المضاد <b>التاني</b>، وده بيدي إشارة أقوى.<br>الـ {F("GFP")} بروتين بيضوي لوحده، فبنلزقه في البروتين اللي عايزين نشوفه ونشوفه في الخلية الحية، من غير ما نحتاج أجسام مضادة.',
15:f'خلي بالك: لو الـ GFP متلزق في <b>آخر</b> البروتين ({F("C-Terminus")})، يبقى لازم نشيل الـ {F("Stoppcodon")} بتاع البروتين. لو سبناه، الترجمة هتقف قبل ما توصل للـ GFP، ومش هنشوف أي ضوء. السؤال ده جه في امتحان 22/23.',
17:f'الميكروسكوب الإلكتروني بيستخدم إلكترونات بدل الضوء، ومغناطيس بدل العدسات الإزاز، وكله في فراغ. بنصبغ بمعادن تقيلة ({F("Osmium, Uran, Blei")}):<br>• <b>{F("TEM")}</b>: الإلكترونات بتعدّي من قطاع رفيع جداً. اللي فيه معدن بيبان <b>غامق</b> ({F("elektronendicht")}). وتحليله حوالي {F("0,2 nm")}.<br>• <b>{F("REM")}</b>: الإلكترونات بتمسح <b>السطح</b>، فبيدي صورة 3D، وتحليله حوالي {F("10 nm")}.<br>• <b>{F("Gefrierbruch")}</b>: بنجمّد العينة ونكسرها، والكسر بيعدّي من <b>نص</b> الغشاء، فبنشوف البروتينات اللي جواه.<br>• <b>{F("Immunogold")}</b>: حبيبات دهب على الأجسام المضادة، عشان نعرف مكان البروتين.',
19:f'أهم الفروق اللي بتتسأل: البكتيريا مالهاش نواة (الـ DNA في الـ {F("Nukleoid")})، وريبوسوماتها {F("70S")} مش {F("80S")}، ومافيهاش {F("Tubulin")} ولا عضيات بغشاء. وعندها حاجات إحنا ماعندناش: جدار من الـ {F("Murein")}، و{F("Plasmide")}، وسوط من الـ {F("Flagellin")}، و{F("Cardiolipin")} في الغشاء.<br><b>سؤال 22/23:</b> «إيه اللي مش موجود في البكتيريا؟» ← {F("α-Tubulin")}.',
20:f'الكائنات الحية ٣ مجموعات كبيرة ({F("Domänen")}): بكتيريا، وأركيا، ويوكاريا. اللي قسّمهم كده {F("Carl Woese")}، عن طريق مقارنة الـ {F("rRNA")}، ودي أساس شجرة النسب (اتسألت في 22/23).<br>صبغة جرام: الـ positiv جدار الـ Murein بتاعها تخين، والـ negativ رفيع وفوقه غشاء خارجي.<br>الأشكال: {F("Kokken")} كروية، و{F("Bazillen/Stäbchen")} عصوية (سؤال 23/24!)، و{F("Vibrionen")} شكل الفاصلة، و{F("Spirillen")} حلزونية.',
23:f'القاعدة اللي لازم تفهمها: بين مكانين «بلازميين» (زي السيتوبلازم وجوه النواة) فيه دايماً <b>غشاء مزدوج</b>، ودول هما النواة والميتوكوندريا. وبين مكان بلازمي ومكان مش بلازمي (زي جوه الـ ER) فيه <b>غشاء واحد</b>.<br>وفيه عضيات <b>مالهاش غشاء خالص</b>: الريبوسوم، والسنتروسوم، والنوية، والهيكل الخلوي.',
26:f'الغشاء = دهون + بروتينات، وهو حاجز انتقائي: الأيونات والحاجات اللي بتدوب في المية ما بتعدّيش منه لوحدها. الدهون {F("amphipathisch")}: ليها راس بتحب المية وديل بيكرهها، فبتترص لوحدها طبقتين. في الـ {F("TEM")} الغشاء بيبان {F("trilamellär")}: غامق، فاتح، غامق (الرؤوس غامقة)، وسمكه حوالي {F("5 nm")}.<br><b>فخ 22/23:</b> السكر بيتحط على الدهون في الـ <b>Golgi</b>، مش في الـ sER.',
28:f'أنواع دهون الغشاء:<br>• <b>{F("Phosphoglycerolipide")}</b>: أساسها جلسرول، ودي الأكتر انتشاراً. أشهرها {F("Phosphatidylcholin = Lecithin")}.<br>• <b>{F("Sphingolipide")}</b>: أساسها {F("Sphingosin")} مش جلسرول (اتسألت في 25/26). منها الـ {F("Sphingomyelin")}، والـ {F("Ceramid")} المهم في الجلد.<br>• <b>{F("Glykosphingolipide")}</b>: عليها سكر، زي الـ Cerebroside في الميالين، والـ Ganglioside في الأعصاب.<br>• <b>{F("Cholesterin")}</b>: موجود في الـ Eukaryonten بس. البكتيريا <b>مافيهاش كوليسترول</b>، وده جه في 25/26.',
30:f'الغشاء زي سائل ليه بعدين: الدهون بتتحرك جنب بعض بسهولة، لكن إنها تقلب من وش للتاني ({F("Flip-Flop")}) ده نادر، والكوليسترول بس هو اللي بيعملها بسهولة.<br>الغشاء بيبقى أجمد في الحالات دي: لما الحرارة تقل، أو السلاسل تطول، أو الروابط المزدوجة تقل، أو الكوليسترول يزيد.<br>الغشاء مش متماثل: الـ {F("PC")} والـ {F("Sphingomyelin")} والجليكوليبيدات <b>برّه</b>، والـ {F("PS")} والـ {F("PE")} <b>جوّه</b>. ولو الـ PS طلع برّه، ده بيبقى إشارة «كُلني» للخلايا الأكالة لما الخلية بتموت (Apoptose).',
32:f'نموذج {F("Fluid-Mosaik")}: البروتينات عايمة في الدهون زي الفسيفساء. فيه بروتينات {F("integral")} بتعدّي الغشاء كله، ودي بتتصنع في الـ rER. وفيه بروتينات {F("peripher")} قاعدة على سطحه بس.<br>السكر على البروتينات نوعين: الـ {F("N-")} على Asparagin في الـ <b>rER</b>، والـ {F("O-")} على Serin أو Threonin في الـ <b>Golgi</b>.',
34:f'الـ {F("Glykokalyx")} هي كل السكر اللي على سطح الخلية. وظايفها: حماية، وتعرّف (زي فصايل الدم AB0)، ومكان بيرتبط فيه الفيروس.<br>فيروس الإنفلونزا بيرتبط بالخلية بالـ {F("Hämagglutinin")} على الـ {F("Sialinsäure")}، وبعدين بيفك نفسه ويخرج بالـ {F("Neuraminidase")}. عشان كده دوا زي {F("Tamiflu")} بيوقف الـ Neuraminidase، فالفيروسات الجديدة ما تقدرش تخرج من الخلية.',
36:f'الميالين غشاء ملفوف حوالين المحور العصبي عشان يعزله كهربياً. في الجهاز الطرفي بتعمله خلايا {F("Schwann")}، وفي المخ والنخاع خلايا {F("Oligodendrozyten")}. فيه دهون كتير جداً، حوالي <b>80٪ دهون و20٪ بروتين</b>، وده عكس الغشاء العادي اللي أغلبه بروتين.',
}
SL={10:[(34,'Auflösung: Auge 0,1 mm · LM 0,2 µm · EM 0,2 nm','<b>الهدف:</b> تقارن كل أداة تقدر تشوف لحد فين.<br><b>لازم تعرف:</b> العين ٠٫١ مم، والضوئي ٠٫٢ ميكرو (يشوف الخلية والنواة)، والإلكتروني ٠٫٢ نانو (يشوف الريبوسوم والغشاء).'),(44,'NA = n · sin α – Öl erhöht n','<b>الهدف:</b> توريك ليه الزيت بيحسّن الصورة.<br><b>لازم تعرف:</b> الشمال من غير زيت، والضوء بيتكسر ويضيع. اليمين بالزيت (n حوالي ١٫٥)، والضوء بيدخل العدسة أكتر، فالـ NA بتكبر والتحليل بيتحسن.')],
 12:[(48,'Phasenkontrast: ungefärbte, lebende Zellen','<b>الهدف:</b> إزاي نشوف خلية شفافة من غير صبغة.<br><b>لازم تعرف:</b> الخلية بتأخّر موجة الضوء شوية (فرق في الطور)، والميكروسكوب بيحوّل التأخير ده لفرق في الإضاءة، فتبان. وده بيتعمل للخلايا الحية في المزرعة.')],
 15:[(53,'Direkt (DAPI) vs. indirekt (Phalloidin, Annexin V)','<b>الهدف:</b> أمثلة لصبغات الفلورسنت.<br><b>لازم تعرف:</b> الأزرق = DAPI ← النواة (الـ DNA). الأخضر = Annexin V ← الـ Phosphatidylserin (خلية بتموت). الأحمر = Phalloidin ← الأكتين.'),(56,'GFP-Fusion im Leserahmen','<b>الهدف:</b> إزاي نلزق الـ GFP في بروتين.<br><b>لازم تعرف:</b> جين البروتين (الأحمر) وجين الـ GFP (الأخضر) ورا بعض في Plasmid فيه Promotor. والاتنين لازم في نفس إطار القراءة، ومن غير Stoppcodon في النص.')],
 17:[(68,'TEM (Schnitt) vs. REM (Oberfläche)','<b>الهدف:</b> الفرق في شكل الصورة بين الاتنين.<br><b>لازم تعرف:</b> الـ TEM بيوريك قطاع من جوه (أبيض وأسود ومسطح). الـ REM بيوريك السطح من برّه، وشكله 3D زي الصورة اللي على الشمال.'),(67,'Gefrierbruch: Bruch durch die Membranmitte','<b>الهدف:</b> إزاي نشوف البروتينات اللي جوه الغشاء.<br><b>لازم تعرف:</b> بنجمّد العينة ونكسرها، والكسر بيمشي في <b>نص</b> الطبقتين، فالبروتينات بتبان حبيبات على السطح.')],
 21:[(77,'Aufbau eines Prokaryonten','<b>الهدف:</b> تعرف أجزاء البكتيريا.<br><b>لازم تعرف:</b> مافيهاش نواة (الـ DNA في الـ Nukleoid)، وعندها Plasmid، وريبوسومات 70S، وجدار خلية، وكبسولة، وسوط (Flagellum).'),(79,'Formen: Kokken, Stäbchen, Spirillen','<b>الهدف:</b> أشكال البكتيريا.<br><b>لازم تعرف:</b> الكروية Kokken، والعصوية Stäbchen أو Bazillen، والحلزونية Spirillen، واللي شكلها فاصلة Vibrionen. سؤال ٢٣/٢٤: الـ Bazillen مش كروية.')],
 23:[(97,'Eukaryontische Zelle','<b>الهدف:</b> صورة كاملة للخلية الحيوانية.<br><b>لازم تعرف:</b> فيها نواة وعضيات بغشاء (ER، Golgi، ميتوكوندريا…)، وليها ناحية فوق (apikal) وناحية تحت (basal) لما تكون خلية طلائية.')],
 26:[(104,'Trilamellär im TEM, ~5 nm','<b>الهدف:</b> شكل الغشاء في الميكروسكوب الإلكتروني.<br><b>لازم تعرف:</b> بيبان ٣ طبقات: غامق، فاتح، غامق (الغامق هو الرؤوس). وسمكه حوالي ٥ نانو.'),(121,'Fluid-Mosaik-Modell','<b>الهدف:</b> النموذج المشهور للغشاء.<br><b>لازم تعرف:</b> البروتينات عايمة في طبقتين دهون زي الفسيفساء، والسكر (الأخضر) على الناحية اللي برّه بس.')],
 28:[(107,'Phosphoglycerolipid: Kopf + 2 Fettsäuren','<b>الهدف:</b> تركيب أشهر دهن في الغشاء.<br><b>لازم تعرف:</b> راس بتحب المية (فوسفات + Cholin مثلاً)، وديلين بيكرهوا المية (أحماض دهنية). لو Phosphatid + Cholin يبقى Lecithin.'),(111,'Sphingolipide: Sphingosin-Grundgerüst','<b>الهدف:</b> الفرق بين الـ Sphingolipide والـ Glycerolipide.<br><b>لازم تعرف:</b> الأساس هنا Sphingosin مش جلسرول. لو ضفت حمض دهني يبقى Ceramid، ولو ضفت سكر يبقى Glykosphingolipid.')],
 30:[(117,'Lateral frei – Flip-Flop selten','<b>الهدف:</b> إزاي الدهون بتتحرك في الغشاء.<br><b>لازم تعرف:</b> بتتحرك جنب بعض بسهولة، وبتلف حوالين نفسها. أما إنها تقلب للوش التاني (Flip-Flop) فنادر، ومحتاج إنزيمات اسمها Translokasen.'),(119,'Asymmetrie der Membran','<b>الهدف:</b> الوشين بتوع الغشاء مختلفين.<br><b>لازم تعرف:</b> السكر برّه بس، و PC وSphingomyelin برّه، و PS وPE جوّه.')],
 34:[(125,'Glykokalyx (Lymphozyt, EM)','<b>الهدف:</b> شكل طبقة السكر على سطح الخلية.<br><b>لازم تعرف:</b> الطبقة الفاتحة المنفوشة اللي برّه الغشاء هي الـ Glykokalyx، ومنها جليكوليبيدات وجليكوبروتينات.')],
 36:[(131,'Myelinscheide','<b>الهدف:</b> إزاي الميالين بيتلف حوالين العصب.<br><b>لازم تعرف:</b> خلية Schwann (في الجهاز الطرفي) بتلف غشاها لفات كتير حوالين المحور العصبي. وبين كل خلية والتانية فتحة صغيرة اسمها Ranvier-Schnürring.')]}
def img(p):
    f=f'/tmp/L/bio8/s-{p:03d}.jpg'
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r','150','-jpeg','-f',str(p),'-l',str(p),'-singlefile',PDF,f[:-4]],check=True)
    im=Image.open(f).convert('RGB'); W,H=im.size; im=im.crop((0,0,W,int(H*0.95))); im.thumbnail((1000,1000))
    b=io.BytesIO(); im.save(b,'JPEG',quality=74,optimize=True); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def fig(items):
    cells=''.join(f'<div class="sc"><img src="{img(p)}"><div class="cde">👉 {de} <span>(Folie {p})</span></div><div class="car" dir="rtl">{ar}</div></div>' for p,de,ar in items)
    return f'<figure class="slide{" one" if len(items)==1 else ""}">{cells}</figure>'
out=[]
for i,c in enumerate(dc):
    out.append(str(c))
    if i in AR: out.append(f'<div class="arn" dir="rtl"><span class="ari">بالعربي</span>{AR[i]}</div>')
    if i in SL: out.append(fig(SL[i]))
cover='''<section class="dua"><div class="dbox">
<div class="ay">﴿ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي ۝ وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي ۝ يَفْقَهُوا قَوْلِي ﴾</div><div class="src">[طه: ٢٥–٢٨]</div>
<div class="ay">﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾</div><div class="src">[طه: ١١٤]</div>
<div class="hd">قال رسول الله ﷺ: «مَن سَلَكَ طريقًا يَلتَمِسُ فيه عِلْمًا، سَهَّلَ اللهُ له به طريقًا إلى الجنة»</div><div class="src">رواه مسلم</div>
<div class="mot">كل صفحة بتذاكرها النهارده خطوة لقدّام… ابدأ بسم الله، وربنا معاك 💪</div>
<div class="ttl">Biologie · Vorlesung 8 · Zellbiologie I<br><small>Lernskript Deutsch + بالعربي</small></div></div></section>'''
dark='''
:root{--blue:#6f8cff;--blue2:#9fb4ff;--ink:#e8ecff;--mute:#9aa6d6;--line:#2c3770;--card:#1b2550;--gold:#3a3214;--goldline:#f2b544;--red:#ff7a6b;--redbg:#3a1f26;--green:#5fd08f}
html,body{background:#0f1633!important;color:#e8ecff}
@page{background:#0f1633}
body{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.head{background:#1b2a6b;border:1.5px solid #f2b544}.head .el{background:#0f1633;color:#f2b544}.head .el small{color:#9aa6d6}
h2{color:#f2b544!important;border-color:#33407a!important}h3{color:#9fb4ff!important}
table.t th{background:#1b2550;color:#f2b544;border-bottom-color:#f2b544}table.t td{border-bottom-color:#2c3770}
.box{background:#1b2550!important;border:1px solid #33407a!important;color:#e8ecff!important}.box.alt,.box.merke{border-color:#f2b544!important}
.vor{background:#151d45!important;border-color:#33407a!important;color:#e8ecff}
svg text{fill:#e8ecff}svg rect,svg path{stroke-opacity:.9}
a{color:#9fb4ff}
.arn{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:12.6pt;line-height:1.85;color:#f6e7bd;background:#231f1a;border-right:3.5px solid #f2b544;border-radius:2.5mm;padding:3mm 4.5mm 3.5mm;margin:-1mm 0 5mm;break-inside:avoid}
.arn .ari{display:inline-block;font:700 8pt Inter,sans-serif;color:#0f1633;background:#f2b544;border-radius:99px;padding:.6mm 2.5mm;margin-left:2mm;vertical-align:2px}
.f{direction:ltr;unicode-bidi:isolate;font-family:Inter,sans-serif;font-size:10pt;color:#ffe08a}
figure.slide{display:flex;gap:4mm;margin:2mm 0 6mm;break-inside:avoid}figure.slide .sc{flex:1 1 0;min-width:0;background:#151d45;border:1px solid #33407a;border-radius:3mm;padding:2.5mm}
figure.slide.one{width:78%;margin-left:auto;margin-right:auto}
figure.slide img{width:100%;border-radius:2mm;display:block}
.cde{font-size:9pt;color:#e8ecff;margin-top:2mm;line-height:1.35}.cde span{color:#9aa6d6}.car{font-family:Amiri,serif;font-size:11.5pt;color:#f6e7bd;text-align:right;line-height:1.65;background:#231f1a;border-right:3px solid #f2b544;border-radius:2mm;padding:1.5mm 3mm;margin-top:1.5mm}.car b{color:#f2b544}
.dua{page-break-after:always;height:257mm;display:flex;align-items:center;justify-content:center}
.dbox{text-align:center;direction:rtl;font-family:Amiri,serif;width:100%}
.dbox .ay{font-size:23pt;color:#f2c96a;line-height:2;margin-top:6mm}.dbox .src{font-size:12pt;color:#9aa6d6;margin-bottom:6mm}
.dbox .hd{font-size:17pt;color:#e8ecff;line-height:1.9;margin-top:8mm;padding:0 8mm}
.dbox .mot{margin:14mm auto 0;font-size:16pt;color:#0f1633;background:#f2b544;border-radius:4mm;padding:4mm 6mm;width:80%}
.dbox .ttl{direction:ltr;margin-top:16mm;font:700 15pt Inter,sans-serif;color:#9fb4ff}.dbox .ttl small{font:400 11pt Inter;color:#9aa6d6}
@page:first{margin:18mm 17mm 20mm 17mm}
'''
part='<section class="part bi">'+''.join(out)+'</section>'
open('/home/claude/chemie-trainer/src/bio/v8_bi.html','w').write(cover+part)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Biologie – Vorlesung 8 (DE + AR)</title><style>{css}{dark}</style></head><body>{cover}{part}</body></html>'
tmp=pathlib.Path('/tmp/bio8_bi.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(600)
    pg.pdf(path='/home/claude/chemie-trainer/pdf/bio/v8_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template='<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Biologie · Vorlesung 8 – Zellbiologie I · Deutsch + بالعربي</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
