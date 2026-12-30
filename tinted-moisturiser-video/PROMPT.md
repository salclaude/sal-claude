# CHARMS Hydra Fresh Tinted Moisturiser: Year End Sale

**DNA CHARMS:** Ilmu • Integriti • Manfaat. Tiada overclaim; saiz percuma (5gm) ditulis jelas.
**Gaya:** video 2 (merah-emas, sinar, konfeti, sarikata putih + emas). 14.9 saat, 1080×1920, senyap.

## Prompt ulang edit

```
Edit Video 1 (talking head pegang produk) jadi iklan TikTok 9:16, 1080x1920, 15 saat, tanpa audio.
Ikut gaya Video 2: maroon #4A0612 + emas #FFD640, font Montserrat Black, pil emas condong,
sinar emas di belakang tajuk, konfeti ringan (jangan tutup muka atau produk), tajuk "pop" masuk.
Jangan ubah muka atau kulit. Flip video supaya label CHARMS boleh dibaca. Buang watermark akaun sendiri.
Tajuk di atas kepala, sarikata di bawah dagu, putih dengan kata kunci emas, ikut masa pertuturan.

0.0-2.4   HOOK: YEAR END SALE / HARGA PROMO!            | Hai korang! Ada harga promo tau
2.4-4.2   Muka + produk, zum rapat sedikit              | Kalau tak checkout, rugi sangat!
4.2-5.9   SATU KRIM / 3 FUNGSI!                         | Krim ni ada 3 fungsi
5.9-9.8   ✓ Moisturiser ✓ Sunscreen SPF50+ PA++++ ✓ BB Cream (muncul satu-satu ikut sebutan)
          | Moisturiser, sunscreen dan juga BB cream > Tak payah dah nak beli asing-asing
9.8-12.3  Slide maroon + poster: BELI 2 PERCUMA 1 (5gm) | Jimat poket korang! > Cepat tengok kat beg kuning
12.3-14.9 CTA: SEMENTARA STOK ADA! / TEKAN BEG KUNING, anak panah ke bawah | Cepat checkout!

DNA CHARMS: ilmu, integriti, manfaat. Jangan janji hasil rawatan atau kesan segera.
Keluarkan juga fail .vtt yang sepadan dengan masa sarikata.
```

## Caption TikTok

> SATU KRIM, 3 FUNGSI 💛 Moisturiser, sunscreen SPF50+ PA++++ dan BB cream dalam satu balang.
> CHARMS Hydra Fresh Tinted Moisturiser: Beli 2 Percuma 1 (saiz 5gm), sementara stok ada.
> Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #hydrafreshtintedmoisturiser #tintedmoisturiser #yearendsale

## Bina semula

Font Montserrat (dan Italic) variable dari Google Fonts:

```
python3 build.py <video1.mp4> <video2.mp4> output <folder_font>
```

## Versi dengan suara asal (`output/CHARMS_Tinted_Moisturiser_YES_suara.mp4`)

```
ffmpeg -i output/CHARMS_Tinted_Moisturiser_YES.mp4 -i <video1.mp4> -map 0:v -map 1:a -c:v copy -af "highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,apad" -c:a aac -b:a 192k -t 14.933 -movflags +faststart output/CHARMS_Tinted_Moisturiser_YES_suara.mp4
```
