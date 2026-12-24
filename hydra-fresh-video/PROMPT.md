# CHARMS Hydra Fresh Tinted Moisturiser 5g: prompt & caption

Ikut Brand Guideline CHARMS 2026: Hook → Problem → Solution → Evidence → Expectation → CTA.
Tiada overclaim, tiada ayat menakutkan, tiada janji hasil segera.

## Prompt edit (Claude / CapCut AI)

```
Jadikan footage produk ini video jualan TikTok 9:16, 1080x1920, ~21 saat, perlahankan 1.2x.
Produk: CHARMS Hydra Fresh Tinted Moisturiser SPF50+ PA++++, saiz 5g.

GAYA: Poppins Bold. Ayat utama hitam atas plat putih bucu bulat; baris aksen putih atas plat
merah #E8263C. Semua teks di bahagian atas (y 170-500), jangan tutup balang produk.
ANIMASI: setiap baris masuk secara slide selang-seli dari kanan dan kiri (0.38s, ease-out,
jarak 0.16s antara baris), keluar secara slide ke sisi bertentangan (0.22s).

BABAK:
0.0-2.8   "Pagi kalut," / "masih pakai 3 produk?" / merah: "Tengok balang kecil ni"
2.8-5.4   "Pelembap. Sunscreen. Tint." / merah: "Selalu ada satu yang tertinggal"
5.4-8.0   "3 DALAM 1" / "Hydra Fresh Tinted Moisturiser" / merah: "SPF50+ PA++++ • 5g"
8.0-15.6  "Apa ada dalam ni?" + 4 kad bahan di bawah balang, 1.9s setiap satu
15.6-18.0 "Terasa lembap. Ada SPF50+." / "Nampak lebih sekata." / merah: "Halal • Dermatologically Tested"
18.0-20.9 "Satu balang," / "siap untuk keluar rumah" / merah: "Saiz 5g, senang dibawa"
          + butang merah "TEKAN BEG KUNING"

KAD BAHAN: latar krim #FFFBF2, bingkai emas #C89548, gambar bahan di kiri, label merah "BAHAN 1/4",
nama bahan ExtraBold, garis emas, satu manfaat. Slide masuk dari kanan, keluar ke kiri.
1 Aloe Vera: Bantu kulit terasa lembap & segar
2 Olive Oil: Bantu kulit terasa lembut & selesa
3 Vitamin E: Antioksidan untuk menyokong kulit
4 Iron Oxides: Sokong perlindungan cahaya tampak

Keluarkan juga fail .vtt yang sepadan dengan masa setiap teks.
```

## Prompt gambar bahan (Canva AI, 1:1)

```
Premium skincare ingredient photograph: [BAHAN], centred, soft daylight, clean warm cream
background, macro, elegant and minimal, no text, no packaging
```

[BAHAN]: fresh cut aloe vera leaves with clear gel and water droplets · small clear glass bowl of golden
olive oil with green olives and an olive leaf sprig · translucent golden vitamin E oil softgel capsules with
a glossy golden oil drop · small mounds of fine iron oxide mineral pigment powder in beige, ochre and terracotta

## Caption TikTok

> PAGI KALUT, MASIH PAKAI 3 PRODUK? ☀️
> Hydra Fresh Tinted Moisturiser CHARMS gabungkan pelembap, SPF50+ PA++++ dan tint semula jadi dalam satu balang.
> Ada Aloe Vera, Olive Oil, Vitamin E dan Iron Oxides 🌿
> Saiz 5g, senang dibawa. Sapu semula kalau lama di luar ya.
> Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #charmshalaljakim #hydrafresh #tintedmoisturiser #sunscreenmalaysia

## Bina semula

`python3 build.py <footage.mp4> output <folder_font_Poppins>`
