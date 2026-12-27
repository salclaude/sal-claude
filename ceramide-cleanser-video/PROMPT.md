# CHARMS Ceramide Hybrid Gentle Cleanser — video bahan (video 1 + 2 + 3 + 4)

**Pilar DNA:** Ilmu • Integriti • Manfaat. Ayat lembut ("bantu", "terasa"), tiada overclaim, tiada rasa takut.
**Aliran convert:** masalah → kenal produk → 5 bahan → manfaat → bukti pada kotak → beg kuning.

## Struktur (30.1 saat, 1080×1920, tanpa audio)

| Masa | Visual | Teks |
|---|---|---|
| 0.0–3.2 | Video 1 | Lepas cuci muka, kulit terasa ketat? / *Cuba semak bahan cleanser anda* |
| 3.2–5.8 | Video 2 | CHARMS Ceramide Hybrid Gentle Cleanser / *Jom kenal bahan di dalamnya* |
| 5.8–9.8 | Video 3 | BAHAN 1/5 · 5X Ceramides (NP, NS, AS, AP, EOP) · Bantu kekalkan kelembapan & sokong skin barrier |
| 9.8–12.6 | Video 3 | BAHAN 2/5 · Betaine · Bantu kekalkan kelembapan semasa mencuci |
| 12.6–15.4 | Video 4 | BAHAN 3/5 · Zinc PCA · Bantu kawal minyak berlebihan |
| 15.4–18.2 | Video 4 | BAHAN 4/5 · Glycerin · Bantu tarik & simpan kelembapan pada kulit |
| 18.2–21.0 | Video 2 | BAHAN 5/5 · Hydrogenated Lecithin · Bantu kulit terasa lembut & selesa |
| 21.0–24.0 | Video 1 | Bukan sekadar bersih / *Kulit rasa selesa, kelembapan terjaga* |
| 24.0–27.4 | Gambar produk | Lembut untuk kulit · Sulfate free · Fragrance free · Colourant free · Dermatologically Tested |
| 27.4–30.1 | Video 1 (senyum, ulang-balik) | Nak cuba? / *Tekan beg kuning* |

## Caption TikTok

> LEPAS CUCI MUKA, KULIT TERASA KETAT? 💧
> CHARMS Ceramide Hybrid Gentle Cleanser ada 5 jenis Ceramide, Betaine dan Zinc PCA. Ceramide bantu jaga skin barrier, Betaine bantu kekalkan kelembapan, Zinc PCA bantu kawal lebihan minyak ✨
> Bukan sekadar bersih, kulit pun rasa selesa.
> Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #ceramidecleanser #skinbarrier #pencucimuka

## Skrip suara (kalau nak rakam voice over, ~28 saat)

> Lepas cuci muka, kulit terasa ketat? Cuba semak bahan cleanser anda.
> CHARMS Ceramide Hybrid Gentle Cleanser ni menarik sebab ada lima jenis Ceramide, bantu jaga skin barrier.
> Betaine bantu kekalkan kelembapan. Zinc PCA bantu kawal lebihan minyak.
> Ada juga Glycerin dan Hydrogenated Lecithin, bantu kulit rasa lembut.
> Jadi bukan sekadar bersih, kulit pun rasa selesa. Nak cuba? Tekan beg kuning.

## Prompt untuk ulang edit yang sama (Claude / CapCut AI)

```
Gabungkan 4 klip menjadi satu video TikTok 9:16, 1080x1920, ~30 saat, tanpa audio.
Video 1 (saya pegang produk) = klip utama: hook, manfaat dan CTA. Flip mendatar jika tulisan produk terbalik.
Video 2, 3, 4 (B-roll produk) = pengenalan dan slide bahan.
Tajamkan gambar, cerahkan klip gelap sedikit, kekalkan warna produk dan rupa muka asal.
Teks penuh skrin: Poppins Bold putih + satu baris kuning #F6DE5B, di bahagian atas, tidak menutup muka.
Slide bahan: produk di atas, panel krim #FFFBEF berbucu bulat di bawah, label kuning "BAHAN 1/5",
nama bahan ExtraBold #2E2A22, garis emas #A67C1E, satu ayat manfaat, titik kemajuan. Masuk dari kanan 0.4s.
Bahan: 5X Ceramides (NP, NS, AS, AP, EOP), Betaine, Zinc PCA, Glycerin, Hydrogenated Lecithin.
Sebelum CTA: gambar produk + Sulfate free, Fragrance free, Colourant free, Dermatologically Tested.
CTA: "Nak cuba? Tekan beg kuning".
DNA CHARMS: Ilmu, Integriti, Manfaat. Ayat lembut ("bantu", "terasa"), tiada overclaim.
Keluarkan juga fail .vtt yang sepadan.
```

## Bina semula

```
python3 tajam.py <folder v1..v4.mp4> <realesr-general-x4v3.pth> <folder_bingkai>
python3 bina.py <folder_bingkai> <folder_font_Poppins> output
```

### Gaya terapung (tanpa panel putih)

```
python3 tajam.py <folder v1..v4.mp4> <realesr-general-x4v3.pth> <folder_bingkai> bawah
GAYA=terapung python3 bina.py <folder_bingkai> <folder_font_Poppins> output
```

### 6 hook

```
python3 tajam.py <folder v1..v4.mp4> <realesr-general-x4v3.pth> <folder_bingkai> hook6
python3 hook6.py <folder_bingkai> <folder_font_Poppins> output/hook6
```

### Video 3D bahan mengelilingi botol (`orbit/`)

```
python3 orbit/label.py <realesr-general-x4v3.pth> <folder_font: Montserrat.ttf>
# hidang orbit/, folder font (/fonts) dan node_modules three (/tj) pada satu http.server, kemudian:
node orbit/render.mjs http://127.0.0.1:8765/orbit/index.html <folder_bingkai> 1080 0 1
```

Versi dalam air: tambah `?air=1` pada URL (`.../orbit/index.html?air=1`).
