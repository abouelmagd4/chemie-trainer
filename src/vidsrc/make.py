# Altfrage-Erklärvideo aus Daten bauen. usage: python3 make.py KEY [peek]
import json,subprocess,sys,os,importlib.util
KEY=sys.argv[1]; peek=len(sys.argv)>2
spec=importlib.util.spec_from_file_location('v','/home/claude/medizin/vid/data.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D=m.V[KEY]; D.setdefault('step',4.2)
if D.get('imgp'):
    import io,base64; from PIL import Image
    pdf,p=D.pop('imgp'); f=f'/tmp/vid/img-{KEY}'
    subprocess.run(['pdftoppm','-r','90','-jpeg','-f',str(p),'-l',str(p),'-singlefile',pdf,f],check=True)
    im=Image.open(f+'.jpg').convert('RGB'); W_,H_=im.size; im=im.crop((0,0,W_,int(H_*.95))); im.thumbnail((700,700)); b=io.BytesIO(); im.save(b,'JPEG',quality=80)
    D['img']='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
W=f'/tmp/vid/{KEY}'; os.makedirs(W,exist_ok=True)
html=open('/home/claude/medizin/vid/tpl.html').read().replace('<script>',f'<script>window.DATA={json.dumps(D,ensure_ascii=False)};',1)
open(f'{W}/s.html','w').write(html)
SC=[('title',5),('question',9),('fact',4+int(1.4*len(D['fact']))+3),('walk',int(D['step']*len(D['o']))+1),('final',6),('merke',4+len(D['mk'])),('end',3)]
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={'width':1280,'height':720})
    pg.goto(f'file://{W}/s.html'); pg.wait_for_timeout(400)
    if peek:
        for n,t in [('title',2),('question',8),('fact',9),('walk',D['step']*3-1),('final',3),('merke',5)]:
            pg.evaluate(f"draw('{n}',{t})"); pg.screenshot(path=f'{W}/pk_{n}.jpg',type='jpeg',quality=80)
        sys.exit()
    files=[]
    for i,(name,dur) in enumerate(SC):
        out=f'{W}/m{i}.mp4'; tmp=f'{W}/m{i}.tmp.mp4'; files.append(out)
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf',f'fade=in:0:8,fade=out:{dur*30-8}:8','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','30',tmp],stdin=subprocess.PIPE)
        last=None
        for f in range(dur*30):
            pg.evaluate(f"draw('{name}',{f/30})")
            # statische Abschnitte: nur alle 3 Frames neu fotografieren
            if last is None or f%3==0: last=pg.screenshot(type='jpeg',quality=90)
            ff.stdin.write(last)
        ff.stdin.close()
        if ff.wait()==0: os.replace(tmp,out)
    open(f'{W}/l.txt','w').write(''.join(f"file '{x}'\n" for x in files))
    pg.evaluate("draw('final',3)"); pg.screenshot(path=f'{W}/poster.jpg',type='jpeg',quality=82)
    b.close()
R='/home/claude/chemie-trainer/src/video'
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{W}/l.txt','-c','copy','-movflags','+faststart',f'{R}/alt-{KEY}.mp4'],check=True)
subprocess.run(['cp',f'{W}/poster.jpg',f'{R}/alt-{KEY}.jpg'])
d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{R}/alt-{KEY}.mp4'],capture_output=True,text=True).stdout)
print(KEY,f'{int(d//60)}:{int(d%60):02d}')
