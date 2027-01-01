---
name: charms-edit
description: Edit video CHARMS daripada footage founder, LIVE, demo produk atau B-roll, ikut sistem brand CHARMS. Guna apabila pengguna menaip /charms-edit atau meminta video CHARMS diedit.
---

# /charms-edit

Baca `CHARMS-AI-STUDIO/CLAUDE.md` dahulu. Semua path di bawah bermula dari folder `CHARMS-AI-STUDIO/`.
Tanya satu soalan pada satu masa. Jangan hasilkan final video secara automatik.

## Persediaan (sekali bagi setiap komputer atau sesi cloud baharu)
Dalam `CHARMS-AI-STUDIO/`, semak `node_modules/` dan `.venv/`. Jika tiada, minta kebenaran dahulu, kemudian:
`npm ci` dan `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
(Windows: `.venv\Scripts\pip`). Tetapkan `HYPERFRAMES_NO_TELEMETRY=1` sebelum menggunakan HyperFrames.

- Transkripsi: `faster-whisper`, model `small`, `compute_type="int8"`, `language="ms"`, `word_timestamps=True`.
  Jika muat turun model disekat, tetapkan `HF_HUB_DISABLE_XET=1`.
- Render: `npx hyperframes check <folder>` kemudian `npx hyperframes render <folder> --fps 30 -o <video>`.
  Salin `node_modules/gsap/dist/gsap.min.js` ke folder composition (jangan guna CDN).
- Render tanpa elemen audio tidak mempunyai trek audio. Tambah audio senyap dengan FFmpeg
  (`-f lavfi -i anullsrc -shortest -c:v copy -c:a aac`) sebelum `qc`.

## Langkah
1. **Footage:** tanya atau periksa folder footage. Buat projek dengan
   `python3 templates/studio.py new <nama>`, kemudian **salin** footage ke `projects/<nama>/media/`.
   Status 01.
2. **Produk dan objektif:** kenal pasti produk, objektif (lalai Conversion) dan preset dalam `templates/`.
   Semak `product-library/`. Minta rujukan jika fakta tiada.
3. **Audit footage:** guna `ffprobe` dan contoh frame. Laporkan durasi, resolusi, fps, HDR, kualiti suara,
   bahagian gelap atau goyang, dan bahan yang kurang. Status 02.
4. **Transkripsi:** jalankan Whisper secara lokal dengan timestamp setiap perkataan, bahasa `ms`.
   Whisper kadang-kadang tidak menulis "urm" atau "aaa", jadi semak juga jeda dalam audio.
   Transkrip digunakan untuk memilih babak dan menulis subtitle.
   Berikan audio kepada `faster-whisper` sebagai array (nyahkod dengan FFmpeg). Semak promosi lapuk. Status 03.
5. **Hook:** pilih hook terkuat (3–4 saat) dan terangkan sebabnya.
6. **Storyboard:** tulis `storyboard.md` dengan masa, babak, teks skrin, visual dan posisi.
7. **Cadangan:** senaraikan teks skrin, visual ingredient, kesan visual dan draf caption post.
   Status 04, kemudian **tunggu kelulusan storyboard**.
8. **Bina:** composition HyperFrames dengan animasi GSAP dalam `projects/<nama>/composition/`.
   Guna FFmpeg untuk memotong, menukar HDR ke SDR dan menyeragamkan audio.
   Semak arahan sebenar dengan `npx hyperframes --help` sebelum menggunakannya. Status 05.
9. **Semakan teknikal:** `python3 templates/studio.py qc <video>`. Periksa juga frame untuk safe zone,
   ayat terpotong, ejaan, muka dan packaging, tiada muzik, dan subtitle betul.
10. **Preview:** render `preview/preview.mp4` dan hantar kepada pengguna bersama `caption.md`. Status 06.
11. **Kelulusan:** tunggu founder meluluskan dengan jelas. Perubahan direkod sebagai status 07.
    Selepas lulus: `python3 templates/studio.py approve <nama> "<ayat kelulusan founder>"` (status 08).
    Jalankan `gate`, render final ke `exports/`, jalankan `qc`, kemudian tetapkan status 09.

## Contoh pembina video
`templates/hydra_conversion.py` menghasilkan 20 preview daripada satu set footage.
Footage mirror (selfie) perlu di-`hflip` supaya label produk boleh dibaca.

## Jika alat tiada
Beritahu apa yang kurang dan minta kebenaran sebelum memasang apa-apa.
