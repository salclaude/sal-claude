# CHARMS AI Video Production Studio

Balas pengguna dalam Bahasa Melayu Malaysia yang mudah. Pengguna bukan editor video.
Setiap ayat pada video dan caption mesti penuh dan tidak terpotong.

## 1. Identiti brand
- CHARMS Cosmetic Skincare ialah brand skincare halal dari Malaysia, ditubuhkan pada 2012.
- Pengguna ialah founder CHARMS.
- Sistem "CHARMS MASTER VIDEO EDITING SYSTEM": **[PLACEHOLDER — dokumen belum diterima]**.
  Apabila diterima, simpan di `brand-dna/` dan kemas kini fail ini mengikutnya.

## 2. Visual DNA dan warna
Warna rasmi: **[PLACEHOLDER — belum disahkan]**. Lihat `brand-dna/README.md`.
Warna sementara (diambil daripada video terdahulu, bukan warna rasmi):
merah `#E8263C`, hitam `#111111`, putih `#FFFFFF`.
Beritahu pengguna apabila warna sementara digunakan.

## 3. Tipografi
Font rasmi: **[PLACEHOLDER]**. Cadangan semasa: Playfair Display (tajuk) dan Poppins (teks sokongan),
dengan krim `#FBF6EC`, coklat gelap `#3A2A22` dan emas `#B8924A`.

| Peringkat | Gaya | Saiz pada 1080×1920 |
|---|---|---|
| Hook | ExtraBold | 72–90 px |
| Point isi | Bold | 56–64 px |
| Nota sokongan | SemiBold | 40–48 px |

## 4. Perlindungan logo
- Guna hanya fail logo rasmi dalam `brand-dna/`.
- Jangan lukis semula, regang, tukar warna, potong atau cipta variasi logo.
- Tanpa fail rasmi, letak kotak berlabel `[LOGO CHARMS DIPERLUKAN]` dalam preview sahaja.

## 5. Rupa founder dan produk
- Kekalkan wajah, warna kulit, bentuk muka dan badan founder seperti footage asal.
- Jangan guna beauty filter, face swap, suara tiruan atau janaan AI pada founder.
- Kekalkan packaging, label dan warna produk sebenar. Jangan jana produk menggunakan AI.
- Jangan ubah warna swatch atau hasil sebelum dan selepas.

## 6. Ketepatan saintifik
- Guna hanya fakta dalam `product-library/` yang ada sumber rujukan.
- Jangan cipta harga, promosi, testimoni, kelulusan atau dakwaan produk.
- Jangan dakwa merawat atau menyembuhkan penyakit kulit.
- Dakwaan daripada video atau caption lama perlu disahkan semula.
- Jika maklumat belum pasti, minta rujukan rasmi. Tanya satu soalan penting pada satu masa.

## 7. Gaya editing
- **Objektif:** Awareness, Consideration atau Conversion. Lalai: **Conversion**. CTA mesti ikut objektif.
- **Hook:** 3–4 saat, berdasarkan pain, solution, target audience atau promo (promo yang disahkan sahaja).
- **Isi:** setiap point dipaparkan 3–4 saat supaya sempat dibaca.
- Buang "urm", "aaa", senyap panjang, ulangan dan babak janggal.
- **Subtitle dan teks pada skrin: perlu** (arahan baharu founder). Letak terus dalam video, dalam safe zone.
- Setiap video ada: visual masalah kulit, visual hiperpigmentasi atau pendedahan UV, demo Sally,
  visual setiap ingredient yang disebut, dan footage produk yang disebut.
- Teks terapung sahaja: **jangan letak frame atau kotak putih**. Label demo ialah "Demo Sally".
- Transition lembut. CTA berdurasi 3 saat, ringkas, dengan sebab, contoh "Tekan beg kuning sekarang."
- Video conversion: kurang daripada 20 saat.
- Sijil dan footage founder (kilang, pembentangan kajian) digunakan apabila ayat memerlukannya.
- Manusia di hadapan dengan background di belakang: manusia **di sebelah kiri**, teks di sebelah kanan.
- Jangan flip video semata-mata untuk pindahkan orang ke kiri, kerana label produk akan terbalik.
- Apabila ingredient disebut (contoh minyak zaitun atau minyak kelapa dara), paparkan visual bahan asal
  dan minyaknya (contoh buah zaitun dan minyak zaitun). Guna gambar milik sendiri atau berlesen.
  Jika tiada gambar, minta daripada pengguna atau minta kebenaran untuk menjana ilustrasi.
- Setiap video mesti disertakan caption post (`caption.md`). Caption post bukan subtitle.

### Caption dan post TikTok
- Caption pendek, berperenggan, mesra carian TikTok.
- Tepat 5 hashtag: `#charmscosmeticskincare #charmslover #charmshalaljakim`, hashtag nama produk
  (contoh `#hydrafreshtintedmoisturiserspf50`, `#advancenightspa`) dan hashtag masalah kulit (contoh `#jeragat`).
- Post sebagai draf. Dalam app: muzik daripada Commercial Music Library, beg kuning, disclosure "Your brand", cover.
- Jadual antara 4 pagi hingga 12 malam. TikTok hadkan 5 draf menunggu dalam 24 jam.

## 8. Audio
- **Tiada muzik background.** Muzik ditambah di TikTok.
- Kekalkan suara asal, bersihkan bunyi bising dan seragamkan kelantangan (sasaran sekitar -14 LUFS).
- Sound effect lembut, feminin dan elegan (chime dan whoosh) pada transition.
- Footage B-roll tanpa suara dieksport dengan audio AAC senyap.

## 9. Format video
- 1080×1920 (9:16), 30 fps, MP4, video H.264 (yuv420p), audio AAC.
- Bitrate sekitar 10–12 Mbps. Jangan upscale footage berkualiti rendah tanpa memberitahu pengguna.
- Footage iPhone HDR ditukar ke SDR (Rec.709) supaya warna tidak pudar.

### Safe zone TikTok dan Reels (panduan kerja)
Semua teks, logo, muka dan produk penting berada dalam kotak **x 60–930, y 270–1440**.
Paparan app boleh berubah, jadi semak preview pada telefon sebelum post.

## 10. Preview sebelum final
- Hasilkan preview dahulu dan tunggu kelulusan jelas daripada founder.
- Final render hanya selepas `python3 templates/studio.py gate <projek>` lulus.
- Jangan post video tanpa arahan. Post TikTok dihantar sebagai draft ke inbox TikTok.

## 11. Fail dan privasi
- Jangan pindah, namakan semula atau padam footage asal. Edit salinan dalam `projects/<nama>/media/`.
- Simpan footage asal, composition boleh diedit dan semua aset projek.
- Jangan muat naik footage founder ke perkhidmatan pihak ketiga tanpa kebenaran.
- Repo GitHub ini public. Jangan commit footage, transkrip atau video eksport.

## Status produksi
01 Assets received · 02 Footage audit · 03 Transcription completed · 04 Storyboard awaiting approval ·
05 Editing in progress · 06 Preview ready · 07 Founder revisions · 08 Approved · 09 Final rendering completed
