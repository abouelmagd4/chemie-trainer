TITLE='Replikation'
GRT='Wie kopiert die Zelle ihre DNA?'
PDF=None
MOT='الـ Replikation = مصنع فيه عمّال، كل واحد ليه شغلانة. احفظ مين بيعمل إيه وخلاص 🏭'
GR=[
('<h3>1. Warum kopieren?</h3>Vor jeder Zellteilung muss die DNA <b>verdoppelt</b> werden, damit jede Tochterzelle das komplette Erbgut bekommt. Das passiert in der <b>S-Phase</b> (S = Synthese).',
 'قبل أي انقسام لازم الـ DNA <b>يتضاعف</b> عشان كل خلية بنت تاخد نسخة كاملة. ده بيحصل في الـ <b>S-Phase</b> (S = تخليق).'),
('<h3>2. Das Reißverschluss-Prinzip</h3>Die Doppelhelix wird wie ein <b>Reißverschluss</b> geöffnet. Jeder alte Strang dient als <b>Vorlage (Matrize)</b>; gegenüber werden passende Nukleotide eingebaut (A–T, G–C). Am Ende: zwei DNA-Moleküle, jedes mit <b>einem alten und einem neuen</b> Strang (semikonservativ).',
 'الـ DNA بتتفتح زي <b>السوستة</b>. كل خيط قديم بيبقى <b>قالب</b>، وقصاده بيتركّب الحرف المناسب (A–T، G–C). في الآخر: جزيئين، كل واحد فيه <b>خيط قديم وخيط جديد</b> = semikonservativ.'),
('<h3>3. Die Polymerase kann nur in eine Richtung</h3>Die DNA-Polymerase hängt neue Bausteine <b>nur an das 3′-Ende</b> → sie baut immer <b>5′→3′</b>. Und sie braucht einen <b>Startpunkt (Primer)</b>. Weil die Stränge antiparallel sind, geht das an einem Strang glatt (<b>Leitstrang</b>) und am anderen nur in Stücken (<b>Folgestrang</b>, Okazaki-Fragmente).',
 'الـ Polymerase بتركّب <b>على طرف 3′ بس</b> ← بتبني دايمًا <b>5′←3′</b>، ومحتاجة <b>نقطة بداية (Primer)</b>. وعشان الخيطين عكس بعض: خيط بيتعمل مرة واحدة (<b>Leitstrang</b>)، والتاني حتت حتت (<b>Folgestrang</b> = Okazaki).'),
('<h3>4. Das Team an der Gabel</h3><b>Topoisomerase</b> entspannt · <b>Helikase</b> öffnet · <b>SSB</b> hält offen · <b>Primase</b> legt Primer · <b>Polymerase</b> baut · <b>Ligase</b> klebt die Stücke zusammen.',
 'الفريق: <b>Topoisomerase</b> بتفك الالتفاف · <b>Helikase</b> بتفتح · <b>SSB</b> بيمسك الخيوط مفتوحة · <b>Primase</b> بتحط Primer · <b>Polymerase</b> بتبني · <b>Ligase</b> بتلزق الحتت.'),
]
AR={
1:'افتكر: A=T، G≡C، الخيطين antiparallel، والرابطة الجديدة دايمًا على <b>3′-OH</b>. و"X-abhängige Y-Polymerase": X = القالب، Y = اللي بيتبني.',
4:'الإنسان: <b>46 كروموسوم</b> طولي = 22 زوج جسمي + 1 زوج جنسي (XX أو XY). التضاعف في الـ <b>S-Phase</b>.',
6:'<b>Meselson-Stahl</b>: بكتيريا في ¹⁵N التقيل وبعدين ¹⁴N الخفيف. بعد جيل: كله "متوسط". بعد جيلين: نص متوسط ونص خفيف ← semikonservativ.',
7:'<b>Semikonservativ</b> = كل DNA بنت فيها خيط قديم (قالب) وخيط جديد.',
9:'الـ <b>DNA-Polymerase</b>: بتستخدم dNTPs (Triphosphate) وبيطلع <b>Pyrophosphat</b> (الطاقة) · بتربط 5′-فوسفات الجديد بـ <b>3′-OH</b> ← دايمًا <b>5′←3′</b> · <b>محتاجة Primer</b> · ليها نشاطين: بناء + <b>3′←5′ Exonuklease</b> (تصحيح الأخطاء).',
11:'الترتيب: <b>Topoisomerase</b> (فك الالتفاف) ← <b>Helikase</b> (فتح) ← <b>SSB</b> (تثبيت) ← <b>Primase</b> (= DNA-abhängige <b>RNA</b>-Polymerase، بتحط Primer من RNA) ← <b>Polymerase α</b> ثم <b>ε</b> (رائد) أو <b>δ</b> (تابع) ← البوليميريز بتشيل الـ Primer وتملا ← <b>Ligase</b> بتلزق.',
12:'<b>Leitstrang</b>: مستمر، ناحية الشوكة، Primer قليلة، α + ε. <b>Folgestrang</b>: متقطّع، عكس الشوكة، Primer كتير، α + δ، <b>Okazaki</b> + <b>Ligase</b>.',
13:'⚠️ فخاخ: الـ Ligase <b>بتلزق بس</b> مش بتبني Okazaki · الـ Topoisomerase <b>بتفك الالتفاف</b> مش بتشيل Primer.',
15:'البكتيريا: نقطة بداية <b>واحدة (ori)</b>، في الاتجاهين، وبتخلص لما الشوكتين يتقابلوا ← حلقتين. الـ Eukaryonten: <b>نقط بداية كتير</b>، وفيه مشكلة الأطراف.',
17:'<b>مشكلة الأطراف</b>: آخر Primer في الخيط التابع لما يتشال مفيش 3′ حر ← الأطراف بتقصر كل انقسام. <b>Telomere</b> = تكرارات مش بتكوّد في الأطراف (حماية). <b>Telomerase</b> بتطوّلها = <b>Reverse Transkriptase</b> = <b>RNA-abhängige DNA-Polymerase</b>. نشطة في الخلايا الجنسية والجذعية و<b>السرطان</b>؛ مش موجودة في أغلب خلايا الجسم ← الشيخوخة.',
19:'<b>PCR</b>: فصل ~94° ← ربط الـ Primer ~68° ← تطويل ~72° (بوليميريز Taq بتستحمل الحرارة).',
20:'الـ PCR محتاجة <b>بوليميريز واحدة</b> و<b>Primer من DNA</b> — من غير Helikase (الحرارة بتفصل). كل دورة = ضعف الكمية.',
21:'🩺 اختبار <b>PCR</b> لكورونا بيكبّر مادة الفيروس لحد ما تتقاس. وخلايا سرطان كتير بقت "خالدة" لأنها شغّلت الـ <b>Telomerase</b>.',
22:'★ صح: البوليميريز بتركّب على <b>3′-OH</b> الحر (6 مرات). غلط: الرائد متقطّع، الـ Ligase بتبني Okazaki، الـ Topoisomerase بتشيل Primer، الـ Telomerase بتعتمد على DNA. والـ Telomerase = <b>RNA-abhängige DNA-Polymerase</b> (4 مرات).',
}
SL={}
