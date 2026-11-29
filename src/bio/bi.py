import bs4, copy, sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 9
B='/home/claude/medizin/bio/'
D=bs4.BeautifulSoup(open(B+f'v{N}_de.html').read(),'html.parser').section
A=bs4.BeautifulSoup(open(B+f'v{N}_ar.html').read(),'html.parser').section
f=lambda x:f'<span class="f">{x}</span>'
# aligned Arabic for lists/tables whose AR version merged items (index -> list of html strings)
FIX={9:{
7:[f'الـ {f("G-Aktin-ATP")} بيتجمع ويعمل {f("F-Aktin")} (حلزون يمين). جوه الفتيلة الـ ATP بيبقى ADP. الطرف (+) بيكبر والطرف (−) بيتفك = <b>{f("Treadmilling")}</b>.',
   f'بروتينات بتمسك الأكتين: {f("Profilin")} (بيساعد البناء)، {f("Thymosin")} (بيحجز المونومرات)، {f("Gelsolin")} (بيقطّع)، {f("CapZ")} (غطا على الطرف +، زي في الـ Z-Scheibe وطرف الزغابة)، {f("Arp2/3")} (شبكة متفرعة في الـ Lamellipodium)، {f("Fimbrin/Villin")} (حزم متوازية في الزغابة)، {f("Filamin")} (شبكات)، {f("α-Actinin")}.',
   f'<b>قشرة الخلية</b> ({f("terminal web")}): شبكة أكتين تحت الغشاء فيها <b>{f("Spektrin")}</b>. طفرة في الـ Spektrin أو الـ {f("Ankyrin")} في الكرات الحمرا ← <b>{f("Kugelzellanämie")}</b>: كرات كروية بتتكسر في الطحال ← أنيميا وصفرا.',
   f'<b>الزغابات</b> ({f("Mikrovilli")}، حوالي 2 ميكرو، قطرها 0,1): حزمة أكتين ({f("Fimbrin, Villin, Myosin I, CapZ")}) ← <b>حافة الفرشاية</b> عشان تكبّر المساحة.',
   f'<b>{f("Stereovilli/Stereozilien")}</b> (حوالي 10 ميكرو، أكتين، <b>مش بتتحرك</b>): خلايا الشعر في الودن الداخلية (استقبال)، والبربخ والقناة الدافقة (امتصاص).'],
10:[f'<b>{f("Myosin V")}</b>: بيمشي لوحده على الأكتين ← بينقل العضيات.',
    f'<b>{f("Myosin II")}</b>: 2 سلسلة تقيلة + 4 خفيفة؛ بيزق الأكتين باستهلاك ATP (<b>دورة الجسور</b>). في العضلة حوالي 300 ميوسين II بيعملوا فتيلة تخينة (15 نانو).',
    f'<b>السركومير</b> (من Z لـ Z): <b>I</b> = فاتحة، أكتين بس؛ <b>A</b> = غامقة، طول الميوسين؛ <b>H</b> = فاتحة في نص A، ميوسين بس؛ <b>M</b> = بتربط الميوسين؛ <b>Z</b> = متثبت فيها الأكتين.',
    f'في الانقباض الفتايل بتزحلق على بعض: <b>A ثابتة</b>، و<b>I وH بيقصروا</b>، والـ Z بيقربوا من بعض.',
    f'وظايف تانية للأكتين والميوسين: <b>حلقة الانقباض</b> في الـ {f("Zytokinese")}، حركة الأميبا ({f("Lamellipodium")})، تفاعل الأكروسوم؛ والليستيريا بتتحرك ببناء الأكتين.'],
13:[f'13 خيط أولي من {f("α/β-Tubulin")} بيعملوا أنبوبة <b>مجوفة</b> (قطرها 25 نانو).',
    f'الطرف (−) قاعد في الـ <b>{f("MTOC")}</b> ومتثبت بحلقة <b>{f("γ-Tubulin")}</b>. أمثلة للـ MTOC: الـ <b>{f("Centrosom")}</b>، أقطاب المغزل، الجسم القاعدي.',
    f'<b>{f("Centriol")}</b>: أسطوانة مجوفة من <b>9 تلاتيات (9×3) = 27 أنبوبة</b>، وشكلها زي العجلة. اتنين سنتريول = <b>{f("Diplosom")}</b>، جزء من السنتروسوم.',
    f'الـ Diplosom بيتضاعف في الـ <b>{f("S-Phase")}</b>، والسنتروسوم بيتقسم في الـ <b>{f("Prophase")}</b>.',
    f'النقل: <b>{f("Kinesin")}</b> ← للطرف (+) (لبرّه) = <b>{f("anterograd")}</b>. <b>{f("Dynein")}</b> ← للطرف (−) (للسنتروسوم) = <b>{f("retrograd")}</b>.',
    f'الـ {f("MAPs")} (زي <b>{f("Tau")}</b>) بتحزم الأنابيب في المحور العصبي؛ تجمّع الـ Tau بيحصل في الزهايمر.',
    f'في الـ <b>{f("Anaphase")}</b>: أنابيب الكينيتوكور بتقصر (Anaphase A، الداينين بيشد الكروموسومات للقطب)، وأنابيب القطب بتطول (Anaphase B، الكينيسين بيزق).',
    f'أدوية السرطان: <b>{f("Taxol")}</b> بيمنع <b>فك</b> الأنابيب؛ {f("Vinblastin")}، <b>{f("Colchizin")}</b>، {f("Nocodazol")} بيمنعوا <b>البناء</b> ← الانقسام بيقف.'],
16:[f'<b>الجسم القاعدي</b> (= سنتريول): <b>9×3</b>. الـ <b>{f("Axonem")}</b>: <b>9×2+2</b> (هدب بيتحرك) أو <b>9×2+0</b> (هدب أولي).',
    f'دراعات الـ <b>{f("Dynein")}</b> قاعدة على أنبوبة A وبتمسك في أنبوبة B بتاعة الزوج اللي جنبها؛ الـ {f("Nexin")} بيربط الأزواج ← الهدب بيتني (ضربة زي الكرباج). <b>الحركة معتمدة على الداينين</b>. الأهداب متغطية بغشاء الخلية.',
    f'<b>{f("Kinozilien")}</b>: 5–10 ميكرو، قطرها 0,25؛ في المجاري التنفسية وقناة فالوب (متزامنة في الصف، ومتتابعة من صف لصف). ذيل الحيوان المنوي: حوالي 50 ميكرو، 9×2+2.',
    f'<b>الهدب الأولي</b> (9×2+0، مش بيتحرك) على أغلب الخلايا = <b>أنتينا</b> (إحساس كيميائي وميكانيكي). خلايا الشعر: Stereovilli + كينوسيليوم واحد.',
    f'<b>{f("PCD")}</b>: غالباً دراعات الداينين ناقصة ← التهاب شعب مزمن، توسع شعب، عقم؛ وفي 50% <b>{f("Situs inversus")}</b> (= <b>متلازمة كارتاجنر</b>)، لأن أهداب الـ Primitivknoten (9×2+0، بتلف) هي اللي بتحدد اليمين والشمال.'],
18:[f'البناء: 2 مونومر ← ثنائي ملفوف ({f("coiled coil")}) ← 2 ثنائي عكس بعض ← رباعي ← خيوط أولية ← <b>8 خيوط أولية = فتيلة وسطية</b>. التجميع بيتنظّم بالفسفرة وإزالتها.',
    f'مفيش بروتينات محركة ولا نقل ولا قطبية ← وظيفتها <b>قوة الشد</b>. الـ <b>{f("Plektin")}</b> بيربط الأنواع التلاتة.'],
24:[f'الوصلة الثابتة ليها 3 أجزاء: فتيلة – لوحة لاصقة ({f("Plaque")}) – <b>بروتين عابر للغشاء</b>.',
    f'<b>{f("Cadherine")}</b>: خلية–خلية، بيمسك في نفس نوعه ({f("homophil")})، <b>محتاج كالسيوم</b>. <b>{f("Integrine")}</b>: خلية–مادة، بيمسك نوع تاني، بيربط لامينين وفيبرونكتين وكولاجين IV. <b>{f("Selektine")}</b>: محتاجة كالسيوم، بتمسك سكر (خلايا الدم ↔ البطانة). الـ {f("CAMs")}: مش محتاجة كالسيوم.',
    f'<b>{f("Gap Junction")}</b>: 6 كونيكسين = {f("Connexon")} (نص قناة)، 2 كونيكسون = قناة (حوالي 1,5 نانو). المسافة 2–3 نانو. بتعدي لحد <b>1500 دالتون</b> (أيونات، سكر، أحماض أمينية، cAMP – <b>مفيش جزيئات كبيرة</b>). مشبك كهربي في القلب، وتغذية خلايا العظم. بتقفل لو الـ pH وطي أو الكالسيوم عِلي (حماية لما خلية تموت).',
    f'<b>{f("Tight Junction")}</b>: الـ Claudin والـ Occludin بيبرشموا الأغشية في بعض؛ المسافة <b>2–5 نانو</b>. وظايفها: حاجز (قوته بتختلف من طلائي لطلائي!)، <b>القطبية</b> (حد بين القمة والقاعدة)، قنيوات الصفرا.',
    f'مجمع الوصلات من فوق لتحت: Zonula occludens (2–5 نانو) ← Zonula adhaerens (15–25) ← Macula adhaerens (20–35). <b>مفيش Gap Junctions</b>.',
    f'الأقراص البينية في القلب ({f("Glanzstreifen")}): Gap Junctions + Fasciae adhaerentes + Maculae adhaerentes.',
    f'<b>{f("Epidermolysis bullosa junctionalis")}</b>: الـ Hemidesmosomen بايظة ← فقاقيع في الجلد.'],
},}
TFIX={9:{23:[['الوصلة','النوع','البروتين','الفتيلة'],
 ['Zonula occludens','قفل','Claudin, Occludin','–'],
 ['Zonula adhaerens (حزام)','خلية–خلية','Cadherin','أكتين'],
 ['Fascia adhaerens (شريط)','خلية–خلية (القلب)','Cadherin','أكتين'],
 ['Punctum adhaerens (نقطة)','خلية–خلية (أشواك التغصنات)','Cadherin','أكتين'],
 ['Macula adhaerens (Desmosom)','خلية–خلية','Desmoglein, Desmocollin + Desmoplakin','فتايل وسطية'],
 ['Fokalkontakt','خلية–مادة','Integrin','أكتين'],
 ['Hemidesmosom','خلية–Basallamina','Integrin α6β4','فتايل وسطية'],
 ['Gap Junction','تواصل','Connexine','–']]}}
fix=FIX.get(N,{}); tfix=TFIX.get(N,{})
dc=[c for c in D.children if getattr(c,'name',None)]; ac=[c for c in A.children if getattr(c,'name',None)]
assert len(dc)==len(ac)
out=[]
def arwrap(inner,tag='div',cls='arl'): return f'<{tag} class="{cls}" dir="rtl">{inner}</{tag}>'
def inner(t): return ''.join(str(x) for x in t.contents)
def pair_items(d,a_items):
    dl=d.find_all('li',recursive=False) if d.name in('ul','ol') else d.find_all('li')
    s=''
    for i,li in enumerate(dl):
        s+=str(li)
        if i<len(a_items): s+=f'<li class="arl" dir="rtl">{a_items[i]}</li>'
    return s
for i,(d,a) in enumerate(zip(dc,ac)):
    cls=(d.get('class') or [''])[0]
    if d.name=='div' and cls=='head':
        out.append(str(d)); continue
    if d.name in('h2','h3'):
        out.append(str(d)); out.append(arwrap(inner(a),'p','arh')); continue
    if d.name=='figure':
        cap=a.find('figcaption'); out.append(str(d).replace('</figure>',(arwrap(inner(cap),'div','arcap') if cap else '')+'</figure>')); continue
    if d.name=='table':
        drows=d.find_all('tr'); arows=a.find_all('tr')
        if i in tfix: arows=[f'<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in tfix[i]]
        else: arows=[str(r) for r in arows]
        assert len(drows)==len(arows),(i,len(drows),len(arows))
        rows=''
        for dr,ar in zip(drows,arows):
            ar=bs4.BeautifulSoup(ar,'html.parser').tr
            ar.name='tr'; ar['class']='artr'
            for th in ar.find_all('th'): th.name='td'
            rows+=str(dr)+str(ar)
        t=copy.copy(d); t.clear(); out.append(str(t).replace('></table>','>'+rows+'</table>')); continue
    if d.name=='ul' or (d.name=='div' and cls=='vor'):
        a_items=fix.get(i) or [inner(li) for li in a.find_all('li')]
        assert len(a_items)==len(d.find_all('li')),(i,len(a_items),len(d.find_all('li')))
        if d.name=='ul':
            out.append(f'<ul>{pair_items(d,a_items)}</ul>')
        else:
            dd=copy.copy(d); ul=dd.find('ul'); 
            new=bs4.BeautifulSoup(f'<ul>{pair_items(ul,a_items)}</ul>','html.parser').ul; ul.replace_with(new); out.append(str(dd))
        continue
    if d.name=='div' and 'box' in (d.get('class') or []):
        dli=d.find_all('li'); ali=a.find_all('li')
        if dli and len(dli)==len(ali):
            dd=copy.copy(d); ul=dd.find('ul')
            new=bs4.BeautifulSoup(f'<ul>{pair_items(ul,[inner(x) for x in ali])}</ul>','html.parser').ul; ul.replace_with(new); out.append(str(dd))
        else:
            dd=copy.copy(d); tt=a.find(class_='tt')
            ac2=copy.copy(a); 
            if ac2.find(class_='tt'): ac2.find(class_='tt').decompose()
            out.append(str(dd).rsplit('</div>',1)[0]+arwrap(inner(ac2))+'</div>')
        continue
    if d.name=='p':
        out.append(str(d)); out.append(arwrap(inner(a),'p')); continue
    raise SystemExit(f'unhandled {i} {d.name} {cls}')
html='<section class="part bi">'+''.join(out)+'</section>'
open(B+f'v{N}_bi.html','w').write(html)
print('ok',len(html))
