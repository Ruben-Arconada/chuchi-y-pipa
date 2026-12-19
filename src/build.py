"""Rebuild the standalone page and optional uncompiled DGUS graphics."""
import os,json,base64,io,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from art import assets as A, ink, extras, desktop
os.chdir(Path(__file__).parent.parent)
read=lambda f:Path('src',f).read_text()
catalog=json.loads(subprocess.check_output(['node','-e',read('game.js')+read('desktop.js')+read('catalog.js')]))
fontpath=os.getenv('PIPA_FONT','/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf')
def title(key,bg,t,sz,limit,offset=0,dy=-1,color=ink):
 a=A[bg].copy()
 while True:
  f=ImageFont.truetype(fontpath,sz)
  l,y,h,b=f.getbbox(t)
  if h-l<=limit:break
  sz-=1
 d=ImageDraw.Draw(a);d.text(((a.width-h-l)//2+offset,(a.height-y-b)//2+dy),t,font=f,fill=color)
 A[key]=a
def message(t):title('p'+t,'prompt',t,17,212)
def hug_text(t):return 'abrazo' in t.lower()
for t in catalog['prompts']:
 if not hug_text(t):message(t)
for i,t in enumerate(('Chuchi','Pipa')): title(t,('pink','purple')[i],t,16,75)
for day in range(1,100):title('day'+str(day),'sunBox','Día '+str(day),16,52,13)
A['sunS']=A['sun'].resize((24,24),0)
for label in catalog['labels']:
 bg,icon={'Merienda':('peach','fruit'),'Pelota':('blue','ball'),'Mimos':('rose','love'),'Celebrar':('rose','love'),'Otro día':('green','sun'),'Volver':('ivory',None),'Repetir':('blue',None),'Recuerdos':('peach',None),'Siguiente':('green',None),'+1 corazón':('rose',None)}.get(label,('ivory',None))
 if label not in ('Merienda','Pelota','Mimos','Recuerdos','Celebrar','Otro día','Volver','Siguiente','Repetir'):
  title('c'+label,'counter' if ' de 3' in label and not label.startswith('Pases') else 'prompt',label,17,64 if ' de 3' in label and not label.startswith('Pases') else 216)
  continue
 title('b'+label,bg,label,19,97 if icon else 136,19 if icon else 0,-3)
 if icon:A['b'+label].alpha_composite(A[icon].resize((34,34),0),(10,5))
for t in catalog['prompts']:
 if hug_text(t):message(t)
extras()
desktop()
title('menuTitle','prompt','Mi ordenador',20,208)
for key,bg,label in [('game','tileGame','Chuchi y Pipa'),('calc','tileCalc','Calculadora')]:
 title('app'+key,bg,label,22,179,dy=50)
for key,rect in catalog['keypad']:
 if key=='⌫':continue
 bg={'C':'reset','=':'equals','0':'zero'}.get(key,'operation' if key in '+−×÷' else 'number')
 if key=='−':
  A['key−']=A[bg].copy()
  ImageDraw.Draw(A['key−']).rounded_rectangle((36,18,51,21),radius=2,fill=ink)
 else:title('key'+key,bg,key,29,60,dy=-3)
for bg in ('tileGame','tileCalc','number','operation','reset','zero','equals'):del A[bg]
# Limit the artwork to the target RGB565 palette. No translucent pixels.
def rgb565(pic):
 r,g,b,a=pic.split()
 return Image.merge('RGBA',[v.point(lambda n:round(round(n*m/255)*255/m)) for v,m in [(r,31),(g,63),(b,31)]]+[a.point(lambda n:255 if n>127 else 0)])
out=Path('dwin-src');out.mkdir(exist_ok=True)
manifest={};atlas=Image.new('RGBA',(1024,2500))
x=y=height=0
for i,(k,pic) in enumerate(A.items()):
 pic=rgb565(pic);w,h=pic.size
 if x+w>1024:y+=height;x=height=0
 assert y+h<=atlas.height
 atlas.paste(pic,(x,y));manifest[k]=[x,y,w,h]
 x+=w;height=max(height,h)
 bmp=Image.new('RGB',(w,h));bmp.paste(pic,mask=pic.getchannel('A'))
 bmp.save(out/('%03d.bmp'%i))
(out/'mapa.json').write_text(json.dumps({'zonas_xywh':catalog['zones'],'inicio_xywh':catalog['homeZone'],'menu_xywh':catalog['shortcuts'],'calculadora_xywh':catalog['keypad'],'recursos':[{'bmp':'%03d.bmp'%i,'id':k,'w':v[2],'h':v[3]} for i,(k,v) in enumerate(manifest.items())]},ensure_ascii=False,indent=2))
buf=io.BytesIO();atlas.crop((0,0,atlas.width,y+height)).save(buf,'PNG',optimize=True)
favicon=io.BytesIO()
A['love'].save(favicon,'PNG')
html=read('web.html').replace('ICON_DATA',base64.b64encode(favicon.getvalue()).decode()).replace('/*CODE*/','\n'.join(read(file) for file in ('game.js','desktop.js','calc.js','web.js'))).replace('ATLAS_DATA',json.dumps(manifest,ensure_ascii=False)).replace('BASE64',base64.b64encode(buf.getvalue()).decode())
Path('index.html').write_text(html)
print(len(A),'assets,',len(html),'bytes')

# Independent mono PCM clips matching the pitches/envelope of the web preview.
import math, wave, struct
clips={'chuchi':[523],'pipa':[659],'acierto':[784],'pista':[392],'corazon':[523,659,784,1047]}
for n,(name,notes) in enumerate(clips.items()):
 rate=32000
 frames=[]
 for i in range(round((0.29+0.12*(len(notes)-1))*rate)):
  value=0
  for j,hz in enumerate(notes):
   t=i/rate-.12*j
   if 0<=t<.29:
    amplitude=.1*100**(-abs(t-.015)/(.015 if t<.015 else .275))
    value+=amplitude*math.sin(2*math.pi*hz*t)
  frames.append(round(value*32767))
 with wave.open(str(out/f'{n:02d}-{name}.wav'),'wb') as wav:
  wav.setparams((1,2,rate,0,'NONE','not compressed'))
  wav.writeframes(struct.pack(f'<{len(frames)}h',*frames))
