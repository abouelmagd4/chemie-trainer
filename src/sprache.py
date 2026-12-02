# Gemeinsamer Sprachblock für alle DE+AR-Skripte:
# „Sprache für Klinik & Prüfung“ – Schlüsselwörter + Sätze, die man als Arzt benutzt.
import re
SP_CSS='''
.spr{break-before:page;page-break-before:always}
.spr .sph{background:linear-gradient(135deg,#1b2a6b,#123c4a);border:1.5px solid #f2b544;border-radius:4mm;padding:4mm 5mm;margin-bottom:5mm}
.spr .sph b{font:700 16pt Inter,sans-serif;color:#f2b544}.spr .sph p{margin:1.5mm 0 0;color:#cfd6ff;font-size:10pt}
.spr .sph .a{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:12.5pt;color:#f6e7bd;margin-top:2mm}
.spr h3.sp{color:#f2b544!important;font:700 12pt Inter,sans-serif;margin:5mm 0 2mm;border-bottom:1px solid #33407a;padding-bottom:1mm}
table.voc{width:100%;border-collapse:collapse;font-size:9.6pt}table.voc td{padding:1.4mm 2mm;border-bottom:1px solid #2c3770;vertical-align:top}
table.voc td.w{color:#ffe08a;font-weight:600;width:38%}table.voc td.d{color:#cfd6ff;width:30%}table.voc td.a{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:11.5pt;color:#f6e7bd}
table.voc tr{break-inside:avoid}
.ss{display:flex;gap:3mm;padding:2.4mm 0;border-bottom:1px solid #2c3770;break-inside:avoid}
.ss .n{flex:0 0 7mm;height:7mm;border-radius:50%;background:#f2b544;color:#0f1633;font:700 9pt Inter;display:flex;align-items:center;justify-content:center;margin-top:.5mm}
.ss .tx{flex:1}.ss .de{font-size:10.6pt;color:#e8ecff;line-height:1.45}.ss .de b{color:#ffe08a}
.ss .tag{display:inline-block;font:600 7.5pt Inter;color:#0f1633;background:#9fb4ff;border-radius:99px;padding:.3mm 2mm;margin-right:1.5mm;vertical-align:1px}
.ss .tag.k{background:#5fd08f}.ss .tag.p{background:#f2b544}.ss .tag.c{background:#c9a7ff}
.ss .ar{direction:rtl;text-align:right;font-family:Amiri,serif;font-size:11.5pt;color:#f6e7bd;margin-top:.8mm;line-height:1.6}
.sptip{margin-top:5mm;direction:rtl;text-align:right;font-family:Amiri,serif;font-size:12pt;line-height:1.85;color:#f6e7bd;background:#231f1a;border-right:3.5px solid #f2b544;border-radius:2.5mm;padding:3mm 4.5mm}
'''
TAG={'k':('k','🩺 Klinik'),'p':('p','🎓 Prüfung'),'c':('c','👨‍⚕️ Kollegen'),'pa':('','🗣️ Patient')}
LT='A-Za-zÄÖÜäöüß0-9₀-₉⁺⁻'
_r=re.compile(rf"-?[{LT}][{LT}.\-/]*(?: ?[.,]? ?-?[{LT}][{LT}.\-/]*)*")
def _w(t):
    parts=re.split(r'(<[^>]+>)',t); out=[]
    for p in parts: out.append(p if p.startswith('<') else _r.sub(lambda m:f'<bdi style="direction:ltr;unicode-bidi:isolate;font-family:Inter,sans-serif;font-size:9.6pt">{m.group(0)}</bdi>',p))
    return ''.join(out)
def sprache(thema,V,S,tip=None):
    """V: [(Wort mit Artikel/Plural, kurze dt. Erklärung, arabisch)], S: [(tag, deutscher Satz, arabisch)]"""
    voc=''.join(f'<tr><td class="w">{w}</td><td class="d">{d}</td><td class="a">{_w(a)}</td></tr>' for w,d,a in V)
    ss=''.join(f'<div class="ss"><div class="n">{i+1}</div><div class="tx"><div class="de"><span class="tag {TAG[t][0]}">{TAG[t][1]}</span>{de}</div><div class="ar">{_w(ar)}</div></div></div>' for i,(t,de,ar) in enumerate(S))
    tp=tip or 'اقرا كل جملة بصوت عالي ٣ مرات، وبعدين غطّي الألماني وحاول تقولها من العربي. الجمل دي معمولة من كلمات المحاضرة نفسها، فهتنفعك في الامتحان الشفوي والـ Famulatur والكلام مع الدكاترة.'
    return f'''<section class="part bi spr"><div class="sph"><b>🗣️ Sprache für Klinik & Prüfung</b><p>{thema} – die wichtigsten Fachwörter und Sätze, die du als Ärztin/Arzt wirklich benutzt.</p><div class="a">قسم اللغة: أهم الكلمات والجمل من المحاضرة دي، عشان تتكلم زي الدكتور في الكلينيك والامتحان.</div></div>
<h3 class="sp">📌 Schlüsselwörter</h3><table class="voc">{voc}</table>
<h3 class="sp">💬 Sätze für Klinik, Prüfung & Kollegen</h3>{ss}
<div class="sptip">{tp}</div></section>'''
import os
def sp_block(key):
    f=f'/home/claude/medizin/sp/{key}.py'
    if not os.path.exists(f): return ''
    g={}; exec(open(f).read(),g)
    return sprache(g['THEMA'],g['V'],g['S'],g.get('TIP'))
