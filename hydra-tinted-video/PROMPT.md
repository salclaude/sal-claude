# CHARMS Hydra Fresh Tinted Moisturiser: 3 saiz (gold + hitam)

**Prinsip DNA:** Ilmu • Integriti • Manfaat. Bantu pilih saiz, tiada overclaim, tiada rasa takut.
**Rujukan gaya:** video 2 (hook, 30gm, 15gm, 5gm, CTA). **Footage & balang:** video 1.

| Masa | Teks | Kerja jualan |
|---|---|---|
| 0.0–3.5 | Nak cuba Hydra Tinted? / ADA 3 SAIZ! / Pilih ikut keperluan awak | Hook |
| 3.5–7.0 | 30gm / 2 – 3 bulan penggunaan / Dah serasi & pakai hari-hari | Pengguna tetap |
| 7.0–10.5 | 15gm / 1 – 2 bulan penggunaan / Muat dalam beg, senang bawa | Mudah dibawa |
| 10.5–14.0 | 5gm / Cukup untuk 2 minggu / Baru nak cuba? Mula di sini | Hilangkan rasa ragu |
| 14.0–18.0 | Pilih SAIZ AWAK! / Nak yang mana satu? / Tekan beg kuning di bawah | CTA |

## Caption TikTok

> Baru nak cuba atau dah serasi? Hydra Tinted ada 3 saiz 💛
> 5gm • 15gm • 30gm
> Awak team saiz mana? Komen 5, 15 atau 30 👇
> Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #hydratinted #tintedmoisturiser

## Prompt video (Claude / CapCut AI)

```
Edit Video A (footage produk sebenar) menjadi video TikTok 9:16, 1080x1920, 18 saat, 30fps, ikut struktur Video B.
0-3.5s: footage asal ditajamkan, produk tidak tertutup teks. Hook: "Nak cuba Hydra Tinted?" + "ADA 3 SAIZ!".
3.5-14s: tiga babak 3.5s (30gm, 15gm, 5gm). Latar = footage sama, kabur, hangat dan digelapkan.
Balang dipotong bersih dari Video A, masuk dari kanan dengan lantunan lembut, terapung perlahan, bayang lembut, kilauan gold halus.
14-18s: ketiga-tiga balang muncul satu demi satu dengan label saiz, CTA "Tekan beg kuning di bawah" berdenyut.
Tulisan: Poppins ExtraBold gold bergradien (#FFF0B2, #F7CD5C, #D69C26), garis tepi hitam #0E0B08.
Baris 2: kotak hitam tulisan gold. Baris 3: kotak gold tulisan hitam. Tiada warna teks lain.
Kekalkan bentuk, warna krim, label dan logo CHARMS yang asal. Bar kemajuan gold di bawah.
Ayat lembut, tiada overclaim. Keluarkan fail .vtt dengan masa dan ayat yang sama.
```

## Prompt gambar produk (AI image, guna foto sebenar sebagai rujukan)

```
Professional cosmetic product photography of the exact CHARMS Hydra Fresh Tinted Moisturiser jars in the reference photo.
Three open jars in three sizes (30g, 15g, 5g), creamy beige tinted texture visible, clear glass, white inner rim, polished gold lids.
Glossy black stone surface, deep black to warm gold gradient background, large softbox from upper left, thin gold rim light,
soft reflection, subtle gold bokeh. 85mm macro look, f/8, sharp label. Vertical 9:16, empty space in the top third for text.
Keep jar shape, proportions, label and logo exactly as in the reference. No added text, no extra products, no hands.
```

## Bina semula

`tajam.py` perlukan `models/x4v3.pth` (Real-ESRGAN realesr-general-x4v3) dan folder `up/`.

```
ffmpeg -i video1.mp4 f/a%03d.png
python3 tajam.py 4 f/a*.png                          # frame 1080 px dalam up/
python3 build.py f up <folder_font_Poppins>
```

Balang dalam `aset/` sudah siap. Untuk potong semula (`potong.py`), hasilkan frame 017 dan 060 dengan `full=1`.

## Versi slide produk: 5g, 15g, 30g

`GAYA=slide python3 build.py f up <folder_font_Poppins>` menghasilkan `CHARMS_Hydra_Tinted_slide_5g_15g_30g.mp4` + `.vtt`, cover, dan 3 slide PNG (boleh guna sebagai carousel TikTok).

```
Selepas hook, masukkan 3 slide produk studio, 3.5s setiap satu, susunan 5g, 15g, 30g. Slide masuk dari kanan.
Latar hitam dengan cahaya gold lembut di belakang produk, bingkai gold nipis berganda, podium bulat hitam dua tingkat bertepi gold.
Balang bertutup dari gambar rasmi 5g, 15g dan 30g di atas podium dengan bayang sentuhan; kilat cahaya melintasi balang sekali, zum perlahan 3%.
Slide akhir: ketiga-tiga saiz + label + "Tekan beg kuning di bawah". Tulisan gold dan hitam sahaja.
```

Tajuk depan (terus nampak dari frame pertama): **HYDRA TINTED / ADA 3 SAIZ! / Yang mana sesuai untuk awak?**

Slide produk hanya ada gambar dan label saiz (5gm, 15gm, 30gm), tanpa ayat atau tempoh penggunaan.

Versi dengan ayat bawah saiz (tempoh + ayat pendek): tambah `TEMPOH=1` (fail berakhir `_tempoh`).
Dalam versi `_tempoh`, tulisan dalam kotak hitam berwarna putih; tajuk dan kotak bawah kekal gold.
