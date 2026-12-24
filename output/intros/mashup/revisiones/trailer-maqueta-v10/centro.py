from pathlib import Path
import shutil
def centro(D,audio,duck,voice):
    wav=D/'Narracion-G-original.wav'
    if not wav.exists():
        src=next((Path.home()/'Downloads').glob('music-34s-4b16ca81cad8*.wav'),None)
        if not src or src.stat().st_size!=6528044: raise SystemExit('Falta el WAV original de 34 s.')
        shutil.copyfile(src,wav)
    x=audio(wav,True)
    assert len(x)==34*48000
    # Origen en segundos, fin y entrada en la línea de tiempo. Ajustar al escuchar.
    for a,b,start in [(0,4.7,25.57),(4.7,8.55,30.12),(8.55,12,34.35),(12,16.55,38.13),(16.55,23.15,67.43),(23.15,27.1,80.36),(27.5,30.85,109.95),(30.85,33.35,112.5)]:
        voice(x,a,b,start,.045)
    for points in [
        [(25.34,0),(25.85,-4),(30,-6),(33.7,-6),(34.18,-3),(34.72,-7),(42.35,-8),(43.4,0)],
        [(67.25,0),(67.78,-12),(73.55,-12),(73.99,0)],
        [(80.76,0),(81.03,-10),(83.32,-10),(83.89,0)],
        [(109.93,0),(110.35,-12),(112.92,-12),(113.1,0)]]:
        duck(0,points)
