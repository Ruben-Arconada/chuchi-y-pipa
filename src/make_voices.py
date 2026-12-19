"""Generate takes locally, listen to them, then package the selected performances."""
import argparse
import json
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'output/natural'
TAKES = WORK / 'takes'
BANK = ROOT / 'voices'
RATE = 24000
# These two reference performances were created from scratch with VoiceDesign.
SPEAKERS = [
    ('chuchi', '¡Hola! ¿Jugamos un ratito? Soy Chuchi. Al salir de casa vi el cielo en un charco.'),
    ('pipa', '¡Yo quiero leer un cuento contigo! Soy Pipa. Anoche, la Luna me siguió hasta casa.'),
]


def script():
    source = '\n'.join((ROOT/'src'/f'{file}.js').read_text() for file in ('reading','stories','dialogue'))
    data = json.loads(subprocess.check_output(
        ['node','-e',source+'\nconsole.log(JSON.stringify({lessons,books,greetings}))']))
    lines = {}
    for i, card in enumerate(data['lessons']):
        word = card['word']
        lines['word-'+word] = dict(text=word, pet=i%2)
        lines['phrase-'+word] = dict(text=card['sentence'], pet=i%2)
    for book in data['books']:
        for i, page in enumerate(book['pages'],1):
            lines[f"{book['id']}-{i}"] = dict(text=page['text'], pet=page['pet'])
    for i, text in enumerate(data['greetings']):
        lines[f'hello-{i}'] = dict(text=text, pet=i)
    return lines


def prompt(key, text):
    return (text.replace('—','').replace('«','').replace('»','')
            .replace('me · sa','Me... sa.').strip() + ('.' if key.startswith('word-') else ''))


def record(lines, keys, seed):
    os.environ['HF_HUB_OFFLINE'] = '1'
    from mlx_audio.tts.utils import load
    import mlx.core as mx
    model = load(str(WORK/'base'))
    TAKES.mkdir(exist_ok=True, parents=True)
    for pet, (speaker, transcript) in enumerate(SPEAKERS):
        reference = subprocess.check_output(['ffmpeg','-loglevel','error','-i',
            str(ROOT/'src/speakers'/f'{speaker}.flac'),'-ar',str(RATE),'-ac','1','-f','f32le','pipe:1'])
        short_lines = ('phrase-', 'word-', 'hello-')
        for group, (prefix, limit) in enumerate([(None,139),
                                                 ('phrase-',65),('word-',41),('hello-',70)]):
            ids = [k for k in keys if lines[k]['pet']==pet and
                   (k.startswith(prefix) if prefix else not k.startswith(short_lines))]
            if not ids:
                continue
            mx.random.seed(seed + group + pet*13)
            for out in model.batch_generate(
                    texts=[prompt(key,lines[key]['text']) for key in ids],
                    ref_audio=mx.array(np.frombuffer(reference,dtype='<f4').copy()),
                    ref_text=transcript, lang_code='spanish', temperature=.65,
                    top_k=34, top_p=.94, max_tokens=limit):
                key = ids[out.sequence_idx]
                if out.token_count >= limit-1 or out.sample_rate != RATE:
                    raise RuntimeError(f'Revisa la duración de {key}')
                wavfile.write(TAKES/f'{key}.wav',RATE,np.asarray(out.audio,dtype='float32'))
                (TAKES/f'{key}.json').write_text(json.dumps(lines[key],ensure_ascii=False))
                print(key,flush=True)


def edit(key, pet):
    sr, samples = wavfile.read(TAKES/f'{key}.wav')
    if sr != RATE or samples.ndim != 1:
        raise ValueError(key)
    y = samples.astype(float)
    if np.issubdtype(samples.dtype,np.integer):
        y /= np.iinfo(samples.dtype).max
    if not np.isfinite(y).all() or np.max(abs(y)) < .001:
        raise ValueError('Toma vacía: '+key)
    # Trim only the outer silence. Preserve breaths, inflection and inner pauses.
    y /= np.max(abs(y))
    voiced = np.where(np.abs(y)>.007)[0]
    y = y[max(0,voiced[0]-2200):voiced[-1]+3650]
    if pet==0:
        y = resample_poly(y,100,89)
    size = int(RATE*.009)
    y[:size] *= np.linspace(0,1,size)
    y[-size:] *= np.linspace(1,0,size)
    return np.r_[np.zeros(480), y*.87/max(abs(y)), np.zeros(1550)]


def encode(key, samples):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(RATE),
        '-ac','1','-i','pipe:0','-map_metadata','-1','-c:a','libmp3lame','-b:a','80k',
        str(BANK/(key+'.mp3'))], input=samples.astype('<f4').tobytes(),check=True)


def accept(lines, keys):
    catalog = json.loads((BANK/'lines.json').read_text()) if len(keys)<len(lines) else {}
    audio = {}
    for key in keys:
        if json.loads((TAKES/f'{key}.json').read_text()) != lines[key]:
            raise ValueError('Texto o personaje distinto: '+key)
        audio[key] = edit(key,lines[key]['pet'])
        catalog[key] = lines[key]
    if 'hello-0' in audio:
        a,b = audio['hello-0'],audio['hello-1']
        audio['welcome'] = np.r_[a,np.zeros(round(.24*RATE)),b]
        catalog['welcome'] = dict(text=' '.join(lines[f'hello-{i}']['text'] for i in [0,1]),
                                  change=round(len(a)/RATE+.16,3))
    for key, samples in audio.items():
        encode(key,samples)
    (BANK/'lines.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--accept',action='store_true',help='Use the reviewed local takes')
    parser.add_argument('--seed',type=int,default=22)
    parser.add_argument('ids',nargs='*')
    args = parser.parse_args()
    lines = script()
    selected = args.ids or list(lines)
    if set(selected)-lines.keys():
        parser.error('Identificador de audio desconocido')
    if any(key.startswith('hello-') for key in selected):
        selected = list(dict.fromkeys([*selected,'hello-0','hello-1']))
    if args.accept:
        accept(lines,selected)
    else:
        record(lines,selected,args.seed)
