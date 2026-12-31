# CHARMS Hydra Fresh: bahan berpusing keliling kotak

Adegan 3D (three.js) 1080x1920, 12.5 saat, 30 fps, tanpa audio (lagu ditambah dalam TikTok).

| Masa | Adegan | Teks |
|---|---|---|
| 0.0-3.3 | Kotak terapung, buih bahan mengelilingi | 3 bahan dalam satu kotak! |
| 3.2-4.9 | Aloe Vera di depan | Bantu melembapkan & beri rasa segar |
| 5.4-7.1 | Olive Oil di depan | Bantu kunci kelembapan, kulit terasa lembut |
| 7.6-9.3 | Vitamin E di depan | Antioksidan, bantu jaga kulit dari kekeringan |
| 9.4-12.5 | Kotak mendarat atas podium | Hydra Fresh Tinted Moisturiser SPF50+ PA++++ |

Label kotak diambil daripada footage sebenar kotak 5g. Sisi kotak dibuat kuning kosong (belum ada foto sisi yang jelas).

## Bina semula

```bash
cd hydra-video/web && npm i three && mkdir -p ../frames
python3 -m http.server 8123 --bind 127.0.0.1 &
node shot.js r 0 1 375
ffmpeg -framerate 30 -i ../frames/%04d.jpg -c:v libx264 -crf 17 -pix_fmt yuv420p ../output/DRAF_Hydra_bahan_berpusing.mp4
```
