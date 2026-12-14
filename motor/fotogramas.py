#!/usr/bin/env python3
"""Saca fotogramas de una videollamada para que Claude vea el lenguaje corporal.

Uso:
  python3 fotogramas.py llamada.mp4 --salida carpeta/ [--cada 30] [--en 12:30,14:05] [--ventana 4]

--cada N     un fotograma cada N segundos de toda la llamada (para ver la evolución).
--en T1,T2   momentos clave (mm:ss o hh:mm:ss): saca 3 fotogramas alrededor de cada uno
             (T - ventana, T, T + ventana) para ver la reacción.
Necesita ffmpeg y ffprobe instalados. Solo usa la librería estándar de Python.
"""
import argparse, os, subprocess, sys, shutil


def a_seg(t):
    p = [float(x) for x in t.strip().split(':')]
    s = 0.0
    for x in p:
        s = s * 60 + x
    return s


def a_txt(s):
    s = int(round(s))
    h, m, x = s // 3600, (s % 3600) // 60, s % 60
    return f'{h:02d}-{m:02d}-{x:02d}' if h else f'{m:02d}-{x:02d}'


def duracion(video):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        sys.exit(f'No pude leer la duración de {video}: {r.stderr.strip()}')


def sacar(video, t, ruta):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1',
                    '-vf', 'scale=960:-2', '-q:v', '4', ruta], check=False)
    return os.path.exists(ruta)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video')
    ap.add_argument('--salida', default='fotogramas')
    ap.add_argument('--cada', type=float, default=0)
    ap.add_argument('--en', default='')
    ap.add_argument('--ventana', type=float, default=4)
    a = ap.parse_args()
    for b in ('ffmpeg', 'ffprobe'):
        if not shutil.which(b):
            sys.exit(f'Falta {b}. En Mac: brew install ffmpeg')
    if not os.path.exists(a.video):
        sys.exit(f'No existe {a.video}')
    dur = duracion(a.video)
    os.makedirs(a.salida, exist_ok=True)
    tiempos = []
    if a.cada > 0:
        t = 0.0
        while t < dur:
            tiempos.append(('general', t)); t += a.cada
    for m in [x for x in a.en.split(',') if x.strip()]:
        c = a_seg(m)
        for d in (-a.ventana, 0, a.ventana):
            if 0 <= c + d < dur:
                tiempos.append((f'clave-{a_txt(c)}', c + d))
    if not tiempos:
        sys.exit('Dime --cada N o --en mm:ss,mm:ss')
    hechos = []
    for tipo, t in sorted(tiempos, key=lambda x: x[1]):
        nombre = f'{a_txt(t)}_{tipo}.jpg'
        if sacar(a.video, t, os.path.join(a.salida, nombre)):
            hechos.append(f'{a_txt(t).replace("-", ":")}\t{tipo}\t{nombre}')
    with open(os.path.join(a.salida, 'indice.txt'), 'w') as f:
        f.write('\n'.join(hechos) + '\n')
    print(f'{len(hechos)} fotogramas en {a.salida} (duración {a_txt(dur).replace("-", ":")})')


if __name__ == '__main__':
    main()
