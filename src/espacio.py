"""Mide los archivos del juego y estima por separado las áreas de la T5UID1."""
import argparse
import json
import math
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DWIN = ROOT / 'dwin-src'
MIB = 1024**2
BLOCK = 128 * 1024
CLUSTER = 4096
SCREEN = (480, 272)


def voice_pcm(path):
    """Bytes PCM a 32 kHz de una toma de make_voices.py, sin relleno del MP3."""
    data = path.read_bytes()
    # FFmpeg writes MPEG-2 Layer III mono at 24 kHz. Info follows the
    # 4-byte header and 9 bytes of side information. Each frame has 576 samples.
    i = data.find(b'Info')
    if (i < 13 or data[i-13:i-9] != b'\xff\xf3\x94\xc0'
            or data[i+4:i+8] != b'\0\0\0\x0f'
            or data[i+120:i+124] not in (b'Lavc', b'LAME')
            or int.from_bytes(data[i+12:i+16], 'big') != len(data) - i + 13):
        raise ValueError(f'Revisar el formato de {path.name} y el cálculo de duración')
    frames = int.from_bytes(data[i+8:i+12], 'big')
    # Gapless metadata in the LAME extension, two 12-bit sample counts.
    trim = int.from_bytes(data[i+141:i+144], 'big')
    samples = frames * 576 - (trim >> 12) - (trim & 4095)
    if samples <= 0:
        raise ValueError(f'No se puede medir {path.name}')
    return 2 * math.ceil(samples * 32000 / 24000)


def allocated(sizes, unit=CLUSTER):
    return sum(math.ceil(size / unit) * unit for size in sizes)


def estimacion():
    """Se puede llamar antes de empaquetar el HTML. Sin acceso a dispositivos."""
    assets = json.loads((DWIN / 'mapa.json').read_text(encoding='utf-8'))['recursos']
    bmps = [(DWIN / item['bmp']).stat().st_size for item in assets]
    backgrounds = sum((item['w'], item['h']) == SCREEN for item in assets)
    rgb565 = sum(item['w'] * item['h'] * 2 for item in assets)
    voices = ROOT / 'voices'
    keys = json.loads((voices / 'lines.json').read_text(encoding='utf-8'))
    mp3s = [voices / (name + '.mp3') for name in keys]
    pcm = [voice_pcm(file) for file in mp3s]
    wavs = []
    for file in sorted(DWIN.glob('*.wav')):
        with wave.open(str(file), 'rb') as wav:
            if wav.getparams()[:3] != (1, 2, 32000) or wav.getcomptype() != 'NONE':
                raise ValueError(f'Formato WAV inesperado en {file.name}')
        wavs.append(file.stat().st_size)
    audio = wavs + [size + 44 for size in pcm]
    return dict(
        fondos=backgrounds, iconos=len(assets) - backgrounds,
        bmp_bytes=sum(bmps), rgb565_bytes=rgb565,
        iconos_bytes=rgb565 - backgrounds * math.prod(SCREEN) * 2,
        voces=len(mp3s), mp3_bytes=sum(file.stat().st_size for file in mp3s),
        pcm_bytes=sum(pcm), efectos=len(wavs), wav_bytes=sum(wavs),
        bloques=allocated(audio, BLOCK) // BLOCK,
        sd_referencia_bytes=allocated(bmps + audio),
    )


def web_size():
    manifest = json.loads((ROOT / 'manifest.webmanifest').read_text(encoding='utf-8'))
    pages = {ROOT / name for name in ('index.html', 'manifest.webmanifest', 'sw.js')}
    pages.update(ROOT / icon['src'] for icon in manifest['icons'])
    return sum(file.stat().st_size for file in pages)


def mib(size):
    return f'{size / MIB:.2f} MiB'.replace('.', ',')


def balance(n, unit):
    return f'margen de {n} {unit}' if n >= 0 else f'exceso de {-n} {unit}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--libres-mib', type=float, help='Espacio libre medido en la microSD en MiB')
    parser.add_argument('--paquete', type=Path, help='Carpeta DWIN_SET ya compilada')
    parser.add_argument('--json', action='store_true', help='Datos en bytes para otras herramientas')
    args = parser.parse_args()
    d = estimacion()
    d['web_bytes'] = web_size()
    need = d['sd_referencia_bytes']
    if args.paquete:
        sizes = [f.stat().st_size for f in args.paquete.rglob('*') if f.is_file()]
        if not sizes:
            parser.error('No se encontró una carpeta con archivos')
        need = d['sd_paquete_bytes'] = allocated(sizes)
    if args.libres_mib is not None:
        if not math.isfinite(args.libres_mib) or args.libres_mib < 0:
            parser.error('El espacio libre debe ser un número finito positivo o cero')
        d['sd_libres_bytes'] = int(args.libres_mib * MIB)
        d['sd_saldo_bytes'] = d['sd_libres_bytes'] - need
    if args.json:
        print(json.dumps(d, indent=2))
        return
    print('# Espacio de Chuchi y Pipa\n')
    print(f"- La web ocupa {mib(d['web_bytes'])}, con los dibujos y las voces incluidos.")
    print(f"- Los {d['voces']} MP3 suman {mib(d['mp3_bytes'])}. En PCM mono a 32 kHz y 16 bits ocuparían {mib(d['pcm_bytes'])}.")
    print(f"- Los {d['efectos']} efectos WAV suman {mib(d['wav_bytes'])}.")
    print(f"- Los BMP de origen suman {mib(d['bmp_bytes'])}. Sus píxeles en RGB565 ocuparían {mib(d['rgb565_bytes'])}.")
    print('\n## Previsión para la DMT48270C043_06WT\n')
    print(f"- {d['fondos']} de 245 fondos, {balance(245 - d['fondos'], 'fondos')}.")
    print(f"- {d['iconos']} iconos con {mib(d['iconos_bytes'])} de píxeles frente a los 32 MiB de fuentes fuera de la zona de audio.")
    print(f"- Voces y efectos ocuparían {d['bloques']} de 256 bloques, {mib(d['bloques'] * BLOCK)} en la zona compartida de 32 MiB.")
    print(f"- Audio con {balance(256 - d['bloques'], 'bloques')} ({mib(abs(256 - d['bloques']) * BLOCK)}), suponiendo toda esa zona disponible.")
    if d['iconos_bytes'] > 32 * MIB:
        print('- Los iconos superarían la primera mitad de fuentes. Revisar la distribución junto al audio.')
    print('\n## Tarjeta de instalación\n')
    if args.paquete:
        print(f'Los archivos del paquete ocuparían {mib(need)} con unidades de 4 KiB.')
    else:
        print(f'Los BMP originales y los WAV estimados ocuparían {mib(need)} con unidades de 4 KiB. La cifra cambiará al compilar DWIN_SET.')
    if 'sd_saldo_bytes' in d:
        delta = d['sd_saldo_bytes']
        print(f"Partiendo de {mib(d['sd_libres_bytes'])} libres, {'quedarían' if delta >= 0 else 'faltarían'} {mib(abs(delta))} antes de contar directorios.")
    else:
        print('Espacio libre de la microSD sin medir.')
    print('\nLas estimaciones requieren comprobar la asignación de memoria y la reproducción en la placa. Véase [el método](ESPACIO.md).')


if __name__ == '__main__':
    main()
