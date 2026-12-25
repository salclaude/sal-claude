# CHARMS Intelligence Serum: Draf 1 (17 saat, 1080×1920)

Gaya: video 2 (titisan emas, percikan, buih bahan) + pembukaan kulit & serum dari video 1. Botol: potongan sebenar dari video 3.
Struktur ikut Brand Guideline CHARMS: Hook → Problem → Thinking → Solution → Evidence (bahan) → Expectation → CTA.

| Masa | Visual | Teks |
|---|---|---|
| 0.0–2.4 | Titisan emas atas kulit | Kulit nampak kusam walau dah guna serum? / Mungkin bukan salah kulit anda |
| 2.4–4.4 | Titisan gergasi atas air | Jangan pilih ikut trend. / Pilih ikut BAHAN. |
| 4.4–6.6 | Botol naik dari percikan emas | CHARMS Intelligence Serum / 5 bahan utama dalam 1 botol |
| 6.6–7.8 | Slide 1 | Niacinamide: Bantu kulit nampak lebih sekata |
| 7.8–8.9 | Slide 2 | Probiotik: Bantu sokong skin barrier |
| 8.9–10.0 | Slide 3 | Vitamin C: Bantu kulit nampak berseri |
| 10.0–11.1 | Slide 4 | Ekstrak Tangerin: Sumber antioksidan semula jadi |
| 11.1–12.2 | Slide 5 | Prebiotik: Bantu keseimbangan kulit |
| 12.2–13.4 | 5 buih berkumpul di sekeliling botol | 5 bahan. 1 serum. / Ringkas untuk rutin harian |
| 13.4–14.9 | Footage sebenar video 3 | Kulit perlukan masa. / Konsisten + sunscreen / Hasil berbeza ikut kulit |
| 14.9–17.0 | Botol atas pentas batu | Kenal bahan dulu, baru pilih serum. / Tekan beg kuning sekarang / Dermatologist Tested |

Senarai 5 bahan: halaman produk rasmi https://www.charms.my/product/intelligence-serum/

## Prompt AI video (Kling / Veo / Runway / Canva)

Muat naik foto botol sebagai *reference image* untuk babak 3, 5 dan 6. Tambah di hujung setiap prompt:
`Vertical 9:16, photorealistic luxury skincare commercial, golden hour light, creamy gold bokeh, slow motion, no text, no watermark.`

**1. Hook (3s)**
`Extreme macro of smooth glowing skin. A glossy golden serum drop lands softly and settles, warm light glowing through it. Slow push-in.`

**2. Titisan (3s)**
`One giant golden serum droplet with tiny bubbles inside hangs above calm water, then touches the surface and sends out circular ripples. Dewy green leaves in the foreground. Slow push-in.`

**3. Reveal (3s)**
`The uploaded serum bottle (white rectangular body, mirror-gold square cap) rises from a crown splash of golden liquid. Droplets fly outward in slow motion. Keep the bottle shape, label and text exactly as in the reference image. Locked camera.`

**4. Bahan slide masuk (6s)**
`Five clear glass bubbles slide in one at a time from the right, stop in the centre for one second, then slide out left as the next one pushes in. Inside each bubble, in order: 1) white crystal powder, 2) pearly white and gold microspheres, 3) swirling golden oil, 4) a tangerine slice in golden liquid, 5) a green herb sprig with oat grains. Blurred cream-gold garden background. Locked camera, smooth easing.`

**5. Bahan berkumpul (2s)**
`The uploaded serum bottle rises into the centre while the five ingredient bubbles float in from both sides and hover around it. Keep the label exactly as in the reference image.`

**6. Hero + CTA (3s)**
`The uploaded serum bottle stands on a flat stone disc in shallow golden water, sun rays through leaves, gentle ripples, a soft light sweep across the gold cap. Keep the label exactly as in the reference image. Empty space at the top and bottom for text.`

*Negative prompt:* `distorted label, wrong text, extra bottles, deformed bottle, dropper, hands, insects, watermark, logo`

## Skrip suara (pilihan, rakam sendiri)

> Kulit nampak kusam walau dah guna serum? Jangan pilih ikut trend, pilih ikut bahan. Ini CHARMS Intelligence Serum. Niacinamide. Probiotik. Vitamin C. Ekstrak tangerin. Prebiotik. Lima bahan, satu serum. Guna konsisten, jangan lupa sunscreen. Tekan beg kuning.

## Caption TikTok

> KULIT KUSAM WALAU DAH GUNA SERUM? CUBA TENGOK BAHAN DULU ✨
> CHARMS Intelligence Serum ada 5 bahan utama: Niacinamide, Probiotik, Vitamin C, Ekstrak Tangerin & Prebiotik 🍊
> Guna konsisten, pakai sunscreen waktu siang. Hasil berbeza ikut kulit masing-masing 🤍
> Save video ni untuk rujukan. Tekan beg kuning 🛒
> #charmscosmeticskincare #charmslover #intelligenceserum #niacinamide #kulitkusam

## Bina semula

Perlu `numpy scipy opencv-python-headless pillow` dan ffmpeg. Letak frame video 3 di `src/fr/%03d.png` (30fps), tukar teks/masa dalam `comp.py` dan `cfg.py`.
Laluan folder kerja ditetapkan dengan `SRC=<folder src>/`; `audio.py`, `bottle.py` dan `gen.py` guna pemboleh ubah `S` di atas fail.
`SRC=$PWD/src/ python3 src/comp.py <0-3> 4` menghasilkan 4 segmen, kemudian gabung dengan ffmpeg + `a.wav`.

## 3 hook lain (0–2.4 saat; selepas itu sama dengan Draf 1)

| Fail | Teks | Visual | Baris pertama caption |
|---|---|---|---|
| hook1_semak_label | Serum anda ada 5 bahan ni tak? / Cuba semak label sekarang | 5 buih bahan meluncur merentas skrin | SERUM ANDA ADA 5 BAHAN NI TAK? 🔎 |
| hook2_sebab_viral | Beli serum sebab viral? / Baca ni dulu sebelum checkout | Footage sebenar video 3 | BELI SERUM SEBAB VIRAL? BACA NI DULU 🛑 |
| hook3_umur_30an | Umur 30-an, kulit makin nampak kusam? / Kenal 5 bahan ni dulu | Tekstur serum emas | UMUR 30-AN, KULIT MAKIN NAMPAK KUSAM? 🤍 |

Prompt AI:

- **Hook 1:** `Five clear glass bubbles holding white crystals, pearls, golden oil, a tangerine slice and a green herb glide quickly from right to left across a blurred cream-gold garden. Locked camera.`
- **Hook 2:** rakam sendiri: tangan bawa botol dekat ke kamera, cahaya matahari, 3 saat.
- **Hook 3:** `Macro of smooth transparent golden serum gel folding in glossy silky waves with tiny air bubbles. Slow push-in.`

Bina: `HOOK=<1-3>` sebelum `python3 src/comp.py 0 4`.
