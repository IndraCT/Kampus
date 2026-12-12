# Prompt Video AI: "Beda Jalan, Satu Almamater" (versi fotorealistis, 60 detik)

Paket prompt untuk membuat versi fotorealistis yang meniru video referensi ("Beda Jalan, Satu Jeda") shot demi shot, dalam konteks Institut Citra Buana Indonesia.

Waktu tiap shot sama persis dengan versi ilustrasi (`beda-jalan-satu-almamater.mp4`). Jadi setiap klip AI bisa langsung menggantikan adegan ilustrasinya, sementara musik, subtitle, dan kartu penutup dari versi ilustrasi tetap dipakai.

Prompt ditulis dalam bahasa Inggris karena generator video umumnya lebih patuh pada prompt berbahasa Inggris. Penjelasannya dalam bahasa Indonesia.

---

## 1. Alat dan alur kerja

**Alat utama: Google Veo 3.1** (di Google Flow atau aplikasi Gemini). **Alternatif hemat: Kling.**

1. **Buat gambar referensi tokoh dulu** (bagian 4). Unggah mockup jas almamater sebagai gambar referensi supaya bentuk jasnya sama.
2. **Buat tiap shot sebagai klip terpisah:**
   - **Veo / Flow:** pakai *Ingredients to Video* (masukkan gambar tokoh dan jas) atau *Frames to Video* (gambar awal shot). Klip Veo berdurasi 8 detik, nanti dipotong sesuai durasi di tabel.
   - **Kling:** pakai *Image to Video* dengan gambar awal. Isi kolom *Negative Prompt* dengan blok NEGATIVE di bawah.
3. **Buat 3–4 variasi per shot**, lalu pilih yang tangan dan wajahnya paling wajar.
4. **Rakit di CapCut atau Premiere** mengikuti timecode. Tempel musik dan subtitle dari versi ilustrasi, dan pakai kartu penutup (0:53.8–1:00) dari versi ilustrasi juga.
5. **Logo jangan dibuat oleh AI.** Patch di jas dibiarkan polos putih saat generate. Kalau ingin logo ICBI terlihat di close-up, tempel gambar logo di atas patch saat editing (fitur *tracking* di CapCut).
6. Audio bawaan Veo boleh dimatikan karena musik dan SFX sudah ada. Tambahkan keterangan "dibuat dengan bantuan AI" bila platform mewajibkannya.

---

## 2. Blok yang ditempel di setiap prompt

**STYLE** (tempel di akhir setiap prompt):

```
Photorealistic cinematic Indonesian TV commercial. Shot on ARRI Alexa with a 35mm anamorphic lens, shallow depth of field, subtle film grain, warm natural golden light with soft haze, teal-and-amber color grade, slow and steady camera movement, authentic everyday Indonesian location. No on-screen text, no subtitles, no logos, no watermark.
```

**NEGATIVE** (kolom Negative Prompt di Kling; di Veo tambahkan "Avoid: ..." di akhir prompt):

```
text, letters, captions, logos, brand names, watermark, distorted hands, extra fingers, deformed faces, plastic skin, cartoon, 3D render, oversaturated colors, shaky camera
```

**ALMAMATER** (ganti kata `ALMAMATER blazer` di prompt dengan deskripsi ini):

```
a single-breasted navy-blue blazer (deep indigo, #303083) with notch lapels, three gold buttons, gold cuff buttons and two flap pockets, a small plain white pentagon patch on the left chest and a small plain white hexagon patch on the right upper sleeve, worn over a white shirt
```

---

## 3. Pemeran (pakai deskripsi yang sama di setiap shot)

| Nama | Fakultas | Deskripsi (tempel apa adanya) |
|---|---|---|
| RAKA | FIK, S1 Sistem Informasi | `Raka, a 20-year-old Indonesian man, slim, short neat black hair, warm brown skin, friendly face, canvas sling bag` |
| SARI | FEB, kelas karyawan | `Sari, a 27-year-old Indonesian woman in a dusty-rose hijab, calm and determined face, an office ID lanyard` |
| NADIA | FVOK, D3 Perhotelan | `Nadia, a 21-year-old Indonesian woman in a neat cream hijab, poised hospitality posture` |
| LARAS | FIK | `Laras, a 19-year-old Indonesian woman with long straight black hair, gentle face` |
| BIMA | FEB | `Bima, a 22-year-old Indonesian man with short wavy hair` |
| ORANG TUA BIMA | – | `his father in his mid-50s with a black peci cap, brown batik shirt, checkered sarong and grey moustache; his mother in her early 50s in a purple hijab and sage-green long dress` |

---

## 4. Gambar referensi tokoh (dibuat sebelum video)

Buat satu gambar per tokoh di generator gambar (Gemini, generator gambar di Flow, atau Kling Image), dengan mockup jas sebagai referensi:

```
Character reference sheet of [DESKRIPSI TOKOH], wearing [ALMAMATER], three views side by side: full-body front, side and back, plain light-grey studio background, soft even lighting, photorealistic, consistent face and outfit across all views.
```

Simpan hasil terbaik, lalu pakai sebagai *ingredient* atau *element* di setiap shot tokoh tersebut.

---

## 5. Daftar shot

Kolom "Referensi" menunjukkan shot video asli yang ditiru.

| # | Waktu | Referensi | Versi kampus | Teks di layar |
|---|---|---|---|---|
| 01 | 0:00–0:04 | Penumpang KRL turun saat matahari terbit | Stasiun Sukabumi pagi hari, mahasiswa di antara penumpang | — |
| 02 | 0:04–0:07.6 | Pria berjalan di gang | Raka berjalan di gang menuju kampus | Kita semua datang dari jalan yang berbeda. |
| 03a–b | 0:07.6–0:11.6 | Tangan menggambar denah, tim tertawa | Tangan mengetik kode, tim FIK di lab | Ada yang mengejar mimpi, baris demi baris. |
| 04a–b | 0:11.6–0:15.6 | Tukang kayu menyerut, lalu tersenyum | Sari bekerja siang hari, kuliah malam | Ada yang berjuang sepulang kerja, demi hari esok. |
| 05a–b | 0:15.6–0:19.8 | — | Bel resepsionis hotel, bandara | Ada yang bersiap melangkah hingga ke luar negeri. |
| 06a–b | 0:19.8–0:24 | Wanita di bangku taman, profil mata terpejam | Laras membaca di taman kampus | Ada yang sekadar ingin menikmati setiap prosesnya. |
| 07a–b | 0:24–0:28.2 | Es dan kopi dituang, close-up logo gelas | Patch dijahit ke jas, close-up badge | Namun, kita semua butuh satu rumah untuk tumbuh. |
| 08 | 0:28.2–0:32 | Cooler penuh gelas | Tiga jas almamater di rak | Untuk belajar. / Untuk bertumbuh. |
| 09 | 0:32–0:36.2 | Penjual bersepeda melewati kampung saat senja | Bima pulang naik motor melewati kampung | Untuk diri sendiri. |
| 10 | 0:36.2–0:40.4 | Pemuda menghampiri pos ronda | Bima disambut orang tua di teras | Untuk keluarga yang menunggu di rumah. |
| 11 | 0:40.4–0:44.4 | Bapak-bapak tertawa di gazebo | Tiga mahasiswa tertawa di gazebo kampus | Untuk kembali melangkah, bersama. |
| 12 | 0:44.4–0:48.6 | (tambahan) | Wisuda, toga dilempar | Hingga hari itu tiba. |
| 13 | 0:48.6–0:53.8 | Gerobak di depan gedung malam, judul, logo | Gedung kampus malam, judul, logo ICBI | Beda Jalan, Satu Almamater. |
| 14 | 0:53.8–1:00 | Disclaimer | Kartu penutup PMB (pakai dari versi ilustrasi) | — |

### Shot 01 — Pagi di stasiun (4 detik)
```
Sunrise at Sukabumi railway station, West Java. A commuter train has just stopped and a crowd of passengers steps off the platform toward the camera: office workers, market traders and several university students in navy-blue blazers among them. The low golden sun is behind the train, people are backlit, dust floats in the light, gentle lens flare. Low-angle shot, slow push-in through the crowd. [STYLE]
```

### Shot 02 — Gang menuju kampus (3,6 detik)
```
Over-the-shoulder tracking shot following RAKA from behind as he walks through a narrow Indonesian alley (gang) with old brick walls, potted plants and hanging laundry, morning sunlight cutting diagonally across the path. He wears the ALMAMATER blazer with a sling bag strap across his back. At the end of the alley a modern four-storey campus building with blue flags appears in soft focus. Smooth steadicam. [STYLE]
```

**Opsional, 02b.** Meniru momen penjual kopi menyerahkan gelas di video referensi. Potong shot 02 menjadi 2 detik, lalu sisipkan klip 1,6 detik ini:
```
At the campus gate in morning backlight, a smiling senior student hands RAKA a folded navy-blue blazer; he puts it on and straightens the lapel, a quick proud nod; other students stream past in soft focus. [STYLE]
```

### Shot 03a — Tangan mengetik (2 detik)
```
Extreme close-up of hands typing quickly on a laptop keyboard at night, navy-blue blazer sleeves with gold cuff buttons, cyan screen glow on the fingers, sticky notes blurred in the background, slow lateral slide. [STYLE]
```

### Shot 03b — Tim FIK di lab (2 detik)
```
Medium shot in a campus computer lab at night: RAKA and two classmates, all in the ALMAMATER blazer, lean around one laptop as their app finally runs; they laugh and high-five, monitors glowing cyan, a warm desk lamp on the side, shallow depth of field. [STYLE]
```

### Shot 04a — Bekerja siang hari (1,8 detik)
```
Close-up of SARI's hands at her daytime office job, stamping and sorting invoices at a busy counter, late-afternoon sun through window blinds casting striped shadows, dust in the light, tactile detail. [STYLE]
```

### Shot 04b — Kuliah malam (2,2 detik)
```
Evening classroom with the last golden light through the window: SARI, now wearing the ALMAMATER blazer over her work clothes, takes a quiet breath, smiles to herself and starts writing in her notebook next to a calculator; slow push-in. [STYLE]
```

### Shot 05a — Bel resepsionis (1,6 detik)
```
Macro shot: a hand in a navy-blue blazer sleeve with gold cuff buttons presses a silver service bell on a white marble hotel reception desk, warm lobby bokeh behind, the bell vibrates slightly as it rings. [STYLE]
```

### Shot 05b — Bandara (2,6 detik)
```
NADIA, in the ALMAMATER blazer, seen from behind, stands at a huge airport window at dawn with a carry-on suitcase, watching a plane take off into an orange sky; warm sunrise light floods the terminal floor; slow push-in over her shoulder. [STYLE]
```

### Shot 06a — Taman kampus (2 detik)
```
High-angle wide shot of a quiet campus garden under big shady trees: LARAS sits alone on a wooden bench reading a book, wearing the ALMAMATER blazer; beams of sunlight pierce through the leaves, dappled light on the grass, a few leaves drift down; slow crane down. [STYLE]
```

### Shot 06b — Close-up profil (2,2 detik)
```
Close-up profile of LARAS with her eyes closed and a soft smile, enjoying the breeze; her hair moves gently; green leaf bokeh and warm backlight rim her face; the open book rests in her hands; very shallow depth of field. [STYLE]
```

### Shot 07a — Patch dijahit (2 detik)
```
Macro shot in a small tailor's workshop: a seamstress's hands carefully sew a small white pentagon patch onto the chest of a navy-blue blazer, needle and thread catching the backlight, warm window light, floating dust. [STYLE]
```

### Shot 07b — Badge jas (2,2 detik)
```
Extreme macro of navy-blue twill blazer fabric with a white embroidered pentagon patch on the chest and a gold button below it; a slow beam of light sweeps across the fabric texture; rack focus from soft to sharp; dark background. [STYLE]
```

### Shot 08 — Tiga jas almamater (3,8 detik)
```
Three identical navy-blue blazers with gold buttons hang on wooden hangers on a metal rail in a dark studio; one by one a soft spotlight turns on above each blazer, tinted green, cyan and red; slow dolly along the rail. [STYLE]
```

### Shot 09 — Pulang naik motor (4,2 detik)
```
Side tracking shot at sunset: BIMA rides a white scooter through an Indonesian village street, wearing the ALMAMATER blazer and a white half-face helmet; tiled-roof houses, electric poles, laundry lines and coconut trees pass by; children at the roadside wave at him and he waves back; the sun flares low behind the houses. [STYLE]
```

### Shot 10 — Disambut keluarga (4,2 detik)
```
Night, warm porch light of a simple West Javanese village house: BIMA, in the ALMAMATER blazer, walks across the yard toward the porch where his parents sit on a wooden bench with glasses of tea ([ORANG TUA BIMA]); they look up and break into proud, warm smiles; moths circle the bulb; the camera follows behind him, then holds. [STYLE]
```

### Shot 11 — Tertawa bersama (4 detik)
```
Night at a wooden campus gazebo under a single warm hanging bulb: RAKA, NADIA and LARAS in their ALMAMATER blazers sit side by side on a bench, laughing hard at a shared joke, one holding a phone, one a paper cup of tea; moths circle the light; the campus building glows softly behind; slow push-in. [STYLE]
```

### Shot 12 — Wisuda (4,2 detik)
```
Graduation day at golden hour in front of a modern campus building: a row of young Indonesian graduates in black gowns with colored stoles (green, cyan and red), several wearing hijabs, throw their mortarboard caps high into the air and cheer; confetti falls, sun flare; low-angle camera tilts up to follow the caps in slow motion. [STYLE]
```

### Shot 13 — Kampus malam (5,2 detik)
```
Static wide shot at night: a modern four-storey campus building with warm lit windows, lamp posts and blue flags gently waving; three small figures in navy blazers sit together on the front steps under the entrance light; deep blue sky with a few stars; leave large empty space in the top-left of the frame for a title. [STYLE]
```

Judul "Beda Jalan, Satu Almamater." dan logo ICBI ditempel saat editing di area kosong kiri atas (posisinya sama dengan versi ilustrasi).

### Shot 14 — Penutup
Pakai kartu penutup dari versi ilustrasi (0:53.8–1:00): daftar prodi, info PMB, dan pmb.cbi.ac.id. Bagian ini jangan dibuat dengan AI agar teks dan logonya akurat.

---

## 6. Narasi (opsional, bila memakai voice-over)

Suara tenang dan hangat, tempo pelan. Mulai di detik yang tertera.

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
