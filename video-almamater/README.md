# Beda Jalan, Satu Almamater

Film pendek 60 detik untuk **Institut Citra Buana Indonesia (ICBI)**, Sukabumi.

Struktur dan ritmenya mengikuti video referensi "Beda Jalan, Satu Jeda", lalu diadaptasi ke konteks perguruan tinggi. Peran "produk" di referensi (gelas kopi) di sini dipegang oleh **jas almamater**. Tiga jalan berbeda diwakili tiga fakultas: FIK, FEB, dan FVOK.

| File | Isi |
|---|---|
| `beda-jalan-satu-almamater.mp4` | Video final 1920×1080, 30 fps, 60 detik, dengan musik dan SFX (±46 MB) |
| `beda-jalan-satu-almamater-web.mp4` | Versi ringan (±15 MB) untuk WhatsApp dan unggah cepat |
| `beda-jalan-satu-almamater-poster.jpg` | Thumbnail / poster |
| `beda-jalan-satu-almamater.srt` | Subtitle terpisah (untuk YouTube, atau bila teks di layar ingin diganti voice-over) |
| `PROMPT-AI.md` | Paket prompt untuk membuat versi **fotorealistis** dengan generator video AI (Veo, Kling), shot demi shot mengikuti video referensi |
| `src/film.html` | Sumber animasi (canvas). Buka di browser untuk pratinjau, atau buka `film.html?t=22.5` untuk melihat satu frame |
| `src/render.js` | Render frame demi frame ke MP4 (Playwright + ffmpeg) |
| `src/music.py` | Sintesis musik dan efek suara (numpy) |
| `assets/` | Logo ICBI, wordmark FVOK/FIK/FEB, dan blazer yang dipotong dari mockup |

## Alur cerita (storyboard)

| Waktu | Adegan | Visual | Teks di layar |
|---|---|---|---|
| 0:00–0:04 | Pagi di Sukabumi | Matahari terbit di balik siluet Gede–Pangrango, kabut, atap rumah | — |
| 0:04–0:07.6 | Menuju kampus | Mahasiswa (tampak belakang, patch FIK di lengan) berjalan ke gedung ICBI, bendera berkibar | *Kita semua datang dari jalan yang berbeda.* |
| 0:07.6–0:11.6 | **FIK** | Dari balik bahu: laptop mengetik kode, lalu "✓ Berhasil. Aplikasi sudah online." | *Ada yang mengejar mimpi, baris demi baris.* |
| 0:11.6–0:15.6 | **FEB** (kelas karyawan) | Meja kerja saat senja: grafik proyeksi digambar pena merah, kartu staf, jam 18:47 | *Ada yang berjuang sepulang kerja, demi hari esok.* |
| 0:15.6–0:19.8 | **FVOK** | Bel resepsionis hotel (Perhotelan), lalu bandara: papan keberangkatan TAIPEI · HONG KONG · AMSTERDAM · DOHA | *Ada yang bersiap melangkah hingga ke luar negeri.* |
| 0:19.8–0:24 | Taman kampus *(baru)* | Mahasiswi membaca di bangku di bawah pohon, daun berguguran, mata terpejam menikmati angin | *Ada yang sekadar ingin menikmati setiap prosesnya.* |
| 0:24–0:28.2 | Jas almamater | Close-up badge ICBI di kain jas, sapuan cahaya, kilau kancing emas | *Namun, kita semua butuh satu rumah untuk tumbuh.* |
| 0:28.2–0:32 | Tiga fakultas | Tiga jas almamater (desain mockup asli) masuk satu per satu dengan cahaya warna fakultas | *Untuk belajar.* / *Untuk bertumbuh.* |
| 0:32–0:36.2 | Pulang *(baru)* | Mahasiswa FEB naik motor melewati kampung saat senja, anak-anak melambai | *Untuk diri sendiri.* |
| 0:36.2–0:40.4 | Keluarga *(baru)* | Malam di teras rumah, bapak berpeci dan ibu berhijab menyambut dengan senyum | *Untuk keluarga yang menunggu di rumah.* |
| 0:40.4–0:44.4 | Bersama | Malam di gazebo, tiga mahasiswa FVOK, FIK, FEB tertawa di bawah lampu | *Untuk kembali melangkah, bersama.* |
| 0:44.4–0:48.6 | Wisuda *(baru)* | Wisudawan dengan selempang warna fakultas melempar toga di depan kampus | *Hingga hari itu tiba.* |
| 0:48.6–0:53.8 | Kampus malam | Gedung ICBI malam hari, judul berganti menjadi logo | **Beda Jalan, Satu Almamater.**, lalu logo ICBI dan *#EmpowerWithIntegrity* |
| 0:53.8–0:57 | Pilih jalanmu *(baru)* | Daftar program studi per fakultas: FVOK (D3 Manajemen Informatika, Komputerisasi Akuntansi, Perhotelan), FIK (S1 Sistem Informasi), FEB (S1 Manajemen, Akuntansi) | — |
| 0:57–1:00 | Penutup | PMB 2027/2028, gratis biaya pendaftaran Gelombang 1, kelas reguler & karyawan, beasiswa KIP, magang internasional, pmb.cbi.ac.id, WA PMB | — |

Adegan yang ditandai *(baru)* ditambahkan untuk versi 60 detik:

- **Taman** meniru adegan wanita di taman pada video referensi.
- **Pulang** meniru adegan penjual bersepeda melewati kampung.
- **Keluarga** meniru adegan bapak-bapak di pos ronda, dan memberi alasan emosional ("untuk keluarga").
- **Wisuda** memberi puncak cerita sebelum logo.
- **Daftar prodi** memberi informasi konkret yang dibutuhkan calon mahasiswa sebelum ajakan mendaftar.

Musik juga diperpanjang dan ditata ulang: dentum kecil saat wisuda, puncak saat logo, serta suara motor, jangkrik, dan sorak wisudawan.

Warna diambil dari mockup: navy almamater `#303083`, FVOK `#10704A`, FIK `#149CC2`, FEB `#A03030`.

## Naskah voice-over (opsional)

Video ini tidak memakai narator. Teks tampil di layar seperti pada referensi, dan musik menyisakan ruang untuk suara.

Kalau ingin menambah narator, rekam baris-baris berikut dengan suara tenang dan hangat, tempo pelan, jeda pendek di setiap koma. Mulai di detik yang tertera.

| Mulai | Baris |
|---|---|
| 0:04.3 | Kita semua datang dari jalan yang berbeda. |
| 0:08.0 | Ada yang mengejar mimpi, baris demi baris. |
| 0:11.9 | Ada yang berjuang sepulang kerja, demi hari esok. |
| 0:15.8 | Ada yang bersiap melangkah hingga ke luar negeri. |
| 0:20.2 | Ada yang sekadar ingin menikmati setiap prosesnya. |
| 0:24.4 | Namun, kita semua butuh satu rumah untuk tumbuh. |
| 0:28.5 | Untuk belajar. |
| 0:30.1 | Untuk bertumbuh. |
| 0:32.5 | Untuk diri sendiri. |
| 0:36.6 | Untuk keluarga yang menunggu di rumah. |
| 0:40.8 | Untuk kembali melangkah, bersama. |
| 0:44.9 | Hingga hari itu tiba. |
| 0:49.1 | Beda jalan, satu almamater. |
| 0:51.8 | Institut Citra Buana Indonesia. |

## Versi fotorealistis (generator video AI)

Lihat **`PROMPT-AI.md`**. Isinya:

- alur kerja di Veo atau Kling
- blok gaya yang sama untuk semua shot
- deskripsi tokoh agar wajah dan jas konsisten
- prompt untuk 18 klip yang meniru video referensi shot demi shot

Waktu tiap shot sama dengan versi ilustrasi ini, sehingga musik, subtitle, dan kartu penutupnya bisa dipakai ulang.

## Yang perlu dicek sebelum dipublikasikan

- **Destinasi magang di papan bandara:** brosur menyebut Taiwan, Hongkong, Eropa, dan Timur Tengah. Amsterdam dan Doha hanya contoh kota untuk Eropa dan Timur Tengah. Ganti bila ada kota mitra yang sebenarnya (ubah daftar `DEST` di `src/film.html`).
- **Gedung kampus** digambar bergaya ilustrasi, belum meniru Gedung Graha Pratama yang asli.
- **Info PMB dan daftar prodi** di penutup diambil dari Brosur 2027–2028: gratis biaya pendaftaran Gelombang 1 (Nov 2026 – Apr 2027), beasiswa KIP, pmb.cbi.ac.id, dan WA 0858-6049-1611. Pastikan masih berlaku saat video ditayangkan.

## Render ulang

```bash
cd src
node render.js stills /tmp/cek 6 21.5 45          # cek beberapa frame (PNG)
node render.js video  ../silent.mp4 30            # render video tanpa suara (±2,5 menit)
python3 music.py ../score.wav                     # sintesis musik
ffmpeg -i ../silent.mp4 -i ../score.wav -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 192k \
  -af "acompressor=threshold=-24dB:ratio=3:attack=20:release=250,loudnorm=I=-16:TP=-1.5:LRA=9" \
  -movflags +faststart -shortest ../beda-jalan-satu-almamater.mp4
```

Teks subtitle ada di array `SUBS` dan urutan serta durasi adegan di array `SCENES`. Keduanya ada di bagian akhir `src/film.html`.
