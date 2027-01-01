import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from videos import V
c=lambda s:s.replace("*","")
body={1:"Nak yang ringan tapi ada perlindungan? CHARMS Hydra Fresh Tinted Moisturiser: SPF50+ PA++++, pelembap dan warna dalam satu sapuan.",
2:"Sinar UV antara punca jeragat dan parut hitam nampak makin pekat. Jadikan perlindungan UV rutin setiap pagi.",
3:"Parut hitam pun boleh nampak lebih ketara bila kerap terdedah pada UV. Lindungi kulit setiap hari.",
4:"Rutin pagi lebih ringkas: pelembap, perlindungan UV dan warna dalam satu.",
5:"Viral tinted sunscreen? Kenali juga tinted moisturiser SPF50+ PA++++ daripada CHARMS.",
6:"SPF berkait perlindungan UVB, PA berkait perlindungan UVA. Simpan untuk rujukan.",
7:"UVA dikaitkan dengan penuaan dan jeragat, UVB dengan kulit terbakar. Lindungi daripada kedua-duanya.",
8:"Duduk tepi tingkap pun boleh kena UVA. Jangan lupa perlindungan walaupun bekerja dalam pejabat.",
9:"Pagi sibuk? Sapu sekali, dapat lembap, warna dan SPF50+ PA++++.",
10:"Aloe vera, minyak zaitun dan vitamin E dalam tinted moisturiser berperlindungan UV.",
11:"Aloe vera bantu kulit terasa lembap. Gandingkan dengan perlindungan UV setiap hari.",
12:"Selain UV, cahaya nampak (visible light) juga boleh mempengaruhi pigmen. Iron oxides dalam formula berwarna bantu memberi sokongan.",
13:"Rupa natural, bukan tebal. Tinted moisturiser dengan SPF50+ PA++++.",
14:"Tak suka sunscreen yang berat? Cuba kenali tekstur Hydra Fresh.",
15:"Halal dan disokong kerjasama kajian CHARMS × UTHM. Pilih skincare dengan ilmu.",
16:"Tengok tekstur krim berwarna ini dari dekat.",
17:"Umur 30-an, tompok gelap mula nampak? Mulakan dengan perlindungan UV harian.",
18:"Selalu memandu siang hari? Muka terdedah pada cahaya dari tingkap. Sapu sebelum keluar.",
19:"Aktiviti luar? Sapu semula perlindungan setiap 2–3 jam.",
20:"Cara pakai: muka bersih, titik di pipi, dahi, hidung dan dagu, ratakan, sapu semula bila di luar."}
o=["# 20 Video Conversion — CHARMS Hydra Fresh Tinted Moisturiser SPF50+ PA++++","",
"Nama fail video bermula dengan nombor yang sama. Hantar ke TikTok sebagai **draf** dahulu supaya lagu boleh ditambah.",""]
for v in V:
    kw=v["kw"]; t=0; rows=[]; 
    for s in v["scenes"]:
        h=" ".join(x for x in s.get("h",("","","")) if x)
        vis={"uv":"Ilustrasi UV dan melanin","bahan":"Visual aloe vera, minyak zaitun, vitamin E","demo":"Demo sapu","demo2":"Demo sapu","tompok":"Visual jeragat","melanin":"Visual melanin","uvsinar":"Visual sinar UV","mou":"Majlis CHARMS × UTHM","kilang":"Lawatan kilang","makmal":"Makmal"}.get(s["k"],"Sijil / berita" if s["k"].startswith("img:") else "Mami" if s["k"].startswith("mami") else "Produk")
        txt=c(h)+(" — "+c(s["sub"]) if "sub" in s else "")
        if "cta" in s: txt="Tekan bakul kuning sekarang — "+c(s["cta"])
        rows.append(f"| {t:.1f}–{t+s['d']:.1f}s | {vis} | {txt} |"); t+=s["d"]
    hook=c(" ".join(x for x in v["scenes"][0]["h"][1:] if x)); cta=c(v["scenes"][-1]["cta"])
    voice=" / ".join(c(x[2]) for x in v.get("cap",[])) or "Tiada suara; teks di skrin + muzik"
    tags="#charms #charmshydrafresh #tintedmoisturiser #spf50 #jeragat #skincaremalaysia #"+re.sub(r"[^a-z0-9]","",kw.lower())
    o+=[f"## {v['n']:02d}. {kw}","",f"**Tajuk:** {hook}","",f"**Hook:** {hook}","",f"**Skrip suara:** {voice}","",
        "| Masa | Visual / shot | Teks di skrin |","|---|---|---|",*rows,"",
        f"**Caption:** {hook} {body[v['n']]} Tekan bakul kuning untuk semak harga.","",f"**Hashtag:** {tags}","",f"**CTA:** Tekan bakul kuning sekarang. {cta}",""]
open("CAPTION_20.md","w").write("\n".join(o))
