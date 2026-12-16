# Fügt der Web-Version des Buchs einen Zurück-Link zum Medizin-Trainer und einen PDF-Knopf hinzu.
import sys
src, out = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()
h = h.replace('<title>Chemie für Mediziner</title>', '<title>Chemie neu · Medizin-Trainer</title>', 1)
css = ('<style>header a.mt{font:inherit;font-size:16px;background:rgba(255,255,255,.16);color:#fff;'
       'border-radius:10px;min-height:44px;padding:0 12px;display:inline-flex;align-items:center;'
       'text-decoration:none;white-space:nowrap}header a.mt:focus-visible{outline:2px solid #fff}'
       '@media(max-width:420px){header a.mt .tx{display:none}}</style></head>')
assert '</head>' in h
h = h.replace('</head>', css, 1)
old = '<header><button id="menu"'
assert old in h, 'header not found: web_template.html changed?'
links = ('<header><a class="mt" href="/" aria-label="رجوع لـ Medizin-Trainer">⌂<span class="tx">&nbsp;Trainer</span></a>'
         '<a class="mt" href="Chemie_Buch.pdf" target="_blank" rel="noopener" aria-label="الكتاب PDF">PDF</a>'
         '<button id="menu"')
h = h.replace(old, links, 1)
# Prüfungsmodus (quiz.js/quiz.css) einbauen
import os
d = os.path.dirname(os.path.abspath(__file__))
qcss = open(os.path.join(d, 'quiz.css'), encoding='utf-8').read()
qjs = open(os.path.join(d, 'quiz.js'), encoding='utf-8').read()
h = h.replace('</head>', '<style>' + qcss + '</style></head>', 1)
assert '</body>' in h
i = h.rfind('</body>')
h = h[:i] + '<script>' + qjs + '</script>' + h[i:]
open(out, 'w', encoding='utf-8').write(h)
print('ok', out, len(h), 'bytes')
