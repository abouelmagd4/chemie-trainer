TITLE='Transkription I'
GRT='Wie wird aus einem Gen eine RNA-Kopie?'
PDF=None
MOT='النسخ = تصوير صفحة من الكتاب. احفظ الـ Polymerases 1-2-3 والـ Operons وخلصت 📄'
GR=[
('<h3>1. Die DNA bleibt im Tresor</h3>Die DNA ist das wertvolle Original und bleibt im Zellkern. Für die Arbeit macht die Zelle eine <b>Arbeitskopie</b> eines Gens aus <b>RNA</b>. Dieses Abschreiben heißt <b>Transkription</b>.',
 'الـ DNA = الأصل الغالي وبيفضل في النواة (الخزنة). للشغل الخلية بتعمل <b>نسخة عمل</b> من جين واحد من <b>RNA</b>. النسخ ده اسمه <b>Transkription</b> — زي ما تصوّر صفحة من كتاب بدل ما تاخد الكتاب.'),
('<h3>2. RNA ist fast wie DNA</h3>RNA hat <b>Ribose</b> statt Desoxyribose und <b>Uracil (U)</b> statt Thymin. Sie ist meist <b>einzelsträngig</b>. Gegenüber von A in der DNA wird in der RNA ein <b>U</b> eingebaut.',
 'الـ RNA شبه الـ DNA بس: <b>Ribose</b> بدل Desoxyribose، و<b>Uracil (U)</b> بدل Thymin، وغالبًا <b>خيط واحد</b>. قصاد A في الـ DNA بيتحط <b>U</b> في الـ RNA.'),
('<h3>3. Nicht jedes Gen ist immer an</h3>Eine Leberzelle braucht andere Proteine als eine Hautzelle, obwohl beide dieselbe DNA haben. Darum werden Gene <b>an- und ausgeschaltet</b> – über Schalter auf der DNA (<b>Promotor, Operator, Enhancer</b>) und Proteine, die dort binden.',
 'خلية الكبد محتاجة بروتينات غير خلية الجلد مع إن الـ DNA واحد. عشان كده الجينات بتتفتح وتتقفل — بمفاتيح على الـ DNA (<b>Promotor، Operator، Enhancer</b>) وبروتينات بتقعد عليها.'),
]
AR={
1:'افتكر: DNA ← RNA ← بروتين، ورابطة Phosphodiester، والتخليق دايمًا 5′←3′. الجين = قطعة DNA فيها معلومة.',
4:'الفرق: السكر (Desoxyribose ↔ <b>Ribose</b>)، القاعدة (T ↔ <b>U</b>)، الشكل (مزدوج ↔ غالبًا مفرد وبيتطبّق).',
5:'<b>Transkriptom</b> = كل الـ RNA في الخلية في لحظة معينة — بيبيّن أنهي جينات شغّالة.',
7:'أنواع الـ RNA: <b>rRNA</b> (80–85%، الريبوسوم) · <b>tRNA</b> (15–20%، بتجيب الأحماض الأمينية) · <b>mRNA</b> (~1%، الوصفة؛ أولها hnRNA) · صغيرة: snRNA (Splicing)، snoRNA، miRNA (تنظيم).',
8:'احفظ: <b>4% بس</b> من الـ RNA بيكوّد بروتين، والـ 96% مش بيكوّد.',
10:'الـ RNA-Polymerase: فيها Helikase لوحدها، <b>مش محتاجة Primer</b>، و<b>مفيش تصحيح أخطاء</b>، وأبطأ من التضاعف.',
11:'<b>Pol I</b> ← rRNA (في النوية) · <b>Pol II</b> ← <b>hnRNA/mRNA</b> · <b>Pol III</b> ← <b>tRNA</b> و 5S-rRNA و snRNA · والميتوكوندريا ليها بوليميريز خاصة.',
12:'حيلة: <b>1-2-3 = R-M-T</b> (rRNA، mRNA، tRNA).',
14:'<b>الجين</b> = Promotor (بداية) + الإطار المفتوح + Terminator (نهاية). <b>Operon</b> (بكتيريا) = كذا جين تحت <b>Promotor واحد</b> + <b>Operator</b> (المفتاح) + جين منظّم ← mRNA <b>polycistronisch</b>.',
15:'<b>lac-Operon</b> = <b>Substratinduktion</b>: بيشتغل لما اللاكتوز موجود والجلوكوز قليل. <b>trp-Operon</b> = <b>Produkthemmung</b>: بيقف لما التريبتوفان كتير (التريبتوفان بينشّط الـ Repressor).',
16:'جلوكوز كتير + لاكتوز ← نسخ <b>ضعيف</b>. جلوكوز قليل + لاكتوز كتير ← <b>cAMP</b> يعلى ويمسك <b>CRP</b> ← نسخ <b>قوي</b>.',
18:'Promotor الـ Eukaryonten: <b>basal</b> (~40 bp: <b>TATA-Box</b> — هنا بتقعد عوامل النسخ و Pol II) · <b>proximal</b> (~200 bp: <b>CAAT-Box</b>) · <b>distal</b> (آلاف bp: <b>Enhancer</b> يقوّي، <b>Silencer</b> يضعف، Insulator).',
19:'البداية محتاجة <b>Transkriptionsfaktoren</b>، والـ Enhancer البعيد بيوصل بـ <b>DNA-Looping</b> (الـ DNA بيتني). Eukaryonten: mRNA <b>monocistronisch</b>.',
20:'⚠️ فخّ: الـ <b>Enhancer</b> = قطعة <b>DNA</b> مش بروتين. اللي بيقعد عليها هي عوامل النسخ.',
21:'🩺 سم فطر <b>Amanita</b> (α-Amanitin) بيوقف <b>Pol II</b> ← مفيش mRNA ← فشل كبدي. والـ <b>Rifampicin</b> بيوقف بوليميريز البكتيريا بس.',
22:'★ صح: الـ Cap على 5′ (5 مرات). غلط: الـ Enhancer عامل نسخ، Pol III بتعمل hnRNA، الخيطين بيتقروا. lac = تحفيز بالمادة، trp = تثبيط بالمنتج.',
}
SL={}
