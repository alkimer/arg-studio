set -e
cd "$(dirname "$0")"
/opt/anaconda3/bin/python3 pruebas.py
ffmpeg -v error -y -ss 46.666667 -i ../mashup-candidato-3/idiomas/MASHUP-CANDIDATO-3-EN-v02.mp4 -i Cristian-5-estilos.mp4 -filter_complex "[0:v]trim=end_frame=1,setpts=PTS-STARTPTS,scale=640:360[a];[1:v]select='eq(mod(n,102),74)',setpts=N/(24*TB),scale=640:360[b];[a][b]concat=n=2:v=1:a=0,tile=2x3:padding=4:color=black" -frames:v 1 -q:v 2 Cristian-comparativa.jpg
ffprobe -v error -show_entries stream=duration,nb_frames Cristian-5-estilos.mp4
