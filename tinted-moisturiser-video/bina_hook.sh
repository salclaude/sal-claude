#!/bin/bash
# Bina 5 video hook hidrasi + 1 hook UV. Guna: ./bina_hook.sh <video2> <video3> <foto_kotak> <video_3_saiz> <video_kereta> <folder_font>
V2=$1 V3=$2 BOX=$3 V4=$4 CAR=$5 FD=$6; cd "$(dirname "$0")"
n=(x kulit_dahaga makeup_pecah aircond 3_dalam_1 kenali uv_visible_light)
for h in ${H:-1 2 3 4 5 6}; do
  v=$V2; [[ $h =~ [1356] ]] && v=$CAR
  HOOK=$h MUZIK=$V2 NAMA=CHARMS_Hydra_hook${h}_${n[$h]} python3 build.py "$v" "$V3" "$BOX" "$V4" ${OUTD:-output/hook_hydra} "$FD" || exit 1
done
