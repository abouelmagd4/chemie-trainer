# SVG-Abbildungen für die Lernskripte (eigene Zeichnungen)
F='font-family="Inter,DejaVu Sans,sans-serif"'
INK='#2f3a4f'; BLUE='#3b6fb6'; RED='#c8453b'; GREEN='#3d9b6a'; ORANGE='#e08a2c'; PURPLE='#7a5bb0'
CELL='#fbe3d2'; NUC='#8a6fb3'; GRAY='#8a93a5'

def svg(w,h,body):
    return f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:{min(w,680)}px" xmlns="http://www.w3.org/2000/svg" {F} font-size="12">{body}</svg>'

def t(x,y,s,size=12,anchor='middle',fill=INK,weight='normal'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{s}</text>'

def person(cx,top,col=INK):
    # einfache Figur von vorne
    return (f'<circle cx="{cx}" cy="{top+14}" r="13" fill="#fff" stroke="{col}" stroke-width="2"/>'
            f'<rect x="{cx-18}" y="{top+30}" width="36" height="62" rx="9" fill="#fff" stroke="{col}" stroke-width="2"/>'
            f'<line x1="{cx-18}" y1="{top+36}" x2="{cx-36}" y2="{top+92}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
            f'<line x1="{cx+18}" y1="{top+36}" x2="{cx+36}" y2="{top+92}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
            f'<line x1="{cx-9}" y1="{top+92}" x2="{cx-12}" y2="{top+156}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
            f'<line x1="{cx+9}" y1="{top+92}" x2="{cx+12}" y2="{top+156}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>')

ARROW='<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>'
def arr(x1,y1,x2,y2,col=INK,both=False,w=2,dash=''):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    s=' marker-start="url(#ah)"' if both else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{d}{s} marker-end="url(#ah)"/>'

# ---------- Anatomie ----------
def achsen():
    b=ARROW
    cols=[(110,'Longitudinalachse','(Vertikal-/Längsachse)','Rotation','Innen-/Außenrotation','in der Transversalebene',RED),
          (340,'Sagittalachse','(von vorne nach hinten)','Abduktion / Adduktion','Abspreizen / Heranführen','in der Frontalebene',BLUE),
          (570,'Transversalachse','(von links nach rechts)','Flexion / Extension','Beugen / Strecken','in der Sagittalebene',GREEN)]
    for cx,n,n2,mv,mv2,pl,c in cols:
        b+=f'<rect x="{cx-105}" y="8" width="210" height="300" rx="12" fill="#f7f8fb" stroke="#e1e5ee"/>'
        b+=t(cx,30,n,13,fill=c,weight='bold')+t(cx,46,n2,10.5,fill=GRAY)
        b+=person(cx,60)
        if c==RED:
            b+=f'<line x1="{cx}" y1="52" x2="{cx}" y2="232" stroke="{c}" stroke-width="2.5" stroke-dasharray="6 4"/>'
            b+=f'<path d="M{cx-26},{196} A26 8 0 1 0 {cx+26},{196}" fill="none" stroke="{c}" stroke-width="2" marker-end="url(#ah)"/>'
        elif c==BLUE:
            b+=f'<circle cx="{cx+18}" cy="98" r="7" fill="#fff" stroke="{c}" stroke-width="2.5"/><circle cx="{cx+18}" cy="98" r="2.2" fill="{c}"/>'
            b+=f'<path d="M{cx+40},{150} A52 52 0 0 0 {cx+70},{104}" fill="none" stroke="{c}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>'
            b+=t(cx-62,92,'Achse zeigt',9.5,fill=c)+t(cx-62,104,'auf dich ⊙',9.5,fill=c)
        else:
            b+=f'<line x1="{cx-80}" y1="152" x2="{cx+80}" y2="152" stroke="{c}" stroke-width="2.5" stroke-dasharray="6 4"/>'
            b+=f'<path d="M{cx+54},{186} A30 30 0 0 0 {cx+54},{126}" fill="none" stroke="{c}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>'
        b+=t(cx,256,mv,13,weight='bold')+t(cx,273,mv2,11,fill=GRAY)+t(cx,294,'Bewegung '+pl,10.5,fill=c)
    return svg(680,316,b)

def lage():
    b=ARROW+person(170,40)
    b+=arr(170,36,170,8,RED)+t(200,18,'kranial / superior',12,'start',RED)
    b+=arr(170,200,170,232,RED)+t(200,230,'kaudal / inferior',12,'start',RED)
    b+=f'<line x1="170" y1="40" x2="170" y2="198" stroke="{GRAY}" stroke-dasharray="3 3"/>'+t(170,250,'Medianebene',10,fill=GRAY)
    b+=arr(112,165,150,165,BLUE)+t(106,169,'medial',12,'end',BLUE)
    b+=arr(190,165,232,165,BLUE)+t(238,169,'lateral',12,'start',BLUE)
    b+=f'<circle cx="150" cy="84" r="5" fill="{GREEN}"/>'+t(90,72,'proximal',12,'end',GREEN)
    b+=f'<line x1="95" y1="70" x2="145" y2="83" stroke="{GREEN}"/>'
    b+=f'<circle cx="136" cy="128" r="5" fill="{ORANGE}"/>'+t(90,150,'distal',12,'end',ORANGE)
    b+=f'<line x1="95" y1="146" x2="131" y2="130" stroke="{ORANGE}"/>'
    # Seitenansicht
    x=470
    b+=f'<circle cx="{x}" cy="54" r="13" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="{x-14}" y="70" width="28" height="62" rx="9" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b+=f'<line x1="{x}" y1="132" x2="{x-2}" y2="196" stroke="{INK}" stroke-width="2"/><line x1="{x+4}" y1="132" x2="{x+8}" y2="196" stroke="{INK}" stroke-width="2"/>'
    b+=f'<path d="M{x+13},52 l8,3 -8,3" fill="none" stroke="{INK}" stroke-width="2"/>'
    b+=arr(x+22,100,x+70,100,PURPLE)+t(x+74,96,'ventral',12,'start',PURPLE)+t(x+74,111,'(anterior, vorne)',10,'start',GRAY)
    b+=arr(x-22,100,x-70,100,PURPLE)+t(x-74,96,'dorsal',12,'end',PURPLE)+t(x-74,111,'(posterior, hinten)',10,'end',GRAY)
    b+=t(x,226,'Seitenansicht',11,fill=GRAY)+t(170,272,'proximal = nah am Rumpf · distal = weg vom Rumpf',11,fill=INK)
    b+=t(470,250,'Hand: palmar · Fuß: plantar (Sohle)',11,fill=GRAY)
    return svg(640,284,b)

def cellrow(x,y,n,w,h,col=CELL,nuc=NUC,nr=None):
    s=''
    for i in range(n):
        s+=f'<rect x="{x+i*w}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="1.2"/>'
        r=nr or min(w,h)*0.22
        s+=f'<ellipse cx="{x+i*w+w/2}" cy="{y+h*0.55}" rx="{r}" ry="{r*(0.6 if h<w*0.6 else 1)}" fill="{nuc}"/>'
    return s

def anpassung():
    b=''
    items=[('normal',3,30,40,CELL,INK,'Ausgang'),('Hypertrophie',3,44,56,CELL,RED,'Zellen größer'),('Hyperplasie',6,30,40,CELL,BLUE,'Zellen mehr'),
           ('Atrophie',3,20,28,CELL,GRAY,'Zellen kleiner'),('Metaplasie',3,30,20,'#d8ecf7',GREEN,'andere Zellart')]
    x=10
    for name,n,w,h,c,col,sub in items:
        tot=n*w; cx=x+tot/2 if n<6 else x+tot/2
        base=110
        b+=cellrow(x,base-h,n,w,h,c)
        b+=f'<line x1="{x-4}" y1="{base}" x2="{x+tot+4}" y2="{base}" stroke="{INK}" stroke-width="2"/>'
        b+=t(x+tot/2,132,name,12.5,fill=col,weight='bold')+t(x+tot/2,148,sub,10.5,fill=GRAY)
        x+=tot+34
    return svg(x-20,160,b)

def epithel():
    b=''
    def panel(px,py,title,ex,draw):
        return (f'<rect x="{px}" y="{py}" width="200" height="150" rx="10" fill="#f7f8fb" stroke="#e1e5ee"/>'+draw(px+20,py+102)
                +f'<line x1="{px+14}" y1="{py+104}" x2="{px+186}" y2="{py+104}" stroke="{RED}" stroke-width="3"/>'
                +t(px+100,py+122,title,11.5,weight='bold')+t(px+100,py+138,ex,10,fill=GRAY))
    def platt(x,y): return cellrow(x,y-12,4,40,12)
    def kub(x,y): return cellrow(x,y-36,4,40,36)
    def hoch(x,y):
        s=cellrow(x,y-70,5,32,70)
        return s+''.join(f'<line x1="{x+i*4+2}" y1="{y-70}" x2="{x+i*4+2}" y2="{y-76}" stroke="{INK}" stroke-width="0.8"/>' for i in range(40))
    def mehrreihig(x,y):
        s=''
        for i in range(4):
            s+=f'<polygon points="{x+i*40},{y} {x+i*40+40},{y} {x+i*40+40},{y-72} {x+i*40},{y-72}" fill="{CELL}" stroke="{INK}" stroke-width="1.2"/>'
            s+=f'<ellipse cx="{x+i*40+20}" cy="{y-48}" rx="6" ry="8" fill="{NUC}"/>'
        for i in range(4):
            s+=f'<path d="M{x+i*40+30},{y} l10,-26 l10,26 z" fill="#f3d0bb" stroke="{INK}" stroke-width="1"/><circle cx="{x+i*40+40}" cy="{y-9}" r="4.5" fill="{NUC}"/>'
        s+=''.join(f'<line x1="{x+i*3.2+1}" y1="{y-72}" x2="{x+i*3.2+3}" y2="{y-84}" stroke="{GREEN}" stroke-width="1"/>' for i in range(50))
        return s
    def mehrschichtig(x,y):
        s=cellrow(x,y-18,8,20,18)+cellrow(x+10,y-34,7,22,16)
        s+=''.join(f'<ellipse cx="{x+i*40+20}" cy="{y-42}" rx="20" ry="5" fill="{CELL}" stroke="{INK}" stroke-width="1"/><ellipse cx="{x+i*40+20}" cy="{y-42}" rx="5" ry="2" fill="{NUC}"/>' for i in range(4))
        s+=''.join(f'<ellipse cx="{x+i*40+20}" cy="{y-51}" rx="20" ry="4" fill="#f1efe6" stroke="{INK}" stroke-width="1"/>' for i in range(4))
        return s
    def uro(x,y):
        s=cellrow(x,y-20,6,26.6,20)+cellrow(x+8,y-42,5,30,22)
        for i in range(3):
            s+=f'<path d="M{x+i*53},{y-42} q26.5,-26 53,0 z" fill="#efd9f0" stroke="{INK}" stroke-width="1.2"/><circle cx="{x+i*53+19}" cy="{y-50}" r="4" fill="{NUC}"/><circle cx="{x+i*53+34}" cy="{y-50}" r="4" fill="{NUC}"/>'
        return s
    P=[('einschichtig platt','Endothel, Alveolen',platt),('einschichtig kubisch','Sammelrohr der Niere',kub),('einschichtig hochprismatisch','Dünndarm (Bürstensaum)',hoch),
       ('mehrreihig hochprismatisch','Trachea (mit Kinozilien)',mehrreihig),('mehrschichtig platt','Epidermis (verhornt), Ösophagus',mehrschichtig),('Übergangsepithel (Urothel)','Harnblase · Deckzellen oft 2 Kerne',uro)]
    for i,(ti,ex,fn) in enumerate(P):
        b+=panel(10+(i%3)*212,10+(i//3)*162,ti,ex,fn)
    b+=t(330,348,'rote Linie = Basalmembran · mehrreihig: alle Zellen auf der Basalmembran, nicht alle erreichen das Lumen',10.5,fill=RED)
    return svg(656,358,b)

def kontakte():
    b=ARROW
    # zwei Zellen
    for x in (60,200):
        b+=f'<rect x="{x}" y="60" width="140" height="250" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/>'
        b+=f'<ellipse cx="{x+70}" cy="230" rx="22" ry="30" fill="{NUC}"/>'
        b+=''.join(f'<rect x="{x+6+i*14}" y="34" width="8" height="26" rx="4" fill="{CELL}" stroke="{INK}" stroke-width="1"/>' for i in range(10))
    b+=f'<line x1="40" y1="312" x2="360" y2="312" stroke="{RED}" stroke-width="5"/>'
    X=200
    rows=[(72,'Zonula occludens (Tight Junction)','Claudin, Occludin · Barriere, ganz apikal',BLUE,'tj'),
          (106,'Zonula adhaerens (Gürteldesmosom)','Cadherin · Aktin',GREEN,'za'),
          (140,'Macula adhaerens (Desmosom)','Desmoglein/-collin · Intermediärfilamente',PURPLE,'ma'),
          (190,'Gap Junction (Nexus)','Connexone · Kommunikation',ORANGE,'gj')]
    for y,n,s,c,k in rows:
        if k=='tj':
            b+=''.join(f'<circle cx="{X}" cy="{y+i*6}" r="2.6" fill="{c}"/>' for i in range(3))
        elif k=='za':
            b+=f'<rect x="{X-4}" y="{y-6}" width="8" height="14" fill="{c}"/>'+f'<line x1="{X-4}" y1="{y}" x2="{X-40}" y2="{y-2}" stroke="{c}" stroke-width="2"/><line x1="{X+4}" y1="{y}" x2="{X+40}" y2="{y-2}" stroke="{c}" stroke-width="2"/>'
        elif k=='ma':
            b+=f'<rect x="{X-10}" y="{y-10}" width="6" height="22" fill="{c}"/><rect x="{X+4}" y="{y-10}" width="6" height="22" fill="{c}"/>'
            b+=''.join(f'<path d="M{X-10},{y-6+i*8} q-22,-10 -40,{4+i*4}" fill="none" stroke="{c}" stroke-width="1.3"/><path d="M{X+10},{y-6+i*8} q22,-10 40,{4+i*4}" fill="none" stroke="{c}" stroke-width="1.3"/>' for i in range(3))
        else:
            b+=''.join(f'<rect x="{X-5}" y="{y-10+i*7}" width="10" height="5" rx="2" fill="{c}"/>' for i in range(3))
        b+=f'<line x1="{X+12}" y1="{y}" x2="395" y2="{y}" stroke="{GRAY}" stroke-dasharray="2 3"/>'
        b+=t(400,y-2,n,12,'start',c,'bold')+t(400,y+13,s,10.5,'start',GRAY)
    b+=f'<path d="M100,312 l6,-10 6,10" fill="{PURPLE}"/><path d="M290,312 l6,-10 6,10" fill="{PURPLE}"/>'
    b+=f'<line x1="300" y1="300" x2="395" y2="272" stroke="{GRAY}" stroke-dasharray="2 3"/>'+t(400,270,'Hemidesmosom',12,'start',PURPLE,'bold')+t(400,285,'Integrin α6β4 · Laminin · IF',10.5,'start',GRAY)
    b+=f'<line x1="360" y1="312" x2="395" y2="314" stroke="{GRAY}" stroke-dasharray="2 3"/>'+t(400,318,'Basalmembran',12,'start',RED,'bold')
    b+=t(130,24,'Mikrovilli (apikal)',10.5,fill=GRAY)+t(340,346,'Schlussleistenkomplex = Zonula occludens + Zonula adhaerens + Macula adhaerens (von apikal nach basal)',10.5)
    return svg(680,356,b)

def axonem(cx=0,cy=0,R=58,label=True):
    import math
    s=f'<circle cx="{cx}" cy="{cy}" r="{R+12}" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>'
    for i in range(9):
        a=2*math.pi*i/9-math.pi/2
        x=cx+R*math.cos(a); y=cy+R*math.sin(a)
        dx=7*math.cos(a+math.pi/2); dy=7*math.sin(a+math.pi/2)
        s+=f'<circle cx="{x-dx/1.4}" cy="{y-dy/1.4}" r="7" fill="#dfe9f7" stroke="{BLUE}" stroke-width="1.6"/>'
        s+=f'<circle cx="{x+dx/1.4}" cy="{y+dy/1.4}" r="6.5" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/>'
        ax=x-dx/1.4+10*math.cos(a+math.pi/2.2); ay=y-dy/1.4+10*math.sin(a+math.pi/2.2)
        s+=f'<line x1="{x-dx/1.4}" y1="{y-dy/1.4}" x2="{ax}" y2="{ay}" stroke="{RED}" stroke-width="2.4"/>'
        s+=f'<line x1="{x}" y1="{y}" x2="{cx+(R-38)*math.cos(a)}" y2="{cy+(R-38)*math.sin(a)}" stroke="{GRAY}" stroke-width="0.8"/>'
    s+=f'<circle cx="{cx-9}" cy="{cy}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/><circle cx="{cx+9}" cy="{cy}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/>'
    return s

def oberflaeche():
    b=ARROW
    # Mikrovilli
    b+=f'<rect x="20" y="150" width="150" height="70" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/>'
    for i in range(8):
        x=26+i*18
        b+=f'<rect x="{x}" y="104" width="10" height="46" rx="5" fill="{CELL}" stroke="{INK}" stroke-width="1.2"/>'
        b+=''.join(f'<line x1="{x+3+j*2}" y1="110" x2="{x+3+j*2}" y2="160" stroke="{RED}" stroke-width="0.8"/>' for j in range(3))
    b+=t(95,244,'Mikrovilli',13,weight='bold')+t(95,260,'ca. 2 µm · Aktin',10.5,fill=GRAY)+t(95,275,'Bürstensaum · unbeweglich',10.5,fill=GRAY)
    # Stereozilien
    b+=f'<rect x="200" y="150" width="120" height="70" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/>'
    for i in range(6):
        x=208+i*18
        b+=f'<path d="M{x},{150} q-4,-60 {4+i},-112" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M{x},{150} q-4,-60 {4+i},-112" fill="none" stroke="{CELL}" stroke-width="2.5" stroke-linecap="round"/>'
    b+=t(260,244,'Stereozilien',13,weight='bold')+t(260,260,'bis 10 µm · Aktin · starr',10.5,fill=GRAY)+t(260,275,'Innenohr, Nebenhoden',10.5,fill=GRAY)
    # Kinozilie
    b+=f'<rect x="350" y="150" width="120" height="70" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/>'
    for i in range(4):
        x=368+i*28
        b+=f'<path d="M{x},{150} c-6,-30 14,-50 6,-110" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M{x},{150} c-6,-30 14,-50 6,-110" fill="none" stroke="#dfe9f7" stroke-width="5" stroke-linecap="round"/>'
        b+=f'<rect x="{x-5}" y="150" width="10" height="12" fill="{BLUE}"/>'
    b+=t(410,244,'Kinozilien',13,weight='bold')+t(410,260,'5–10 µm · Mikrotubuli',10.5,fill=GRAY)+t(410,275,'beweglich · Trachea',10.5,fill=GRAY)
    b+=t(410,178,'Basalkörper',9.5,fill=BLUE)
    # Axonem
    b+=f'<g>{axonem(585,110,52)}</g>'
    b+=t(585,206,'Querschnitt Kinozilie',12,weight='bold')+t(585,222,'Axonem 9×2 + 2',12,fill=BLUE,weight='bold')
    b+=t(585,238,'rot = Dynein-Arme (Bewegung!)',10.5,fill=RED)+t(585,254,'Basalkörper / Centriol: 9×3 + 0',10.5,fill=GRAY)+t(585,270,'primäre Zilie: 9×2 + 0',10.5,fill=GRAY)
    return svg(680,286,b)

def druesen():
    b=''
    # Endstücke
    def duct(x,y): return f'<path d="M{x-6},{y} v-50 M{x+6},{y} v-50" stroke="{INK}" stroke-width="2" fill="none"/>'
    b+=t(170,18,'Form der Endstücke',13,weight='bold')
    b+=duct(50,150)+f'<rect x="34" y="34" width="32" height="70" rx="16" fill="#f3d0bb" stroke="{INK}" stroke-width="2"/><rect x="46" y="46" width="8" height="60" rx="4" fill="#fff" stroke="{INK}"/>'
    b+=t(50,172,'tubulös',12,weight='bold')+t(50,187,'Röhre',10.5,fill=GRAY)
    b+=duct(170,150)+f'<circle cx="170" cy="78" r="26" fill="#f3d0bb" stroke="{INK}" stroke-width="2"/><circle cx="170" cy="78" r="4" fill="#fff" stroke="{INK}"/>'
    b+=t(170,172,'azinös',12,weight='bold')+t(170,187,'Beere',10.5,fill=GRAY)+t(170,201,'enges Lumen',10.5,fill=GRAY)
    b+=duct(285,150)+f'<circle cx="285" cy="76" r="30" fill="#f3d0bb" stroke="{INK}" stroke-width="2"/><circle cx="285" cy="76" r="20" fill="#fff" stroke="{INK}"/>'
    b+=t(285,172,'alveolär',12,weight='bold')+t(285,187,'Säckchen',10.5,fill=GRAY)+t(285,201,'weites Lumen',10.5,fill=GRAY)
    # Sekretionsmodi
    b+=t(520,18,'Wie wird das Sekret abgegeben?',13,weight='bold')
    def zelle(x,mode):
        s=f'<rect x="{x}" y="50" width="60" height="100" rx="4" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/><ellipse cx="{x+30}" cy="122" rx="12" ry="10" fill="{NUC}"/>'
        if mode=='mero':
            s+=''.join(f'<circle cx="{x+16+i*14}" cy="70" r="5" fill="{ORANGE}"/>' for i in range(3))+f'<path d="M{x+24},50 q6,-12 12,0" fill="{ORANGE}" stroke="{INK}"/><circle cx="{x+30}" cy="34" r="5" fill="{ORANGE}"/>'
        elif mode=='apo':
            s+=f'<path d="M{x+8},50 q22,-46 44,0" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/><circle cx="{x+30}" cy="36" r="6" fill="#f6e27a" stroke="{INK}"/>'
        else:
            s=f'<rect x="{x}" y="50" width="60" height="100" rx="4" fill="#f6eaa0" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>'+''.join(f'<circle cx="{x+12+(i%4)*12}" cy="{64+(i//4)*16}" r="5" fill="#f6e27a" stroke="#c9a82a"/>' for i in range(20))+f'<ellipse cx="{x+30}" cy="122" rx="7" ry="5" fill="#5b4a72"/>'
        return s
    for i,(m,n,ex) in enumerate([('mero','merokrin','Exozytose · Speicheldrüse, Pankreas'),('apo','apokrin','mit Membranteil · Duftdrüsen'),('holo','holokrin','ganze Zelle wird Sekret · Talgdrüse')]):
        x=400+i*95
        b+=zelle(x,m)+t(x+30,172,n,12,weight='bold')
        b+=f'<foreignObject x="{x-14}" y="176" width="88" height="40"><div xmlns="http://www.w3.org/1999/xhtml" style="font:9.5px Inter,DejaVu Sans,sans-serif;color:#8a93a5;text-align:center;line-height:1.2">{ex}</div></foreignObject>'
    # serös vs mukös
    b+=t(340,248,'serös oder mukös? (HE-Färbung)',13,weight='bold')
    def endst(cx,cy,mukos):
        s=''
        import math
        for i in range(8):
            a=2*math.pi*i/8
            x=cx+34*math.cos(a); y=cy+34*math.sin(a)
            rot=math.degrees(a)+90
            if mukos:
                s+=f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-13" y="-16" width="26" height="32" fill="#eef2f6" stroke="{INK}"/><rect x="-10" y="11" width="20" height="4" rx="2" fill="{NUC}"/></g>'
            else:
                s+=f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-13" y="-16" width="26" height="32" fill="#cdb8e6" stroke="{INK}"/><circle cx="0" cy="6" r="5" fill="{NUC}"/><circle cx="-5" cy="-9" r="2.5" fill="{RED}"/><circle cx="5" cy="-10" r="2.5" fill="{RED}"/></g>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="{12 if mukos else 5}" fill="#fff" stroke="{INK}"/>'
        return s
    b+=endst(190,320,False)+t(190,388,'serös',12.5,weight='bold')+t(190,403,'runder Kern · basal blau, apikal rote Granula · enges Lumen',10,fill=GRAY)
    b+=endst(490,320,True)+t(490,388,'mukös',12.5,weight='bold')+t(490,403,'flacher Kern an der Basis · Zytoplasma hell · weites Lumen',10,fill=GRAY)
    return svg(690,412,b)

# ---------- Biologie ----------
def membran():
    import math
    b=ARROW
    y1,y2=110,190
    b+=t(690,78,'außen (extrazellulär)',11.5,'end',GRAY)+t(30,250,'innen (Zytoplasma)',11.5,'start',GRAY)
    xs=[x for x in range(40,640,16)]
    for x in xs:
        if 200<=x<=272 or 430<=x<=470: continue
        top_col=BLUE if x<330 else '#5e8fd0'
        bot_col=ORANGE
        b+=f'<circle cx="{x}" cy="{y1}" r="6.5" fill="{top_col}"/><path d="M{x-2},{y1+6} v30 M{x+2},{y1+6} v30" stroke="{INK}" stroke-width="1"/>'
        b+=f'<circle cx="{x}" cy="{y2}" r="6.5" fill="{bot_col}"/><path d="M{x-2},{y2-6} v-30 M{x+2},{y2-6} v-30" stroke="{INK}" stroke-width="1"/>'
    # integrales Protein
    b+=f'<rect x="200" y="88" width="72" height="124" rx="30" fill="#b7d7b0" stroke="{GREEN}" stroke-width="2"/>'
    # Glykoprotein Zucker
    def sugar(x,y,n=4):
        s=''
        for i in range(n):
            s+=f'<polygon points="{x-6},{y-i*12} {x},{y-6-i*12} {x+6},{y-i*12} {x},{y+6-i*12}" fill="#f6d55c" stroke="#b8952a"/>'
        return s
    b+=sugar(236,80,4)
    # Glykolipid
    b+=sugar(120,100,3)
    # peripheres Protein innen
    b+=f'<ellipse cx="560" cy="210" rx="34" ry="16" fill="#d7c4ee" stroke="{PURPLE}" stroke-width="2"/>'
    # Kanal
    b+=f'<rect x="430" y="90" width="18" height="120" rx="8" fill="#b7d7b0" stroke="{GREEN}" stroke-width="2"/><rect x="452" y="90" width="18" height="120" rx="8" fill="#b7d7b0" stroke="{GREEN}" stroke-width="2"/>'
    # Cholesterin
    b+=f'<rect x="333" y="118" width="7" height="26" rx="3" fill="#e9a3a3" stroke="{RED}"/><rect x="365" y="156" width="7" height="26" rx="3" fill="#e9a3a3" stroke="{RED}"/>'
    # Labels
    def lab(x1,y1,x2,y2,s,c,anchor='start'):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{GRAY}" stroke-dasharray="2 3"/>'+t(x2+(4 if anchor=='start' else -4),y2+4,s,11.5,anchor,c,'bold')
    b+=lab(236,40,236,26,'',INK)+t(236,22,'Glykoprotein',11.5,fill='#a07f1a',weight='bold')
    b+=t(120,52,'Glykolipid',11.5,fill='#a07f1a',weight='bold')+f'<line x1="120" y1="58" x2="120" y2="64" stroke="{GRAY}"/>'
    b+=t(300,22,'Zucker außen = Glykokalyx',11,'start','#a07f1a')
    b+=lab(272,170,300,262,'integrales Protein',GREEN)
    b+=lab(470,100,520,40,'Ionenkanal',GREEN)
    b+=lab(560,226,560,262,'peripheres Protein',PURPLE,'middle')
    b+=lab(340,118,380,60,'Cholesterin',RED)
    b+=f'<line x1="652" y1="{y1-7}" x2="652" y2="{y2+7}" stroke="{INK}" stroke-width="1.5"/>'+t(658,154,'≈ 5 nm',11,'start')
    b+=t(330,290,'außen v. a. Phosphatidylcholin + Sphingomyelin (blau) · innen v. a. Phosphatidylserin + -ethanolamin (orange)',10.5)
    b+=t(330,306,'Fluid-Mosaik-Modell (Singer & Nicolson 1972): Lipide bewegen sich seitlich, Flip-Flop ist selten',10.5,fill=GRAY)
    return svg(700,316,b)

def sarkomer():
    b=''
    Y=60; H=120
    # Z-Scheiben
    for x in (60,560):
        b+=f'<path d="M{x},{Y-6} l-8,20 16,20 -16,20 16,20 -16,20 16,20 -8,20" fill="none" stroke="{INK}" stroke-width="3"/>'
    # Aktin (dünn)
    for i in range(5):
        y=Y+8+i*26
        b+=f'<line x1="60" y1="{y}" x2="270" y2="{y}" stroke="{RED}" stroke-width="3"/><line x1="350" y1="{y}" x2="560" y2="{y}" stroke="{RED}" stroke-width="3"/>'
    # Myosin (dick)
    for i in range(4):
        y=Y+21+i*26
        b+=f'<rect x="170" y="{y-5}" width="280" height="10" rx="5" fill="{BLUE}"/>'
        b+=''.join(f'<line x1="{x}" y1="{y-5}" x2="{x+6}" y2="{y-10}" stroke="{BLUE}" stroke-width="2"/><line x1="{x}" y1="{y+5}" x2="{x+6}" y2="{y+10}" stroke="{BLUE}" stroke-width="2"/>' for x in list(range(176,290,14))+list(range(336,446,14)))
    b+=f'<line x1="310" y1="{Y-6}" x2="310" y2="{Y+H+6}" stroke="{PURPLE}" stroke-width="3"/>'
    # Bänder
    def brace(x1,x2,y,s,c,sub=''):
        return f'<path d="M{x1},{y} v-6 H{x2} v6" fill="none" stroke="{c}" stroke-width="1.5"/>'+t((x1+x2)/2,y-12,s,12,fill=c,weight='bold')+(t((x1+x2)/2,y-26,sub,9.5,fill=GRAY) if sub else '')
    b+=brace(170,450,Y-14,'A-Bande','#1f4f99','dunkel · so lang wie Myosin · bleibt gleich')
    b+=f'<path d="M60,{Y+H+20} v6 H170 v-6 M450,{Y+H+20} v6 H560 v-6" fill="none" stroke="{RED}" stroke-width="1.5"/>'
    b+=t(115,Y+H+42,'I-Bande',12,fill=RED,weight='bold')+t(505,Y+H+42,'I-Bande',12,fill=RED,weight='bold')
    b+=t(310,Y+H+58,'I-Bande = nur Aktin (hell) · H-Zone = nur Myosin (Mitte) · beide werden bei Kontraktion kürzer',10.5,fill=GRAY)
    b+=f'<path d="M270,{Y+H+20} v6 H350 v-6" fill="none" stroke="{GREEN}" stroke-width="1.5"/>'+t(310,Y+H+42,'H-Zone',12,fill=GREEN,weight='bold')
    b+=t(60,Y+H+26,'Z',13,fill=INK,weight='bold')+t(560,Y+H+26,'Z',13,fill=INK,weight='bold')+t(322,Y-2,'M',12,'start',PURPLE,'bold')
    b+=t(310,Y+H+78,'Sarkomer = von Z-Scheibe zu Z-Scheibe · Aktin (rot) an Z befestigt · Myosin II (blau) an der M-Linie',10.5)
    return svg(620,Y+H+88,b)

def sekretweg():
    b=ARROW
    def box(x,y,w,h,s,c,sub=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{c}" stroke-width="2"/>'+t(x+w/2,y+h/2+(-2 if sub else 4),s,12.5,fill=c,weight='bold')+(t(x+w/2,y+h/2+14,sub,9.5,fill=GRAY) if sub else '')
    b+=box(10,40,110,60,'Zellkern','#5b4a72','Kernhülle = rER')
    b+=box(160,40,120,60,'raues ER',BLUE,'Protein + N-Glykos.')
    b+=box(330,40,140,60,'cis-Golgi',GREEN,'Eingang')
    b+=box(330,150,140,60,'trans-Golgi',GREEN,'Ausgang · Sortierung')
    b+=box(530,20,140,50,'Plasmamembran',INK,'Exozytose')
    b+=box(530,100,140,50,'Sekretgranula',ORANGE,'regulierte Sekretion')
    b+=box(530,180,140,50,'Lysosom',RED,'Mannose-6-P')
    b+=arr(120,70,158,70)
    b+=arr(282,62,328,62,BLUE)+t(305,52,'COPII',11,fill=BLUE,weight='bold')
    b+=arr(328,86,282,86,PURPLE)+t(305,104,'COPI',11,fill=PURPLE,weight='bold')
    b+=arr(400,102,400,148,GREEN)+t(392,130,'O-Glykosylierung',10,'end',GRAY)
    b+=arr(472,165,528,48)+arr(472,175,528,125,ORANGE)+arr(472,190,528,205,RED)+t(500,226,'Clathrin',11,fill=RED,weight='bold')
    b+=t(340,262,'COPII = ER → Golgi (anterograd) · COPI = Golgi → ER (zurück, KDEL) · Clathrin = trans-Golgi → Lysosom und Endozytose',10.5)
    b+=t(340,278,'Fusion am Ziel: v-SNARE (Vesikel) + t-SNARE (Zielmembran)',10.5,fill=GRAY)
    return svg(680,288,b)

def zellzyklus():
    import math
    b=ARROW
    cx,cy,R=200,170,110
    segs=[('G1',0,150,'#cfe0f5','Wachstum'),('S',150,240,'#d6ecd0','DNA-Replikation'),('G2',240,310,'#f8e2c4','Vorbereitung'),('M',310,360,'#f3c9c4','Mitose')]
    def pt(a,r): return cx+r*math.cos(math.radians(a-90)), cy+r*math.sin(math.radians(a-90))
    for n,a1,a2,c,s in segs:
        x1,y1=pt(a1,R); x2,y2=pt(a2,R); large=1 if a2-a1>180 else 0
        b+=f'<path d="M{cx},{cy} L{x1},{y1} A{R},{R} 0 {large} 1 {x2},{y2} z" fill="{c}" stroke="#fff" stroke-width="3"/>'
        mx,my=pt((a1+a2)/2,R*0.62)
        b+=t(mx,my,n,17,weight='bold')+t(mx,my+16,s,9.5,fill=GRAY)
    b+=f'<circle cx="{cx}" cy="{cy}" r="34" fill="#fff"/>'+t(cx,cy-2,'Interphase',10,fill=GRAY)+t(cx,cy+12,'= G1+S+G2',10,fill=GRAY)
    gx,gy=pt(125,R+48)
    b+=f'<circle cx="{gx}" cy="{gy}" r="22" fill="#eee" stroke="{GRAY}"/>'+t(gx,gy+5,'G0',13,weight='bold')
    ax,ay=pt(125,R+4); b+=arr(ax,ay,gx-14,gy-14,GRAY,True)
    b+=t(gx,gy+38,'Ruhe (z. B. Nervenzellen)',10,'middle',GRAY)
    # Mitose-Phasen
    X=400
    b+=t(X,40,'Mitose-Phasen (M)',13,'start',RED,'bold')
    ph=[('Prophase','Chromosomen kondensieren, Spindel beginnt'),('Prometaphase','Kernhülle zerfällt (Lamine phosphoryliert)'),('Metaphase','Chromosomen in der Äquatorialebene'),
        ('Anaphase','Schwesterchromatiden zu den Polen'),('Telophase','neue Kernhüllen'),('Zytokinese','kontraktiler Aktin-Myosin-Ring')]
    for i,(n,s) in enumerate(ph):
        y=66+i*38
        b+=f'<circle cx="{X+10}" cy="{y}" r="9" fill="#f3c9c4"/>'+t(X+10,y+4,str(i+1),10,weight='bold')
        b+=t(X+26,y+1,n,12,'start',INK,'bold')+t(X+26,y+15,s,10,'start',GRAY)
    b+=t(cx+140,330,'Kontrollpunkte: G1/S und G2/M (Cycline + CDK) · Merkhilfe: P-P-M-A-T',10.5,fill=GRAY)
    return svg(680,342,b)

def apoptose():
    b=ARROW
    def box(x,y,w,h,s,c,sub=''):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#fff" stroke="{c}" stroke-width="2"/>'+t(x+w/2,y+(h/2-2 if sub else h/2+4),s,11.5,fill=c,weight='bold')+(t(x+w/2,y+h/2+12,sub,9.5,fill=GRAY) if sub else '')
    b+=t(130,20,'extrinsisch (von außen)',12.5,fill=BLUE,weight='bold')+t(450,20,'intrinsisch (Mitochondrien)',12.5,fill=PURPLE,weight='bold')
    b+=box(40,32,180,44,'Todesligand + Rezeptor',BLUE,'z. B. Fas/CD95, TNF-R → Trimer')
    b+=box(40,100,180,44,'DISC',BLUE,'mit FADD')
    b+=box(40,168,180,44,'Caspase 8',BLUE,'Initiatorcaspase')
    b+=box(360,32,180,44,'DNA-Schaden / Gift',PURPLE,'p53')
    b+=box(360,100,180,44,'Bax/Bak → Poren',PURPLE,'äußere Mito-Membran')
    b+=box(360,168,180,44,'Cytochrom c + Apaf-1',PURPLE,'= Apoptosom')
    b+=box(560,100,110,44,'Bcl-2',GREEN,'hemmt!')
    b+=f'<line x1="558" y1="122" x2="545" y2="122" stroke="{GREEN}" stroke-width="3"/><line x1="545" y1="112" x2="545" y2="132" stroke="{GREEN}" stroke-width="3"/>'
    b+=box(360,236,180,40,'Caspase 9',PURPLE,'Initiatorcaspase')
    b+=box(190,300,200,48,'Effektorcaspasen (z. B. 3)',RED,'bauen Proteine ab, aktivieren CAD')
    for y in (76,144): b+=arr(130,y,130,y+22,BLUE)+arr(450,y,450,y+22,PURPLE)
    b+=arr(450,212,450,234,PURPLE)
    b+=arr(130,212,250,298,BLUE)+arr(450,276,340,298,PURPLE)
    b+=arr(220,190,358,122,GRAY,dash='4 3')+t(262,182,'Bid → tBid',10,fill=GRAY)
    # Zellformen
    b+=f'<g transform="translate(40,360)">'
    b+=f'<circle cx="40" cy="40" r="30" fill="{CELL}" stroke="{INK}" stroke-width="1.5"/><circle cx="40" cy="40" r="11" fill="{NUC}"/>'+t(40,92,'normal',11)
    b+=f'<line x1="80" y1="40" x2="110" y2="40" stroke="{GRAY}" stroke-width="2" marker-end="url(#ah)"/>'
    b+=''.join(f'<circle cx="{140+dx}" cy="{40+dy}" r="{r}" fill="{CELL}" stroke="{INK}"/><circle cx="{140+dx}" cy="{40+dy}" r="{r*0.35}" fill="#4a3a63"/>' for dx,dy,r in [(-10,-8,11),(10,-6,9),(0,12,10),(16,12,7)])
    b+=t(142,92,'Apoptose',11.5,fill=RED,weight='bold')+t(142,106,'schrumpft · apoptotic bodies',9.5,fill=GRAY)+t(142,119,'keine Entzündung',9.5,fill=GRAY)
    b+=f'<line x1="250" y1="40" x2="290" y2="40" stroke="{GRAY}" stroke-width="2" marker-end="url(#ah)"/>'
    b+=f'<circle cx="350" cy="40" r="42" fill="#fdf0e8" stroke="{INK}" stroke-width="1.5" stroke-dasharray="7 5"/><circle cx="350" cy="40" r="14" fill="#b9a9cf"/>'
    b+=''.join(f'<circle cx="{350+dx}" cy="{40+dy}" r="3" fill="{ORANGE}"/>' for dx,dy in [(50,-20),(54,8),(46,30),(-50,24),(-54,-6)])
    b+=t(350,100,'Nekrose',11.5,fill=ORANGE,weight='bold')+t(350,114,'schwillt (Onkose) · platzt (Lyse)',9.5,fill=GRAY)+t(350,127,'Entzündung',9.5,fill=GRAY)
    b+='</g>'
    return svg(680,494,b)

def filamente():
    b=''
    rows=[('Mikrofilament (F-Aktin)','Ø 6 nm · Myosin · Form, Bewegung, Mikrovilli',6,RED),
          ('Intermediärfilament','Ø 10 nm · kein Motor · Zugfestigkeit (Keratin, Vimentin, Desmin, Lamine)',10,PURPLE),
          ('Mikrotubulus','Ø 25 nm · hohl, 13 Protofilamente · Kinesin (+), Dynein (−)',25,BLUE)]
    for i,(n,s,d,c) in enumerate(rows):
        y=30+i*62
        h=d*1.6
        if d==25:
            b+=f'<rect x="20" y="{y-h/2}" width="220" height="{h}" rx="{h/2}" fill="#dfe9f7" stroke="{c}" stroke-width="2"/>'+''.join(f'<line x1="{20+k*11}" y1="{y-h/2}" x2="{20+k*11}" y2="{y+h/2}" stroke="{c}" stroke-width="0.8"/>' for k in range(1,20))
        elif d==10:
            b+=''.join(f'<path d="M20,{y-6+k*4} q27,-6 55,0 t55,0 t55,0 t55,0" fill="none" stroke="{c}" stroke-width="2"/>' for k in range(4))
        else:
            b+=''.join(f'<circle cx="{24+k*8}" cy="{y+(-2.5 if k%2 else 2.5)}" r="4.2" fill="#f2c4bf" stroke="{c}"/>' for k in range(28))
        b+=t(256,y-3,n,12.5,'start',c,'bold')+t(256,y+13,s,10.5,'start',GRAY)
    return svg(680,200,b)

def nukleosom():
    b=''
    b+=f'<path d="M20,80 C60,80 70,40 110,40" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    for cx in (150,330):
        b+=f'<ellipse cx="{cx}" cy="60" rx="38" ry="30" fill="#f3d0bb" stroke="{ORANGE}" stroke-width="2"/>'
        b+=t(cx,58,'Histon-',10.5,weight='bold')+t(cx,72,'Oktamer',10.5,weight='bold')
        b+=f'<ellipse cx="{cx}" cy="60" rx="47" ry="38" fill="none" stroke="{BLUE}" stroke-width="3"/><path d="M{cx-48},62 A47 36 0 0 0 {cx+44},84" fill="none" stroke="{BLUE}" stroke-width="3" transform="rotate(-8 {cx} 60)"/>'
    b+=f'<path d="M198,84 C230,84 250,40 290,40" fill="none" stroke="{BLUE}" stroke-width="3"/><path d="M378,84 C410,84 420,60 460,60" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    b+=t(240,120,'Linker-DNA',10.5,fill=BLUE)
    b+=t(470,40,'Nukleosom',13,'start',INK,'bold')+t(470,58,'DNA ca. 1,65-mal um 8 Histone',10.5,'start',GRAY)+t(470,72,'2×(H2A, H2B, H3, H4) gewickelt',10.5,'start',GRAY)
    b+=t(470,92,'„Perlenkette“ → Solenoid →',10.5,'start',GRAY)+t(470,106,'Metaphase-Chromosom',10.5,'start',GRAY)
    return svg(680,132,b)

def fig(svgcode,cap,ar=False):
    capstyle='font-family:Amiri,serif;font-size:11pt' if ar else 'font-size:9pt'
    return (f'<figure dir="ltr" style="margin:12px 0 14px;text-align:center;break-inside:avoid;page-break-inside:avoid">{svgcode}'
            f'<figcaption dir="{"rtl" if ar else "ltr"}" style="{capstyle};color:#5a6478;margin-top:4px">{cap}</figcaption></figure>')
