#!/bin/bash
# gabung_suara.sh <footage bercakap> <folder_frame_3D> <folder_teks> <hook 1|2> <output.mp4>
# hook (suara) | bahan 3D | footage demo (suara) | cuba 5g + CTA. Suara asal kekal pada babak footage sahaja.
set -e
V=$1; F=$2; T=$3; H=$4; O=$5
A0=10.55; AN=124
if [ $H = 1 ]; then D0=4.0; DN=117; else D0=7.9; DN=80; fi
al=$(echo "$AN/30"|bc -l); dl=$(echo "$DN/30"|bc -l)
C="crop=354:630:100:0,scale=1080:1920:flags=lanczos,unsharp=7:7:0.6,setsar=1,format=yuv420p"
S="scale=out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p,setpts=N/30/TB"
N="aresample=48000,aformat=channel_layouts=stereo"
ffmpeg -v error -y -ss $A0 -t $al -i "$V" -ss $D0 -t $dl -i "$V" -framerate 30 -start_number 81 -i "$F/%04d.jpg" -framerate 30 -start_number 344 -i "$F/%04d.jpg" -i "$T/teks$H.png" -i "$T/demo$H.png" -f lavfi -t 8.766667 -i anullsrc=r=48000:cl=stereo -f lavfi -t 5.533333 -i anullsrc=r=48000:cl=stereo -filter_complex "
[0:v]fps=30,tpad=stop_mode=clone:stop=30,trim=end_frame=$AN,$C[a];[a][4:v]overlay,format=yuv420p,setsar=1[A];
[1:v]fps=30,tpad=stop_mode=clone:stop=30,trim=end_frame=$DN,$C[d];[d][5:v]overlay,format=yuv420p,setsar=1[D];
[2:v]trim=end_frame=263,$S[B];[3:v]$S[E];
[0:a]volume=15dB,alimiter=limit=0.85:level=0,$N,afade=in:d=0.04,afade=out:st=$(echo "$al-0.1"|bc -l):d=0.1[aa];
[1:a]volume=15dB,alimiter=limit=0.85:level=0,$N,afade=in:d=0.04,afade=out:st=$(echo "$dl-0.1"|bc -l):d=0.1[da];
[A][aa][B][6:a][D][da][E][7:a]concat=n=4:v=1:a=1[v][s]" -map "[v]" -map "[s]" -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset fast -crf 17 -c:a aac -b:a 160k -movflags +faststart "$O"
