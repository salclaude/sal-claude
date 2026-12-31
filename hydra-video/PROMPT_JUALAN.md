# Prompt: VTT jualan + render (CHARMS Hydra Fresh)

## 1. Prompt tulis VTT jualan

Tukar bahagian dalam [ ] untuk produk atau hook lain.

```
Tulis fail WEBVTT Bahasa Melayu santai untuk video TikTok 17 saat yang menjual
[CHARMS Hydra Fresh Tinted Moisturiser SPF50+ PA++++].
Sasaran: wanita 30-55 tahun. Masalah utama: [muka berminyak tapi rasa kering].

Ikut 7 babak ini:
1. 0.0-2.7   HOOK: soalan masalah yang pelanggan sendiri sebut
2. 2.7-5.2   PENYELESAIAN: satu produk, faedah utama [pelembap + tint + SPF50+ PA++++]
3. 5.2-7.0   BAHAN 1: [Aloe Vera] + satu manfaat
4. 7.4-9.2   BAHAN 2: [Olive Oil] + satu manfaat
5. 9.6-11.4  BAHAN 3: [Vitamin E] + satu manfaat
6. 11.5-13.7 HILANGKAN RAGU: [Takut tak serasi? Cuba 5g dulu!]
7. 13.8-17.0 CTA: nama produk + "Tekan beg kuning" + [Ada 3 saiz]

Syarat:
- Maksimum 2 baris setiap babak, setiap baris bawah 45 huruf.
- Satu mesej sahaja setiap babak.
- Guna "bantu" dan "terasa". Jangan janji sembuh, putih, hilang jeragat atau hasil segera.
- Jangan reka harga, diskaun, stok atau testimoni.
- Jangan kata produk melindungi daripada visible light.
- Teks VTT mesti sama dengan teks dalam video.
```

## 2. Prompt render video

```
Render video 3D 9:16, 1080x1920, 30fps, 17 saat, tanpa audio.
Dewan mewah gelap berlampu emas, podium marmar, pancaran cahaya dari atas, habuk emas.
Kotak kuning CHARMS Hydra Fresh yang SEBENAR terapung di tengah; jangan ubah tulisan label.
Aloe vera, zaitun dan kapsul vitamin E dalam buih kaca berpusing keliling kotak.
Buih kecil: titisan minyak dan daun zaitun.
0-5.2s: semua bahan berpusing, kamera perlahan-lahan mendekat.
5.2-11.4s: setiap bahan berhenti di depan kotak ikut masa dalam VTT.
11.4-13s: kotak mendarat atas podium, 3 bahan tersusun di atas kotak.
13.8-17s: butang kuning "Tekan beg kuning" berdenyut.
Teks Poppins ExtraBold putih, kata kunci emas #FFD66B. Label kotak mesti sentiasa boleh dibaca.
Teks dan masa ikut fail VTT: [tampal VTT di sini]
```

## 3. Hook lain untuk diuji (tukar babak 1 sahaja)

| Hook | Baris kedua |
|---|---|
| Kenapa makeup cepat pecah? | Cuba semak hidrasi kulit dulu |
| Sehari suntuk dalam aircond? | Kulit pun boleh rasa dahaga |
| Malas pakai banyak lapis? | Pagi kelam-kabut, nak cepat siap |

## 4. Caption

MUKA BERMINYAK TAPI RASA KERING? 💧
Mungkin kulit tengah dahaga. Hydra Fresh ada pelembap, tint dan SPF50+ PA++++ dalam satu krim, dengan Aloe Vera, Olive Oil & Vitamin E untuk bantu kulit terasa lembap.
Takut tak serasi? Cuba saiz 5g dulu 💛
Ada 3 saiz, tekan beg kuning 🛒

#charmscosmeticskincare #hydrafresh #kulitdahaga #tintedmoisturiser #charmslover

### Caption hook 2

KENAPA MAKEUP CEPAT PECAH? 💄
Cuba semak hidrasi kulit dulu. Bila kulit terasa lembap, makeup nampak lebih kemas. Hydra Fresh ada pelembap, tint dan SPF50+ PA++++ dalam satu krim.
Takut tak serasi? Cuba saiz 5g dulu 💛 Tekan beg kuning 🛒

#charmscosmeticskincare #hydrafresh #makeuppecah #tintedmoisturiser #charmslover

### Caption hook 3

SEHARI SUNTUK DALAM AIRCOND? ❄️
Kulit pun boleh rasa dahaga. Hydra Fresh dengan Aloe Vera, Olive Oil & Vitamin E bantu kulit terasa lembap dan selesa.
Takut tak serasi? Cuba saiz 5g dulu 💛 Tekan beg kuning 🛒

#charmscosmeticskincare #hydrafresh #kulitkering #aircond #tintedmoisturiser

### Caption hook 4

MALAS PAKAI BANYAK LAPIS? 🙋‍♀️
Pelembap + tint + SPF50+ PA++++ dalam satu krim. Senang untuk pagi yang kelam-kabut!
Takut tak serasi? Cuba saiz 5g dulu 💛 Tekan beg kuning 🛒

#charmscosmeticskincare #hydrafresh #rutinpagi #tintedmoisturiser #spf50

## 5. Bina semula

```bash
V=jualan OUT=frames node shot.js r 0 1 510
```

Tambah `HOOK=2`, `3` atau `4` untuk hook lain. Langkah penuh ada dalam README.md.

## 6. Versi gabung (footage orang + kotak Hydra 3D)

Susunan: hook atas footage → bahan 3D → footage demo → cuba 5g → tekan beg kuning.

- Hook 1 & 2: `web/gabung_suara.sh <footage> <folder frame 3D> <folder teks> <1|2> <output.mp4>` (suara asal kekal)
- Hook 3 & 4: `web/gabung.sh <footage> <folder frame 3D> <folder teks> <3|4> <output.mp4>` (tanpa bunyi)

Teks PNG dibuat dengan `node teks.js` semasa server tempatan berjalan. Masa potongan dalam skrip khusus untuk footage asal.
