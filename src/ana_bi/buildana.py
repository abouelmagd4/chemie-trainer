import bs4,io,base64,os,subprocess,pathlib,sys,re
from PIL import Image
sys.path.insert(0,'/home/claude/medizin'); from sprache import sp_block,SP_CSS,_w
N=int(sys.argv[1])
R='/home/claude/chemie-trainer'
D=bs4.BeautifulSoup(open(f'{R}/src/ana/v{N}_de.html').read(),'html.parser')
dc=[c for c in (D.section or D).children if getattr(c,'name',None)]
css=open('/home/claude/chemie/pdf/parts/base.css').read()
F=lambda x:f'<span class="f">{x}</span>'
G={'F':F}; exec(open(f'/home/claude/medizin/ana/a{N}.py').read(),G)
TITLE=G['TITLE']; PDF=G.get('PDF'); AR=G.get('AR',{}); SL=G.get('SL',{}); CAP=G.get('CAP',{}); GR=G['GR']
def img(p,pdf=None):
    pdf=pdf or PDF; key=re.sub(r'\W','',os.path.basename(pdf))[:20]
    os.makedirs(f'/tmp/L/ana{N}',exist_ok=True); f=f'/tmp/L/ana{N}/{key}-{p:03d}.jpg'
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r','110','-jpeg','-f',str(p),'-l',str(p),'-singlefile',pdf,f[:-4]],check=True)
    im=Image.open(f).convert('RGB'); W,H=im.size; im=im.crop((0,0,W,int(H*0.96))); im.thumbnail((1000,1000))
    b=io.BytesIO(); im.save(b,'JPEG',quality=72,optimize=True); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def fig(items):
    cells=''.join(f'<div class="sc"><img src="{img(it[0], it[3] if len(it)>3 else None)}"><div class="cde">👉 {it[1]} <span>(Folie {it[0]})</span></div><div class="car" dir="rtl">{_w(it[2])}</div></div>' for it in items)
    return f'<figure class="slide{" one" if len(items)==1 else ""}">{cells}</figure>'
def arbox(t): return f'<div class="arn" dir="rtl"><span class="ari">بالعربي</span>{_w(t)}</div>'
out=[]
for i,c in enumerate(dc):
    if c.name=='div' and 'ssrc' in (c.get('class') or []): continue
    if c.name=='figure' and 'slide' in (c.get('class') or []):   # alte Folienbilder im neuen Rahmen
        imgs=c.find_all('img'); caps=[re.sub(r'\s+',' ',x.get_text(' ')).strip() for x in c.find_all('figcaption')] or [re.sub(r'\s+',' ',c.get_text(' ')).strip()]
        ar=CAP.get(i,'')
        cells=''.join(f'<div class="sc"><img src="{im.get("src")}"><div class="cde">👉 {caps[k] if k<len(caps) else ""}</div>{f"<div class=car dir=rtl>{_w(ar)}</div>" if (ar and k==len(imgs)-1) else ""}</div>' for k,im in enumerate(imgs))
        out.append(f'<figure class="slide{" one" if len(imgs)==1 else ""}">{cells}</figure>'); continue
    out.append(str(c))
    if i in AR: out.append(arbox(AR[i]))
    if i in SL: out.append(fig(SL[i]))
cover=f'''<section class="dua"><div class="dbox">
<div class="ay">﴿ رَبِّ اشْرَحْ لِي صَدْرِي ۝ وَيَسِّرْ لِي أَمْرِي ۝ وَاحْلُلْ عُقْدَةً مِّن لِّسَانِي ۝ يَفْقَهُوا قَوْلِي ﴾</div><div class="src">[طه: ٢٥–٢٨]</div>
<div class="ay">﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾</div><div class="src">[طه: ١١٤]</div>
<div class="hd">قال رسول الله ﷺ: «مَن سَلَكَ طريقًا يَلتَمِسُ فيه عِلْمًا، سَهَّلَ اللهُ له به طريقًا إلى الجنة»</div><div class="src">رواه مسلم</div>
<div class="mot">{G.get('MOT','افهم الأساس الأول، والباقي هيمشي لوحده… بسم الله 💪')}</div>
<div class="ttl">Anatomie I · Vorlesung {N} · {TITLE}<br><small>Lernskript Deutsch + بالعربي · Grundlagen · Folien · Sprache</small></div></div></section>'''
gr='<section class="part bi grs">'+'<div class="head pre"><div class="el"><small>Grundlagen</small><b>0</b></div><div><span class="lang">GANZ VON VORN · DEUTSCH + ARABISCH</span><h1>Erst die Basis: '+G.get('GRT',TITLE)+'</h1><p>Für alle, die noch gar nichts darüber wissen.</p></div></div>'
for de,ar in GR: gr+=f'<div class="gr">{de}</div>'+f'<div class="tr" dir="rtl">{_w(ar)}</div>'
gr+='</section>'
bc=open('/home/claude/medizin/chem_bi/buildchem.py').read(); dark=re.search(r"dark='''(.*?)'''",bc,re.S).group(1)
dark+=SP_CSS+'''
.grs .gr{font-size:10.6pt;line-height:1.55;margin:3mm 0 1mm}.grs .gr b{color:#ffe08a}.grs .gr h3{margin:5mm 0 1mm}
.tr{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:12pt;line-height:1.85;color:#e9dcc0;border-right:3px solid #5b6bb0;padding:.5mm 3mm 1mm;margin:0 0 3mm;background:rgba(91,107,176,.08);border-radius:1.5mm}.tr b{color:#f2b544}
.box.falle{border-color:#ff7a6b!important}
.head{break-after:avoid}h2,h3{break-after:avoid}
'''
part='<section class="part bi" style="break-before:page">'+''.join(out)+'</section>'+sp_block(f'ana{N}')
open(f'{R}/src/ana/v{N}_bi.html','w').write(cover+gr+part)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Anatomie – Vorlesung {N} (DE + AR)</title><style>{css}{dark}</style></head><body>{cover}{gr}{part}</body></html>'
tmp=pathlib.Path(f'/tmp/ana{N}_bi.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(800)
    pg.pdf(path=f'{R}/pdf/ana/v{N}_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template=f'<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Anatomie I · Vorlesung {N} – {TITLE} · Deutsch + بالعربي</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
