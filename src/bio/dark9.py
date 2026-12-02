# Bio VL9 (Zellbiologie II) im neuen dunklen Stil + Sprachteil
import re,pathlib,sys
sys.path.insert(0,'/home/claude/medizin'); from sprache import sp_block,SP_CSS
N=9; R='/home/claude/chemie-trainer'
body=open('/home/claude/medizin/bio/v9_bi.html').read()
css=open('/home/claude/chemie/pdf/parts/base.css').read()
b8=open('/home/claude/medizin/bio/b8/build8.py').read()
dark=re.search(r"dark='''(.*?)'''",b8,re.S).group(1)
cover=re.search(r"cover='''(.*?)'''",b8,re.S).group(1).replace('Vorlesung 8 · Zellbiologie I','Vorlesung 9 · Zellbiologie II')
fix='''
.arl,.arh,.arcap{direction:rtl;text-align:right;font-family:Amiri,serif!important;color:#f6e7bd!important}
li.arl{list-style:none;font-size:12pt;line-height:1.8;background:#231f1a;border-right:3px solid #f2b544;border-radius:2mm;padding:1mm 3.5mm;margin:1mm 0 2.5mm}
p.arh{font-size:13pt;color:#f2c96a!important;margin:-2mm 0 3mm}
[style*="color:#5a6478"],[style*="color:#8a93a5"],[style*="color:#9aa1b0"]{color:#b8c2ee!important}
[style*="color:#6b5a99"]{color:#f6e7bd!important}
[style*="color:#1b2a6b"]{color:#f2b544!important}
[style*="color:#3a3a3a"]{color:#f6e7bd!important}
[style*="background:#fff8e1"]{background:#231f1a!important;border-color:#f2b544!important}
[style*="background:#fff;"],[style*="background:#f3f5fc"],[style*="background:#f4f5f8"]{background:#1b2550!important;border-color:#33407a!important}
[style*="border:1px solid #e3e6ee"]{border-color:#33407a!important}
figure.slide>div{background:#151d45;border:1px solid #33407a;border-radius:3mm;padding:2.5mm}
[style*="color:#b3261e"]{color:#ff8a7a!important}[style*="color:#1b7f3a"]{color:#6fe39f!important}
figure[data-fig] svg{background:#f4f6ff;border-radius:3mm}
'''
part=body+sp_block('bio9')
open(f'{R}/src/bio/v9_bi.html','w').write(cover+part)
html=f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Biologie – Vorlesung 9 (DE + AR)</title><style>{css}{dark}{fix}{SP_CSS}</style></head><body>{cover}{part}</body></html>'
tmp=pathlib.Path('/tmp/bio9_bi.html'); tmp.write_text(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(); pg.goto('file://'+str(tmp)); pg.wait_for_timeout(800)
    pg.pdf(path=f'{R}/pdf/bio/v9_bi.pdf',format="A4",print_background=True,display_header_footer=True,header_template="<span></span>",margin={'top':'14mm','bottom':'16mm','left':'15mm','right':'15mm'},
      footer_template='<div style="width:100%;font:8px Inter,sans-serif;color:#9aa6d6;padding:0 15mm;display:flex;justify-content:space-between;-webkit-print-color-adjust:exact"><span>Biologie · Vorlesung 9 – Zellbiologie II · Deutsch + بالعربي</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    b.close()
print('ok')
