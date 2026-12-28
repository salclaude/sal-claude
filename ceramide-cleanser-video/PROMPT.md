# CHARMS Ceramide Hybrid Gentle Cleanser — video bahan (video 1 + 2 + 3 + 4)

**Pilar DNA:** Ilmu • Integriti • Manfaat. Ayat lembut ("bantu", "terasa"), tiada overclaim, tiada rasa takut.
**Aliran convert:** masalah → kenal produk → 3 bahan → manfaat → bukti pada kotak → beg kuning.

## Struktur (25.3 saat, 1080×1920, tanpa audio)

| Masa | Visual | Teks |
|---|---|---|
| 0.0–3.2 | Video 1 | Lepas cuci muka, kulit terasa ketat? / *Cuba semak bahan cleanser anda* |
| 3.2–5.8 | Video 2 | CHARMS Ceramide Hybrid Gentle Cleanser / *Jom kenal bahan di dalamnya* |
| 5.8–9.8 | Video 3 | BAHAN 1/3 · 5X Ceramides (NP, NS, AS, AP, EOP) · Bantu kekalkan kelembapan & sokong skin barrier |
| 9.8–13.0 | Video 4 | BAHAN 2/3 · Zinc PCA · Bantu kawal minyak berlebihan |
| 13.0–16.2 | Video 3 | BAHAN 3/3 · Betaine · Bantu kekalkan kelembapan semasa mencuci |
| 16.2–19.2 | Video 1 | Bukan sekadar bersih / *Kulit rasa selesa, kelembapan terjaga* |
| 19.2–22.6 | Gambar produk | Lembut untuk kulit · Sulfate free · Fragrance free · Colourant free · Dermatologically Tested |
| 22.6–25.3 | Video 1 (senyum, ulang-balik) | Nak cuba? / *Tekan beg kuning* |

## Caption TikTok

> LEPAS CUCI MUKA, KULIT TERASA KETAT? 💧
> CHARMS Ceramide Hybrid Gentle Cleanser ada 5 jenis Ceramide, Betaine dan Zinc PCA. Ceramide bantu jaga skin barrier, Betaine bantu kekalkan kelembapan, Zinc PCA bantu kawal lebihan minyak ✨
> Bukan sekadar bersih, kulit pun rasa selesa.
> Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #ceramidecleanser #skinbarrier #pencucimuka

## Skrip suara (kalau nak rakam voice over, ~25 saat)

> Lepas cuci muka, kulit terasa ketat? Cuba semak bahan cleanser anda.
> CHARMS Ceramide Hybrid Gentle Cleanser ni menarik sebab ada lima jenis Ceramide, bantu jaga skin barrier.
> Betaine bantu kekalkan kelembapan. Zinc PCA bantu kawal lebihan minyak.
> Jadi bukan sekadar bersih, kulit pun rasa selesa. Nak cuba? Tekan beg kuning.

## Prompt untuk ulang edit yang sama (Claude / CapCut AI)

```
Gabungkan 4 klip menjadi satu video TikTok 9:16, 1080x1920, ~25 saat, tanpa audio.
Video 1 (saya pegang produk) = klip utama: hook, manfaat dan CTA. Flip mendatar jika tulisan produk terbalik.
Video 2, 3, 4 (B-roll produk) = pengenalan dan slide bahan.
Tajamkan gambar, cerahkan klip gelap sedikit, kekalkan warna produk dan rupa muka asal.
Teks penuh skrin: Poppins Bold putih + satu baris kuning #F6DE5B, di bahagian atas, tidak menutup muka.
Slide bahan: produk di atas, panel krim #FFFBEF berbucu bulat di bawah, label kuning "BAHAN 1/3",
nama bahan ExtraBold #2E2A22, garis emas #A67C1E, satu ayat manfaat, titik kemajuan. Masuk dari kanan 0.4s.
Bahan: 5X Ceramides (NP, NS, AS, AP, EOP), Zinc PCA, Betaine.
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

Versi bahan masuk satu demi satu: `?air=1&masuk=1`, kemudian tulisan dengan `python3 masuk.py <masuk.mp4> <folder_font> <keluar.mp4>`.

## Prompt: pegang botol + bahan 3D masuk macam video air

```
Video TikTok 9:16, 1080x1920, ~15 saat, 30fps, tanpa audio. Guna klip asal saya pegang botol CHARMS Ceramide Hybrid
Gentle Cleanser. Kekalkan muka, tudung, tangan, botol dan label seperti asal. Flip jika tulisan produk terbalik.
Tambah 3 bahan 3D, setiap satu di dalam buih air lutsinar yang berkilat:
1) 5X Ceramides = molekul emas-putih-merah  2) Zinc PCA = mineral perak  3) Betaine = bit merah.
Gerakan setiap bahan: masuk dari tepi atau bawah sambil berpusing laju, berhenti besar di hadapan dada ~2 saat,
kemudian mengecil dan mengelilingi saya dalam orbit senget: lalu di BELAKANG kepala dan bahu, dan di HADAPAN dada.
Bahan tidak boleh menutup muka. Buih udara kecil naik perlahan di latar belakang sahaja.
Teks Poppins Bold putih + satu baris kuning #F6DE5B di bahagian atas:
0-2.3s  Apa ada dalam cleanser ni? / Jom kenal 3 bahan utama
2.8-5.4s  5X Ceramides (NP, NS, AS, AP, EOP) / Bantu kekalkan kelembapan & sokong skin barrier
5.8-8.4s  Zinc PCA / Bantu kawal minyak berlebihan
8.8-11.4s  Betaine / Bantu kekalkan kelembapan semasa mencuci
11.8-15s  Nak cuba? / Tekan beg kuning (ketiga-tiga bahan mengelilingi saya)
DNA CHARMS: Ilmu, Integriti, Manfaat. Ayat lembut, tiada overclaim.
```

## Prompt: bahan masuk satu demi satu dalam air (botol sahaja)

```
Video 3D 9:16, 1080x1920, ~17 saat, tanpa audio. Botol CHARMS Ceramide Hybrid Gentle Cleanser terapung di atas pentas batu
di dasar laut: air biru kehijauan, sinar matahari dari permukaan, cahaya beralun pada pasir, rumpai laut dan buih udara naik.
Label botol mesti tajam dan ejaannya tepat. Tajuk pembuka: "APA ADA DALAM CLEANSER NI?".
Satu demi satu, bahan 3D dalam buih kaca berpusing masuk dari kanan/kiri, berhenti besar di sebelah botol, kemudian mengelilingi botol:
5X Ceramides (molekul emas), Zinc PCA (mineral perak), Betaine (bit merah). Nama dan satu manfaat di bahagian atas.
Penutup: ketiga-tiga bahan mengelilingi botol + "Nak cuba? Tekan beg kuning".
```

Bina: `node orbit/sprite.mjs <url>?air=1 <sprite>` → `python3 topeng.py v5.mp4 selfie_multiclass_256x256.tflite topeng.npy` → `python3 masuk_muka.py <bingkai> <font> output <sprite> topeng.npy`
