"""Render Spanish character voices locally with Piper and Praat. No model is shipped."""
from pathlib import Path
import json, os, re, subprocess, sys
import numpy as np
from piper_tts import PiperVoice, SynthesisConfig
from parselmouth import Sound
from parselmouth.praat import call
from scipy.signal import butter, sosfilt

os.chdir(Path(__file__).resolve().parents[1])
work=Path('output/voices')
target=Path('voices')
target.mkdir(exist_ok=True)
voice=PiperVoice.load(str(work/'sharvard.onnx'))
sr=voice.config.sample_rate

def pause(seconds):
 return np.zeros(round(seconds*sr))

def inflect(sound,question):
 # Shape the end of a question or the first stresses of an exclamation.
 pitch=sound.to_pitch(time_step=.01,pitch_floor=100,pitch_ceiling=550)
 voiced=pitch.xs()[pitch.selected_array['frequency']>0]
 if len(voiced)<3:return sound
 start,last=voiced[0],voiced[-1]
 if question:
  points=[0,.25,.9,1]
  scale=[1,.94,1.34,1.31]
  start=max(start,last-.31)
 else:
  points=[0,.15,.4,1]
  scale=[.96,1.17,1.075,.93]
 obj=call(sound,'To Manipulation',.01,100,550)
 tier=call(obj,'Extract pitch tier')
 for j in range(1,call(tier,'Get number of points')+1):
  x=call(tier,'Get time from index',j)
  factor=np.interp((x-start)/(last-start),points,scale)
  call(tier,'Multiply frequencies',x-.00001,x+.00001,factor)
 call([tier,obj],'Replace pitch tier')
 return call(obj,'Get resynthesis (overlap-add)')

def part(text,pet,length):
 # Punctuation and silence are independent from the text printed on the page.
 prompt=text.replace('—',' ').replace('«','').replace('»','').strip()
 lo,hi,formant,pitch,spread=[
  (74,332,1.305,222,1.19),
  (106,432,1.196,280,1.18)
 ][pet]
 cfg=SynthesisConfig(speaker_id=pet,length_scale=length,noise_scale=.43,noise_w_scale=.23)
 chunks=[c.audio_float_array for c in voice.synthesize(prompt,cfg)]
 x=np.concatenate([pause(.045),*chunks,pause(.08)])
 y=call(Sound(x,sr),'Change gender',lo,hi,formant,pitch,spread,1.)
 if prompt.endswith('?') or prompt.startswith('¡'):
  y=inflect(y,prompt.endswith('?'))
 a=sosfilt(butter(2,95,fs=sr,btype='high',output='sos'),y.values[0])
 a/=max(.01,np.percentile(np.abs(a),99.8))
 return np.tanh(.78*a)*.92

def render(text,pet,kind):
 parts=re.split(r'(?<=[.!?])\s+| · ',text) if kind!='word' else [text+'.']
 length={'story':1.26,'word':1.42,'phrase':1.35,'hello':1.20}[kind]
 audio=[pause(.025)]
 for idx,p in enumerate(parts):
  if idx:audio.append(pause(.13 if kind=='hello' else .23))
  if p in ['me','sa']:audio.append(part(p+'.',pet,1.54))
  else:audio.append(part(p,pet,length))
 audio.append(pause(.105))
 return np.concatenate(audio)

# Hand-scored pitch (Hz) and syllable lengths for the two fixed greetings.
# A little more time on "hola" and a rising question help distinguish the turns.
def greeting(samples,pet):
 sound=Sound(samples,sr)
 pitch,pace=[
  ([(.06,229),(.12,269),(.17,307),(.22,287),(.31,229),(.4,213),(.8,209),
    (.96,229),(1.04,289),(1.1,281),(1.2,252),(1.38,227),(1.45,218),
    (1.53,232),(1.62,213),(1.7,210),(1.8,274),(1.88,321),(1.91,310)],
   [(0,1.52),(.36,1.55),(.41,.57),(.7,.57),(.78,1.18),(1.26,1.23),
    (1.45,1.01),(1.61,1.22),(1.83,1.55),(1.96,1.04)]),
  ([(.1,269),(.24,373),(.37,328),(.45,303),(.56,310),(.66,265),
    (.77,247),(.89,315),(.95,308),(1.,300),(1.1,256),(1.16,258),
    (1.25,297),(1.30,346),(1.36,308),(1.50,254),(1.55,256),
    (1.66,278),(1.7,319),(1.8,274),(1.92,231)],
   [(0,1),(.26,1.25),(.41,1.08),(.98,1.18),(1.12,1.04),
    (1.6,1.09),(1.73,1.34),(1.96,1.05)])
 ][pet]
 man=call(sound,'To Manipulation',.01,112,496)
 for name,points in [('Pitch',pitch),('Duration',pace)]:
  tier=call('Create '+name+'Tier','saludo',sound.xmin,sound.xmax)
  for t,value in points:
   call(tier,'Add point',t*sound.duration/[2.18,2.24][pet],value)
  call([tier,man],'Replace '+name.lower()+' tier')
 out=call(man,'Get resynthesis (overlap-add)')
 out.scale_peak(.9)
 return out.values[0]

def encode(key,samples):
 assert np.isfinite(samples).all()
 subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0',
  '-map_metadata','-1','-c:a','libmp3lame','-b:a','64k',str(target/(key+'.mp3'))],
  input=samples.astype('<f4').tobytes(),check=True)
 Sound(samples,sr).save(str(work/(key+'.wav')),'WAV')
 print(key,round(len(samples)/sr,2),flush=True)

source='\n'.join(Path('src',s+'.js').read_text() for s in ['reading','stories','dialogue'])
data=json.loads(subprocess.check_output(['node','-e',source+'\nconsole.log(JSON.stringify({lessons,books,greetings}))']))
lines={}
for i,item in enumerate(data['lessons']):
 word=item['word']
 lines['word-'+word]=(word,i%2,'word')
 lines['phrase-'+word]=(item['sentence'],i%2,'phrase')
for book in data['books']:
 for i,page in enumerate(book['pages']):
  lines[book['id']+'-'+str(i+1)]=(page['text'],page['pet'],'story')
for i,text in enumerate(data['greetings']):
 lines['hello-'+str(i)]=(text,i,'hello')
only=set(sys.argv[1:])
assert only<=lines.keys()
if any(key.startswith('hello-') for key in only):
 only.update(['hello-0','hello-1'])
catalog=json.loads((target/'lines.json').read_text()) if only else {}
for key,(text,pet,kind) in lines.items():
 if not only or key in only:
  samples=render(text,pet,kind)
  if kind=='hello':samples=greeting(samples,pet)
  encode(key,samples)
  catalog[key]={'text':text,'pet':pet}
if not only or any(key.startswith('hello-') for key in only):
 a,b=[Sound(str(work/f'hello-{i}.wav')).values[0] for i in [0,1]]
 encode('welcome',np.r_[a,pause(.22),b])
 catalog['welcome']={'text':' '.join(data['greetings']),'change':round(len(a)/sr+.18,3)}
(target/'lines.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
