"""Rebuild the standalone page and optional uncompiled DGUS graphics."""
import sys,os,json,base64,io,subprocess,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from art import assets as A, ink, extras, desktop, bookshelf, storybook, counting
from reading_art import reading_art
from story_art import story_art
from app_icon import build_icons
from interiors import interiors
from care_art import care_art, bath_art
from espacio import estimacion, mib, BLOCK
os.chdir(Path(__file__).parent.parent)
read=lambda f:Path('src',f).read_text()
modules='\n'.join(read(file) for file in ('game.js','desktop.js','calc.js','reading.js','stories.js','dialogue.js','count.js','care.js'))
catalog=json.loads(subprocess.check_output(['node','-e',modules+'\n'+read('catalog.js')]))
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
 title('app'+key,bg,label,21,159,dy=50)
for key,rect in catalog['keypad']:
 if key=='⌫':continue
 bg={'C':'reset','=':'equals','0':'zero'}.get(key,'operation' if key in '+−×÷' else 'number')
 if key=='−':
  A['key−']=A[bg].copy()
  ImageDraw.Draw(A['key−']).rounded_rectangle((36,18,51,21),radius=2,fill=ink)
 else:title('key'+key,bg,key,29,60,dy=-3)
for bg in ('tileGame','tileCalc','number','operation','reset','zero','equals'):del A[bg]
bookshelf()
title('appread','tileRead','A leer',22,156,dy=50)
for label in ['Sílabas','Juntar','Letras']:title('read'+label,'splitButton',label,20,114,dy=-3)
title('readAa','caseButton','Aa',22,54,dy=-3)
title('readNext','nextButton','Siguiente',19,109,offset=-14,dy=-3)
title('readListen','listenButton','Oír',20,60,offset=15,dy=-3)
title('readMuted','silentButton','Silencio',19,94,dy=-3)
title('readNoVoice','silentButton','Sin voz',19,94,dy=-3)
for bg in ('tileRead','splitButton','caseButton','nextButton','listenButton','silentButton'):del A[bg]
pictures=reading_art()
assert set(pictures)=={item['word'] for item in catalog['lessons']}
for item in catalog['lessons']:
 word=item['word']
 assert pictures[word].size==(112,92)
 A['pic_'+word]=pictures[word]
storybook()
title('appstories','tileStories','Cuentos',22,156,dy=50)
title('letterA','bigBlock','A',46,52,dy=-3)
title('lettera','littleBlock','a',41,46,dy=-4)
title('shelf','shelfButton','Cuentos',20,114,dy=-3)
title('end','endButton','Fin',21,90,offset=-13,dy=-3)
title('libraryTitle','prompt','Mis cuentos',20,208)
for bg in ('tileStories','bigBlock','littleBlock','shelfButton','endButton'):del A[bg]
# Keep the IDs of all earlier graphics when adding a shelf.
story_pictures=story_art()
for name in ('charco','barco','caja','cohete','cofre','tesoro'):
 A['pic_'+name]=story_pictures.pop(name)
for i,book in enumerate(catalog['books']):
 if i==3:
  counting()
  title('appcount','tileCount','A contar',22,156,dy=50)
  del A['tileCount']
  for name,pic in story_pictures.items():A['pic_'+name]=pic
 assert 'pic_'+book['cover'] in A and all('pic_'+p['picture'] in A for p in book['pages'])
 title('book'+str(i),'cover'+str(i%3),book['title'],21,124,offset=4,dy=37)
 title('story'+str(i),'prompt',book['title'],20,208)
for i in range(3):del A['cover'+str(i)]
A.update(interiors())
origin=care_art()
title('apphouse','tileHouse','Mi casa',22,156,dy=50)
del A['tileHouse']
bath_art()
# Limit the artwork to the target RGB565 palette. No translucent pixels.
def rgb565(pic):
 r,g,b,a=pic.split()
 return Image.merge('RGBA',[v.point(lambda n:round(round(n*m/255)*255/m)) for v,m in [(r,31),(g,63),(b,31)]]+[a.point(lambda n:255 if n>127 else 0)])
out=Path('dwin-src');out.mkdir(exist_ok=True)
manifest={};atlas=Image.new('RGBA',(2048,4096))
x=y=height=0
for i,(k,pic) in enumerate(A.items()):
 pic=rgb565(pic);w,h=pic.size
 if x+w>atlas.width:y+=height;x=height=0
 assert y+h<=atlas.height
 atlas.paste(pic,(x,y));manifest[k]=[x,y,w,h]
 x+=w;height=max(height,h)
 bmp=Image.new('RGB',(w,h));bmp.paste(pic,mask=pic.getchannel('A'))
 bmp.save(out/('%03d.bmp'%i))
(out/'mapa.json').write_text(json.dumps({'zonas_xywh':catalog['zones'],'inicio_xywh':catalog['homeZone'],'menu_xywh':catalog['shortcuts'],
 'por_pagina':catalog['appsPerPage'],'flechas_xywh':catalog['menuArrows'],
 'calculadora_xywh':catalog['keypad'],'lectura_xywh':catalog['readingControls'],'lecturas':catalog['lessons'],
 'casa_xywh':catalog['careZones'],'habitaciones':catalog['rooms'],'prendas_xy':origin,
 'cuidados':{k:catalog[k] for k in ('outfits','fabrics','furs','meals','toys')},
 'estantes_xywh':catalog['shelfArrows'],'libros_por_estante':3,'portadas_xywh':catalog['covers'],'cuentos':catalog['books'],
 'contar_xywh':catalog['countControls'],'ejercicios':catalog['mathTasks'],
 'recursos':[{'bmp':'%03d.bmp'%i,'id':k,'w':v[2],'h':v[3]} for i,(k,v) in enumerate(manifest.items())]},ensure_ascii=False,indent=2))
buf=io.BytesIO();atlas.crop((0,0,atlas.width,y+height)).save(buf,'PNG',optimize=True)
build_icons()
def encoded(data):return base64.b64encode(data).decode('ascii')
favicon=Path('icons/apple-touch-icon.png').read_bytes()
lines=json.loads(Path('voices/lines.json').read_text())
bank={}
def include(key,text,pet=None):
 assert lines[key]['text']==text and lines[key].get('pet')==pet, 'Regenera la voz '+key
 bank[key]=encoded(Path('voices',key+'.mp3').read_bytes())
for i,card in enumerate(catalog['lessons']):
 include('word-'+card['word'],card['word'],i%2)
 include('phrase-'+card['word'],card['sentence'],i%2)
for book in catalog['books']:
 for i,page in enumerate(book['pages'],1):
  include(book['id']+'-'+str(i),page['text'],page['pet'])
for i,line in enumerate(catalog['greetings']):include('hello-'+str(i),line,i)
include('welcome',' '.join(catalog['greetings']))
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

capacity=estimacion()
free=256-capacity['bloques']
estimates=(f"Audio previsto · {capacity['bloques']} de 256 bloques. "
  f"{'Margen' if free>=0 else 'Exceso'} de {mib(abs(free)*BLOCK)} si se dispone de toda la zona compartida. "
  f"Fondos · {capacity['fondos']} de 245. Iconos · {mib(capacity['iconos_bytes'])} en RGB565. "
  f"MicroSD · {mib(capacity['sd_referencia_bytes'])} de imágenes y sonido antes de compilar. Saldo real sin medir.")
print(estimates)
html=(read('web.html').replace('ICON_DATA',encoded(favicon))
 .replace('/*CODE*/',modules+'\n'+read('rooms.js')+'\n'+read('web.js'))
 .replace('SPACE_DATA',estimates).replace('WEAR_ORIGIN',json.dumps(origin))
 .replace('SD_REFERENCE_BYTES',str(capacity['sd_referencia_bytes']))
 .replace('ATLAS_DATA',json.dumps(manifest,ensure_ascii=False)).replace('BASE64',encoded(buf.getvalue()))
 .replace('VOICE_CHANGE',str(lines['welcome']['change'])).replace('VOICE_BANK',json.dumps(bank,indent=1)))
worker=read('worker.js')
version=hashlib.sha256((html+worker).encode()+Path('manifest.webmanifest').read_bytes()
 +b''.join(p.read_bytes() for p in sorted(Path('icons').glob('*.png')))).hexdigest()[:14]
Path('index.html').write_text(html.replace('VERSION_KEY',version))
Path('sw.js').write_text(worker.replace('VERSION_KEY',version))
Path('OCUPACION.md').write_bytes(subprocess.check_output([sys.executable,'src/espacio.py']))
print(len(A),'assets,',Path('index.html').stat().st_size,'bytes')
