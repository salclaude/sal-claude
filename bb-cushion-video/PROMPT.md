# CHARMS Hydrating BB Cushion — gabungan video 1 + 2

**Pilar DNA:** Lifestyle (rujuk storyboard 10 video CHARMS, video 9)
**Prinsip brand:** Ilmu • Integriti • Manfaat. Tiada overclaim, tiada rasa takut.
**Gaya rujukan:** video 3 (teks putih tebal di atas, baris merah di bawahnya, tukar ikut babak)

## Struktur video (22.9 saat, 1080×1920)

| Masa | Visual | Teks atas (putih / merah) | Slide bahan |
|---|---|---|---|
| 0.0–3.4 | Video 1: pegang cushion & kotak | Foundation cepat pecah & nampak kering? / *Save video ni untuk refer nanti!* | — |
| 3.4–5.6 | Video 1 | Kenalkan CHARMS Hydrating BB Cushion Foundation / *Ringan • Lembap • SPF30* | — |
| 5.6–7.2 | Video 1 | BB Cushion kita ada 2 shades ★ Light Me Up ★ Warm Me Up | — |
| 7.2–9.3 | Video 1 | This one shade Light Me Up / Untuk skin tone: / *Cerah ke cerah sederhana/ kuning langsat* | — |
| 9.3–11.4 | Video 1 | This one shade Warm Me Up / Untuk skin tone: / *Medium/ natural tone/ sawo matang* | — |
| 11.4–14.9 | Slide grafik | PILIH SHADE **IKUT KULIT** — bulatan warna Light Me Up (#E5C7AB) & Warm Me Up (#CCA884), Hydrating BB Cushion SPF30 | — |
| 14.9–16.9 | Video 2: buka cushion | Apa bahan dalam BB Cushion ni? / *Jom tengok satu-satu* | BAHAN 1/3 · 8X Hyaluronic Acids |
| 16.9–18.9 | Video 2 | (sama) | BAHAN 2/3 · Niacinamide |
| 18.9–20.9 | Video 2 | (sama) | BAHAN 3/3 · D-Panthenol |
| 20.9–22.9 | Video 2: swatch jari | Dah tahu shade mana sesuai? / *Tekan beg kuning sebelum sold out!* | CHARMS · SPF30 • Halal • Dermatologist Tested |

Tulisan asal video 2 ("NEW ARRIVALS 3 March") dibuang: hanya bahagian atas footage yang bersih digunakan, bahagian bawah diisi pantulan kabur footage yang sama.

## Caption TikTok

> FOUNDATION PECAH? MUNGKIN KULIT PERLU HIDRASI 💧
> CHARMS Hydrating BB Cushion dengan 8X Hyaluronic Acids, SPF30, Niacinamide dan D-Panthenol. Ada 2 shades: Light Me Up & Warm Me Up ✨ Siap solek pagi dalam masa singkat.
> Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #charmshalaljakim #hydratingbbcushion #solekanpecah

## Prompt untuk ulang edit yang sama (Claude / CapCut AI)

```
Gabungkan Video A (talking/hold produk) dan Video B (B-roll produk) menjadi satu video
TikTok 9:16, 1080x1920, ~20 saat. Ikut gaya video rujukan: teks Poppins Bold putih dengan
bayang hitam di bahagian atas (y≈230px), diikuti satu baris merah (#E8263C) bergaris putih.
Teks bertukar setiap babak (3–4 saat).
Bahagian Video B: letak kad slide bahan-bahan (latar putih-pink, bingkai pink #F4B6C8,
label merah "BAHAN 1/3", nama bahan coklat ExtraBold, garis emas, satu ayat manfaat)
— slide masuk dari kanan + fade 0.3s, tukar setiap 2 saat, kad menutup teks lama dalam footage.
Produk: CHARMS Hydrating BB Cushion SPF30. Bahan: 8X Hyaluronic Acids, Niacinamide, D-Panthenol.
Shades: Light Me Up, Warm Me Up. Akhir: CTA "Tekan beg kuning" + "Halal • Dermatologist Tested".
Ikut DNA CHARMS: Ilmu, Integriti, Manfaat — ayat lembut ("bantu", "terasa"), tiada overclaim.
Keluarkan juga fail .vtt yang sepadan dengan masa setiap teks.
```

## Bina semula

```
python3 build.py <video1.mov> <video2.mp4> output <folder_font_Poppins>
```

## 6 hook — hook 1–3 hitam + merah, hook 4–6 hitam + putih (`output/hook/`)

| Fail | Hook (hitam) | Baris aksen (merah / putih) |
|---|---|---|
| hook1_hitam_merah | Foundation cepat pecah & nampak kering? | Save video ni untuk refer nanti! |
| hook2_hitam_merah | Umur 30-an, makeup makin susah nampak smooth? | Mungkin kulit perlukan hidrasi |
| hook3_hitam_merah | Siap solek pagi dalam masa singkat? | Satu cushion je cukup |
| hook4_hitam_putih | Apa beza BB Cushion dengan foundation biasa? | Jom kenal satu-satu |
| hook5_hitam_putih | BB Cushion dengan 8X Hyaluronic Acids? | Save video ni untuk refer nanti! |
| hook6_hitam_putih | Light Me Up atau Warm Me Up? | Shade mana sesuai untuk anda? |

Bina: `WARNA=hitam-merah` atau `WARNA=hitam-putih`, `HOOK=<1-6> NAMA=hook/<nama_fail> python3 build.py <video1> <video2> output <folder_font> terapung`
