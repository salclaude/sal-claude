#!/bin/bash
# gabung.sh <footage> <folder_frame_3D> <folder_teks> <hook 3|4> <output.mp4>
# 0-2.7 footage+hook | 2.7-11.47 bahan 3D | 11.47-14.47 footage demo | 14.47-20 cuba 5g + CTA
set -e
V=$1; F=$2; T=$3; H=$4; O=$5
KIRI="crop=370:658:94:80"; KANAN="crop=376:668:0:60"   # crop elak tanda air
UP="scale=1080:1920:flags=lanczos,unsharp=7:7:0.6,setsar=1,format=yuv420p"
if [ $H = 3 ]; then A="fps=30,trim=start_frame=0:end_frame=81,setpts=PTS-STARTPTS,$KIRI,$UP[a]"
  D="[0:v]fps=30,trim=start_frame=357:end_frame=447,setpts=PTS-STARTPTS,$KANAN,$UP[d]"
else A="fps=30,trim=start_frame=108:end_frame=189,setpts=PTS-STARTPTS,$KANAN,$UP[a]"
  D="[0:v]fps=30,trim=start_frame=270:end_frame=315,setpts=PTS-STARTPTS,$KANAN,$UP[d1];[0:v]fps=30,trim=start_frame=402:end_frame=447,setpts=PTS-STARTPTS,$KANAN,$UP[d2];[d1][d2]concat=n=2:v=1[d]"; fi
S="scale=out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p"
ffmpeg -v error -y -i "$V" -framerate 30 -start_number 81 -i "$F/%04d.jpg" -framerate 30 -start_number 344 -i "$F/%04d.jpg" -loop 1 -framerate 30 -t 2.7 -i "$T/teks$H.png" -loop 1 -framerate 30 -t 3 -i "$T/teks_demo.png" -filter_complex "
[0:v]$A;$D;[3:v]format=rgba,fade=out:st=2.4:d=0.3:alpha=1[t];[4:v]format=rgba,fade=in:st=0.1:d=0.3:alpha=1[u];
[a][t]overlay=shortest=1,format=yuv420p,setsar=1,fps=30,settb=1/30[A];[d][u]overlay=shortest=1,format=yuv420p,setsar=1,fps=30,settb=1/30[D];
[1:v]trim=end_frame=263,setpts=PTS-STARTPTS,$S,fps=30,settb=1/30[B];[2:v]$S,fps=30,settb=1/30[E];
[A][B][D][E]concat=n=4:v=1[v]" -map "[v]" -an -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset fast -crf 17 -movflags +faststart "$O"
