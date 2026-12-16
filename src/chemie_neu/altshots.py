# Schneidet für jede Altfrage im Buch das Original aus der Altklausur (PDF) als Bild aus.
# usage: python3 altshots.py <chemie-ordner> <ausgabe-ordner>
#   <chemie-ordner>: /mnt/project-files/chemie (braucht buch/src/*.md, data/blocks.json, ../uploads/hearth/)
# Ergebnis: <ausgabe>/*.webp + <ausgabe>/map.json  {"<kapitel>|F<n>": [["HK22/23 Nr. 34", "HK22-23_34.webp"], ...]}
# Gescannte Klausuren (ohne Textebene) werden mit tesseract gelesen.
import sys, os, re, json, glob, difflib, subprocess, tempfile
import pymupdf
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
UP = os.path.join(os.path.dirname(SRC.rstrip('/')), 'uploads', 'hearth')
EX = {"HK13/14": "276f2af5", "NK13/14": "83467618", "Test14/15": "83000274", "HK14/15": "5c99224a", "NK14/15": "43abb810",
      "HK15/16": "94cd5fd4", "NK15/16": "b3e51af9", "HK16/17": "e12be5f8", "HK16/17B": "38f42637", "HK17/18": "c68d5dfa",
      "NK17/18": "27403876", "HK18/19": "0c78a52c", "NK18/19": "b3ebd2d3", "HK19/20": "d1a5dee8", "HK20/21": "e8ae8368",
      "HK21/22": "298f4a0f", "HK22/23": "eabbad90", "NK22/23": "ebc366e9", "HK23/24": "b278ec59", "HK24/25": "66ec1022",
      "NK24/25": "2e38af21", "HK25/26": "b22584cc"}
BLOCKS = json.load(open(os.path.join(SRC, 'data', 'blocks.json'), encoding='utf-8'))
os.makedirs(OUT, exist_ok=True)
norm = lambda s: re.sub(r'[^a-zäöüß0-9]+', ' ', s.lower()).strip()

def lines_of(doc, i):
    """[(y0, y1, text)] einer Seite; bei Scans über tesseract."""
    pg = doc[i]
    d = pg.get_text('dict')
    L = []
    for b in d['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t: L.append((l['bbox'][1], l['bbox'][3], t))
    if sum(len(x[2]) for x in L) > 80: return sorted(L), False
    # Scan -> OCR
    zoom = 300 / 72
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
    with tempfile.TemporaryDirectory() as td:
        png = os.path.join(td, 'p.png'); pix.save(png)
        tsv = subprocess.run(['tesseract', png, '-', '-l', 'deu', '--psm', '4', 'tsv'], capture_output=True, text=True).stdout
    rows = {}
    for r in tsv.splitlines()[1:]:
        c = r.split('\t')
        if len(c) < 12 or not c[11].strip(): continue
        k = (c[2], c[3], c[4]); top, h = int(c[7]) / zoom, int(c[9]) / zoom
        y0, y1, ws = rows.get(k, (1e9, 0, []))
        rows[k] = (min(y0, top), max(y1, top + h), ws + [c[11]])
    return sorted((a, b, ' '.join(w)) for a, b, w in rows.values()), True

HEAD_A = re.compile(r'^\s*(?:Aufgabe|Frage|Teil)\s*(\d+)\s*[:).]?')
HEAD_N = re.compile(r'^\s*(\d+)\s*[.)](?:\s*\S|\s*$)')

def heads(doc, n_expected):
    """Position (seite, y) jeder Frage 1..n, nacheinander gesucht wie in split.py."""
    allL = []
    for i in range(doc.page_count):
        L, _ = lines_of(doc, i)
        allL += [(i, a, b, t) for a, b, t in L]
    style_a = any(HEAD_A.match(t) for _, _, _, t in allL)
    pos, out, n = 0, {}, 1
    while n <= n_expected and pos < len(allL):
        hit = None
        # "Aufgabe n" hat Vorrang (Aussagenlisten "1. … 2. …" sonst verwechselbar); sonst "n." (auch gemischte Klausuren)
        for pat in ((HEAD_A, HEAD_N) if style_a else (HEAD_N,)):
            for j in range(pos, len(allL)):
                m = pat.match(allL[j][3])
                if m and int(m.group(1)) == n: hit = j; break
            if hit is not None: break
        if hit is None: n += 1; continue
        out[n] = (allL[hit][0], allL[hit][1]); pos = hit + 1; n += 1
    return out, allL

def crop(doc, a, b, path):
    """Bild von Kopf a=(seite,y) bis b (oder Seitenende); über Seitengrenze werden beide Teile untereinandergesetzt."""
    zoom = 2.0
    parts = []
    pa, ya = a
    if b and b[0] == pa:
        segs = [(pa, ya - 6, b[1] - 4)]
    else:
        h = doc[pa].rect.height
        segs = [(pa, ya - 6, h - 40)]
        if b and b[0] == pa + 1 and b[1] > 120: segs.append((pa + 1, 40, b[1] - 4))
    for p, y0, y1 in segs:
        r = doc[p].rect
        clip = pymupdf.Rect(r.x0 + 6, max(0, y0), r.x1 - 6, min(r.y1, y1))
        if clip.height < 20: continue
        pix = doc[p].get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip, colorspace=pymupdf.csGRAY)
        parts.append(Image.frombytes('L', (pix.width, pix.height), pix.samples))
    if not parts: return False
    W = max(p.width for p in parts); H = sum(p.height for p in parts) + 12 * (len(parts) - 1)
    im = Image.new('L', (W, H), 255); y = 0
    for p in parts: im.paste(p, (0, y)); y += p.height + 12
    im.save(path, 'WEBP', quality=60)
    return True

# ---- Buch: Fragen + Quellen ----
book = []
for f in sorted(glob.glob(os.path.join(SRC, 'buch', 'src', '*.md'))):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'^# الفصل\s*(\d+)', s, re.M)
    if not m: continue
    ch = int(m.group(1))
    for q in re.finditer(r'^::: q\n(.*?)^:::', s, re.S | re.M):
        body = q.group(1)
        fm = re.search(r'\*\*F(\d+)\*\*', body); sm = re.search(r'class="src">\((.*?)\)</span>', body)
        if not fm or not sm: continue
        stem = re.sub(r'<[^>]+>|\*\*|\\', ' ', re.split(r'class="src">.*?</span>', body, maxsplit=1)[-1])
        refs = [(r.group(1) + r.group(2) + r.group(3), int(r.group(4)) if r.group(4) else None, r.group(0).strip())
                for r in re.finditer(r'(HK|NK|Test)\s?(\d\d/\d\d)(B?)(?:\s*Nr\.?\s*(\d+))?', sm.group(1))]
        book.append((ch, int(fm.group(1)), stem, refs))

def guess_nr(ex, stem):
    """Nr. per Wortvergleich mit den Fragen dieser Klausur (für Quellen ohne Nr.)."""
    bl = BLOCKS.get(ex) or []
    W = [w for w in norm(stem).split() if len(w) > 3][:40]
    if len(W) < 4: return None
    sc = []
    for i, b in enumerate(bl):
        B = set(norm(b).split())
        sc.append((sum(w in B for w in W) / len(W), i + 1))
    sc.sort(reverse=True)
    if sc and sc[0][0] >= 0.6 and (len(sc) < 2 or sc[0][0] - sc[1][0] >= 0.15): return sc[0][1]
    return None

cache, res, stats = {}, {}, {'ok': 0, 'miss': 0}
for ch, fn, stem, refs in book:
    key = f'{ch}|F{fn}'
    for ex, nr, label in refs:
        if ex not in EX: stats['miss'] += 1; continue
        if nr is None:
            nr = guess_nr(ex, stem)
            if nr is None: stats['miss'] += 1; continue
            label = f'{label} Nr. {nr}'
        fname = f"{ex.replace('/', '-')}_{nr}.webp"
        path = os.path.join(OUT, fname)
        if not os.path.exists(path):
            if ex not in cache:
                p = glob.glob(os.path.join(UP, EX[ex] + '*'))[0]
                doc = pymupdf.open(p)
                cache[ex] = (doc, heads(doc, len(BLOCKS.get(ex, [])) or 45)[0])
            doc, H = cache[ex]
            if nr not in H or not crop(doc, H[nr], H.get(nr + 1), path): stats['miss'] += 1; print('miss', ex, nr, key); continue
        res.setdefault(key, []).append([label, fname]); stats['ok'] += 1
json.dump(res, open(os.path.join(OUT, 'map.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(stats, len(res), 'questions with images')
