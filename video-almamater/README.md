# Beda Jalan, Satu Almamater

Film pendek 40 detik untuk **Institut Citra Buana Indonesia (ICBI)**, Sukabumi. Struktur dan ritmenya mengikuti video referensi "Beda Jalan, Satu Jeda", lalu diadaptasi ke konteks perguruan tinggi. Peran "produk" di referensi (gelas kopi) di sini dipegang oleh **jas almamater**. Tiga jalan berbeda diwakili tiga fakultas: FIK, FEB, dan FVOK.

| File | Isi |
|---|---|
| `beda-jalan-satu-almamater.mp4` | Video final 1920×1080, 30 fps, 40 detik, dengan musik dan SFX |
| `beda-jalan-satu-almamater-web.mp4` | Versi ringan (±14 MB) untuk WhatsApp dan unggah cepat |
| `beda-jalan-satu-almamater-poster.jpg` | Thumbnail / poster |
| `beda-jalan-satu-almamater.srt` | Subtitle terpisah (untuk YouTube, atau bila teks di layar ingin diganti voice-over) |
| `src/film.html` | Sumber animasi (canvas). Buka di browser untuk pratinjau, atau `film.html?t=22.5` untuk melihat satu frame |
| `src/render.js` | Render frame demi frame ke MP4 (Playwright + ffmpeg) |
| `src/music.py` | Sintesis musik dan efek suara (numpy) |
| `assets/` | Logo ICBI, wordmark FVOK/FIK/FEB, dan blazer yang dipotong dari mockup |

## Alur cerita (storyboard)

| Waktu | Adegan | Visual | Teks di layar |
|---|---|---|---|
| 0:00–0:04 | Pagi di Sukabumi | Matahari terbit di balik siluet Gede–Pangrango, kabut, atap rumah, kendaraan berangkat | — |
| 0:04–0:08 | Menuju kampus | Mahasiswa (tampak belakang, patch FIK di lengan) berjalan ke gedung ICBI, bendera berkibar | *Kita semua datang dari jalan yang berbeda.* |
| 0:08–0:12 | **FIK** | Dari balik bahu: layar laptop mengetik kode, lalu "✓ Berhasil. Aplikasi sudah online." | *Ada yang mengejar mimpi, baris demi baris.* |
| 0:12–0:16 | **FEB** (kelas karyawan) | Meja kerja saat senja: grafik proyeksi digambar pena merah, kalkulator, kartu staf, jam 18:47 | *Ada yang berjuang sepulang kerja, demi hari esok.* |
| 0:16–0:20 | **FVOK** | Tangan menekan bel resepsionis hotel (Perhotelan), lalu bandara: papan keberangkatan TAIPEI · HONG KONG · AMSTERDAM · DOHA | *Ada yang bersiap melangkah hingga ke luar negeri.* |
| 0:20–0:24 | Jas almamater | Close-up badge ICBI di kain jas, sapuan cahaya, kilau kancing emas | *Namun, kita semua butuh satu rumah untuk tumbuh.* |
| 0:24–0:28 | Tiga fakultas | Tiga jas almamater (desain mockup asli) masuk satu per satu dengan cahaya warna fakultas | *Untuk belajar.* / *Untuk bertumbuh.* |
| 0:28–0:31 | Bersama | Malam di gazebo, tiga mahasiswa FVOK, FIK, FEB tertawa di bawah lampu | *Untuk kembali melangkah, bersama.* |
| 0:31–0:36 | Kampus malam | Gedung ICBI malam hari, judul berganti menjadi logo | **Beda Jalan, Satu Almamater.**, lalu logo ICBI dan *#EmpowerWithIntegrity* |
| 0:36–0:40 | Penutup | Info PMB 2027/2028, S1 & D3, kelas reguler & karyawan, pmb.cbi.ac.id, WA PMB | — |

Warna yang dipakai diambil dari mockup: navy almamater `#303083`, FVOK `#10704A`, FIK `#149CC2`, FEB `#A03030`.

## Naskah voice-over (opsional)

Video ini tidak memakai narator. Teks tampil di layar seperti pada referensi, dan musik disisakan ruang untuk suara. Kalau ingin menambah narator manusia, rekam baris-baris berikut dengan suara tenang dan hangat, tempo pelan, jeda pendek di setiap koma. Mulai di detik yang tertera.

| Mulai | Baris |
|---|---|
| 0:04.5 | Kita semua datang dari jalan yang berbeda. |
| 0:08.3 | Ada yang mengejar mimpi, baris demi baris. |
| 0:12.2 | Ada yang berjuang sepulang kerja, demi hari esok. |
| 0:16.1 | Ada yang bersiap melangkah hingga ke luar negeri. |
| 0:20.3 | Namun, kita semua butuh satu rumah untuk tumbuh. |
| 0:24.3 | Untuk belajar. |
| 0:25.9 | Untuk bertumbuh. |
| 0:28.1 | Untuk kembali melangkah, bersama. |
| 0:32.0 | Beda jalan, satu almamater. |
| 0:34.6 | Institut Citra Buana Indonesia. |

## Versi fotorealistis (generator video AI)

Video referensi dibuat dengan generator video AI (tertulis di disclaimer-nya). Jika ingin versi yang mirip secara visual, berikut prompt per shot untuk Veo, Kling, Hailuo, Runway, atau sejenisnya. Prompt ditulis dalam bahasa Inggris karena hasilnya biasanya lebih stabil. Beberapa saran:

- Generator AI hampir selalu salah menggambar logo dan tulisan. Minta jas **tanpa logo**, lalu tempel badge ICBI dan patch fakultas saat editing. Cara lain: pakai mode *image-to-video* dengan gambar awal dari mockup jas asli.
- Pakai blok gaya yang sama di setiap prompt supaya warna dan pencahayaan antar shot konsisten.
- Tambahkan keterangan "dibuat dengan bantuan AI" bila platform mewajibkannya.

**Blok gaya (tempel di setiap prompt):**
> cinematic commercial, shot on 35mm, anamorphic lens, soft film grain, shallow depth of field, warm natural light, realistic Indonesian people, navy blue blazer (#303083) with gold buttons and a plain white pentagon chest patch, no text, no logos, 16:9

| Shot | Prompt |
|---|---|
| 1 | Sunrise over Sukabumi, West Java: misty green hills and a twin-peaked volcano silhouette, rooftops of a small city, motorbikes and green minibuses starting the day, golden god rays, slow push-in. |
| 2 | Over-the-shoulder tracking shot of a young Indonesian male student in a navy blazer with a small white badge on the right sleeve, sling bag strap across his back, walking toward a modern four-storey campus building with blue flags, morning backlight, other students in the distance. |
| 3 | Night, over-the-shoulder close-up of a student in a navy blazer typing code on a laptop, cyan screen glow on his face and sleeve, sticky notes on the wall, city bokeh through the window, slow dolly-in to the screen. |
| 4 | Top-down golden-hour shot of a desk: an open notebook with a hand-drawn bar chart, a hand in a navy blazer sleeve with gold cuff buttons drawing a rising red line, a calculator, an office ID lanyard, a phone showing 18:47, venetian-blind shadows across the desk. |
| 5a | Macro shot of a hand in a navy blazer sleeve pressing a silver service bell on a white marble hotel reception desk, warm lobby bokeh, the bell's sound waves implied by a small vibration. |
| 5b | Back view of a young Indonesian woman in a cream hijab and navy blazer with a carry-on suitcase, standing at a large airport window at dawn, a departure board beside her, a plane taking off outside. |
| 6 | Extreme close-up of navy twill blazer fabric with a white embroidered pentagon patch on the chest, a slow light sweep across the fabric, a gold button glinting, rack focus from soft to sharp. |
| 7 | Three navy blazers on wooden hangers on a rail in a dark studio, each lit from above by a colored spotlight (green, cyan, red), sliding into frame one by one. |
| 8 | Night, three Indonesian students in navy blazers (one woman in a hijab, one man, one woman with long hair) sitting on a wooden bench in a campus gazebo under a single warm bulb, laughing together, moths around the light. |
| 9 | Wide night shot of a modern campus building with warm lit windows, lamp posts and flags, three small figures sitting on the front steps, static camera, deep blue sky with stars, negative space top-left for a title. |

## Yang perlu dicek sebelum dipublikasikan

- **Destinasi magang di papan bandara:** brosur menyebut Taiwan, Hongkong, Eropa, dan Timur Tengah. Amsterdam dan Doha adalah contoh kota untuk Eropa dan Timur Tengah, jadi ganti bila ada kota mitra yang sebenarnya (ubah daftar `DEST` di `src/film.html`).
- **Gedung kampus** digambar bergaya ilustrasi dan belum meniru Gedung Graha Pratama yang asli.
- **Info PMB** di penutup (S1 & D3, kelas reguler & karyawan, pmb.cbi.ac.id, WA 0858-6049-1611) diambil dari Brosur 2027–2028.

## Render ulang

```bash
cd src
node render.js stills /tmp/cek 6 14.5 22.5        # cek beberapa frame (PNG)
node render.js video  ../silent.mp4 30            # render video tanpa suara (~1,5 menit)
python3 music.py ../score.wav                     # sintesis musik
ffmpeg -i ../silent.mp4 -i ../score.wav -c:v copy -c:a aac -b:a 192k \
  -af "acompressor=threshold=-24dB:ratio=3:attack=20:release=250,loudnorm=I=-16:TP=-1.5:LRA=9" \
  -shortest ../beda-jalan-satu-almamater.mp4
```

Teks subtitle ada di array `SUBS`, urutan dan durasi adegan di array `SCENES`, keduanya di akhir `src/film.html`.
