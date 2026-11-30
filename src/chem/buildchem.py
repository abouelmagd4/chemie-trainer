import bs4,io,base64,os,subprocess,pathlib,sys,json
from PIL import Image
N=int(sys.argv[1]); TITLE=sys.argv[2]; PDF=sys.argv[3] if len(sys.argv)>3 and sys.argv[3]!='-' else None
D=bs4.BeautifulSoup(open(f'/home/claude/chemie/pdf/parts/s{N}_de.html').read(),'html.parser')
dc=[c for c in (D.section or D).children if getattr(c,'name',None)]
css=open('/home/claude/chemie/pdf/parts/base.css').read()
F=lambda x:f'<span class="f">{x}</span>'
exec(open(f'/home/claude/medizin/chem_bi/ar{N}.py').read())   # setzt AR, SL
def img(p):
    os.makedirs(f'/tmp/L/ch{N}',exist_ok=True); f=f'/tmp/L/ch{N}/s-{p:03d}.jpg'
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
cover=f'''<section class="dua"><div class="dbox">
<div class="ay">﴿ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي ۝ وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي ۝ يَفْقَهُوا قَوْلِي ﴾</div><div class="src">[طه: ٢٥–٢٨]</div>
<div class="ay">﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾</div><div class="src">[طه: ١١٤]</div>
<div class="hd">قال رسول الله ﷺ: «مَن سَلَكَ طريقًا يَلتَمِسُ فيه عِلْمًا، سَهَّلَ اللهُ له به طريقًا إلى الجنة»</div><div class="src">رواه مسلم</div>
<div class="mot">كل صفحة بتذاكرها النهارده خطوة لقدّام… ابدأ بسم الله، وربنا معاك 💪</div>
<div class="ttl">Chemie · Stunde {N} · {TITLE}<br><small>Lernskript Deutsch + بالعربي</small></div></div></section>'''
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
open(f'/home/claude/chemie-trainer/src/chem/s{N}_bi.html','w').write(cover+part)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Chemie – Stunde {N} (DE + AR)</title><style>{css}{dark}</style></head><body>{cover}{part}</body></html>'
tmp=pathlib.Path(f'/tmp/ch{N}_bi.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(600)
    pg.pdf(path=f'/home/claude/chemie-trainer/pdf/s{N}_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template=f'<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Chemie · Stunde {N} – {TITLE} · Deutsch + بالعربي</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
