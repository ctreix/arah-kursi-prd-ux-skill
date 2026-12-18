# PRD: Simulasi Indikator Arah Hadap Kursi (Studi Kasus Access by KAI)

Repo ini adalah versi **PRD + UX Skill**: PRD, spesifikasi UX, UX Skill, `AGENTS.md`, kode, dan deployment. Versi pembanding **PRD only** ada di repo terpisah.
Tugas: Worksheet 12 / Project Vibe Code, mata kuliah Rekayasa Interaksi.

> Prototipe konsep untuk tugas kuliah. Bukan aplikasi resmi KAI. Semua data (kereta, harga, kursi) adalah data contoh.

- Website: https://ctreix.github.io/arah-kursi-prd-ux-skill/
- Repo PRD only (pembanding): https://github.com/ctreix/arah-kursi-prd-only

## Daftar Berkas

| Berkas | Isi |
|---|---|
| `README.md` | PRD (berkas ini) dan perbandingan PRD only vs PRD+UX Skill |
| `CHANGELOG.md` | Riwayat perubahan |
| `UX-SPEC.md` | Keputusan UX per layar, alasan, dan sumbernya |
| `INTERACTION-SPEC.md` | Perilaku interaksi, status, dan pesan |
| `DESIGN-SYSTEM.md` | Token warna, jarak, ukuran, dan aturan komponen |
| `ACCEPTANCE-CRITERIA.md` | 12 kriteria penerimaan yang dapat diuji |
| `AGENTS.md` | Aturan kerja untuk agen AI yang mengubah proyek ini |
| `skills/ux-skill/SKILL.md` | UX Skill: prosedur dan checklist UX |
| `index.html` | Kode sumber aplikasi (satu berkas) |
| `tests/acceptance.py` | Uji otomatis kriteria penerimaan |
| `docs/` | Tangkapan layar |

## 1. Latar Belakang dan Masalah

Pada layar Select Seat di Access by KAI tidak ada penanda visual arah hadap kursi (searah atau berlawanan arah laju kereta). Pengguna yang ingin tahu arah hadap harus mencari di luar aplikasi atau menebak. Temuan berasal dari observasi (Worksheet 1) dan wawancara 3 responden (Worksheet 5).

Batasan: 3 responden adalah sampel kecil dan mungkin bias seleksi. Temuan adalah hipotesis, bukan bukti umum.

## 2. Pengguna

Persona Reza (Worksheet 6): penumpang kereta jarak menengah, peka terhadap mabuk perjalanan, memesan sendiri lewat aplikasi.

## 3. Tujuan dan Metrik

Semua target adalah USULAN dan belum diukur.

| Metrik | Kondisi awal (observasi W5) | Target usulan |
|---|---|---|
| Pengguna menyebut arah hadap kursi tanpa sumber luar | 0 dari 3 lewat aplikasi | 3 dari 3 |
| Waktu memilih kursi sesuai preferensi arah | 3:15, 4:10, 2:20 | di bawah 2:00 |
| Pengguna mencari konfirmasi di luar aplikasi | belum dihitung per responden | 0 dari 3 |

Hasil usability test prototipe ini ada di laporan Worksheet 13.

## 4. Kebutuhan Pengguna (Worksheet 8)

| ID | Kebutuhan | Prioritas | Catatan |
|---|---|---|---|
| KU-1 | Pengguna tahu arah hadap kursi saat memilih | Tinggi | |
| KU-2 | Informasi arah hadap akurat dan bisa dipercaya | Tinggi | ASUMSI: ketersediaan data dari operator belum diketahui |
| KU-3 | Informasi mudah dipahami pengguna dengan literasi digital beragam | Sedang | |
| KU-4 | Pengguna yakin sebelum membayar | Rendah | INTERPRETASI |

## 5. Kebutuhan Fungsional

| ID | Kebutuhan | Dari | Kriteria |
|---|---|---|---|
| FR-1 | Setiap kursi menampilkan penanda arah hadap (panah + teks, bukan warna saja) | KU-1, KU-3 | AC-01 |
| FR-2 | Ketuk kursi menampilkan keterangan arah hadap dalam kalimat | KU-1 | AC-01 |
| FR-3 | Filter kursi berdasarkan arah hadap, dengan jumlah kursi tersedia | KU-1 | AC-03 |
| FR-4 | Denah menandai ujung DEPAN dan BELAKANG kereta, plus legenda simbol | KU-3 | AC-02 |
| FR-5 | Ringkasan pesanan memuat arah hadap kursi terpilih | KU-4 | AC-12 |
| FR-6 | Kursi terisi tidak dapat dipilih, pesan penjelasan tampil | KU-2 | AC-09 |
| FR-7 | Bila filter tidak punya kursi tersedia, tampil empty state dengan jalan keluar | KU-1 | AC-04 |
| FR-8 | Ganti kursi dari ringkasan mempertahankan pilihan sebelumnya | KU-4 | AC-10 |

## 6. Kebutuhan Non-Fungsional

Target sentuh minimal 44 px (AC-05), tombol aksi utama selalu terlihat (AC-11), fokus keyboard tetap pada elemen yang ditekan (AC-06), penunjuk langkah berlabel (AC-07), tanpa scroll horizontal di 360 px (AC-08). Rincian di `DESIGN-SYSTEM.md` dan `ACCEPTANCE-CRITERIA.md`.

## 7. User Stories

1. Sebagai penumpang yang mudah mabuk perjalanan, saya ingin melihat arah hadap setiap kursi agar bisa memilih kursi searah laju.
2. Sebagai penumpang, saya ingin memfilter kursi menurut arah hadap dan tahu jumlahnya agar tidak memeriksa satu per satu.
3. Sebagai penumpang, saya ingin tahu bagian mana denah yang depan agar tidak salah menafsirkan panah.
4. Sebagai penumpang, saya ingin arah hadap tampil di ringkasan agar yakin sebelum lanjut.
5. Sebagai penumpang, saya ingin tahu mengapa kursi tidak bisa dipilih atau kenapa filter kosong.
6. Sebagai pengguna pembaca layar atau keyboard, saya ingin nomor, status, dan arah hadap dibacakan dan fokus tidak hilang.

## 8. Ruang Lingkup

Termasuk: 5 layar, data contoh, indikator + filter arah hadap, 3 kereta contoh (kereta C sengaja tidak punya kursi searah laju yang tersisa untuk menguji empty state).
Tidak termasuk: login, pembayaran, data nyata KAI, banyak penumpang, backend, PHP, database. Aplikasi statis. Aturan data contoh: baris 1-5 searah laju, baris 6-10 berlawanan (rekaan).

## 9. Screen Architecture Flow

| Layar | Nama | Aksi utama | Menuju |
|---|---|---|---|
| 1 | Cari Kereta | Cari kereta | 2 |
| 2 | Pilih Kereta | Ketuk kartu kereta | 3 |
| 3 | Pilih Kursi | Ketuk kursi, filter, Lanjut | 4 |
| 4 | Periksa Pesanan | Konfirmasi / Ganti kursi | 5 atau 3 |
| 5 | Selesai (Simulasi) | Ulangi simulasi | 1 |

## 10. Wireframe Checklist

Navigation, Hierarchy, CTA, Content, Feedback, Error state, dan Empty state semuanya ada. Buktinya per item ada di `UX-SPEC.md` bagian 4 dan lolos di `tests/acceptance.py`.

## 11. Perbandingan: PRD only vs PRD + UX Skill

Kedua versi memakai PRD dasar yang sama (Worksheet 1-8) dan tampilan awal yang sama. Perbedaannya adalah apa yang ditulis sebelum kode dibuat.

### 11.1 Perbedaan isi repo

| Aspek | PRD only | PRD + UX Skill |
|---|---|---|
| Berkas dokumentasi | README, CHANGELOG | + UX-SPEC, INTERACTION-SPEC, DESIGN-SYSTEM, ACCEPTANCE-CRITERIA, AGENTS, SKILL |
| Keputusan UX | tersirat di kode | tertulis dengan alasan dan sumber |
| Kriteria selesai | daftar FR tanpa batas ukur | 12 kriteria yang diuji otomatis |
| Gaya visual | nilai langsung di CSS | token di DESIGN-SYSTEM, dipakai di CSS |
| Arahan untuk AI | tidak ada | AGENTS.md + UX Skill |

### 11.2 Perbedaan hasil: uji kriteria penerimaan

Kedua aplikasi dijalankan dengan `tests/acceptance.py` (Playwright, Chromium, lebar 390 px, versi 0.2.0).

| Kriteria | PRD only | PRD + UX Skill |
|---|---|---|
| AC-01 Label kursi: nomor, status, arah | Lulus | Lulus |
| AC-02 Denah bertanda DEPAN/BELAKANG | Gagal | Lulus |
| AC-03 Filter menampilkan jumlah kursi | Gagal | Lulus |
| AC-04 Empty state bisa dicapai dan ada jalan keluar | Gagal | Lulus |
| AC-05 Target sentuh minimal 44 px | Lulus | Lulus |
| AC-06 Fokus keyboard tetap di kursi | Gagal | Lulus |
| AC-07 Penunjuk langkah berlabel | Gagal | Lulus |
| AC-08 Tanpa scroll horizontal di 360 px | Lulus | Lulus |
| AC-09 Pesan kursi terisi, Lanjut nonaktif | Lulus | Lulus |
| AC-10 Ganti kursi mempertahankan pilihan | Lulus | Lulus |
| AC-11 Tombol Lanjut terlihat tanpa scroll | Gagal | Lulus |
| AC-12 Ringkasan memuat arah hadap | Lulus | Lulus |
| **Total** | **6 dari 12** | **12 dari 12** |

### 11.3 Batasan perbandingan (baca sebelum mengutip angka di atas)

- Kriteria penerimaan saya tulis sebagai bagian dari spesifikasi versi PRD+UX Skill, sehingga versi itu tentu lebih cocok dengannya. Angka 6 vs 12 membuktikan bahwa spesifikasi tertulis menghasilkan kode yang dapat diperiksa terhadap spesifikasi itu. Angka itu tidak membuktikan bahwa pengguna lebih terbantu.
- Kedua versi dibuat oleh orang yang sama dengan bantuan AI, dan versi PRD only dibuat lebih dulu. Sebagian kelemahan versi PRD only (misalnya fokus hilang) adalah temuan yang baru terlihat setelah pengujian, bukan sesuatu yang sengaja dipertahankan.
- Efek ke pengguna sungguhan belum dibandingkan. Usability test (Worksheet 13) hanya menguji satu prototipe, sehingga tidak ada klaim "versi B lebih mudah dipakai".
- Biaya: versi PRD+UX Skill butuh lebih banyak berkas yang harus dijaga tetap sinkron.

## 12. Keterbatasan

Sampel riset 3 responden. Data arah hadap rekaan, sumber nyatanya harus dari operator (KU-2). Pengujian aksesibilitas baru otomatis dan manual, belum dengan pembaca layar sungguhan.

## 13. Menjalankan dan Deployment

Satu berkas `index.html` tanpa dependensi. Lokal: buka di browser. Deployment: GitHub Pages (Settings > Pages > `main` / root). Uji: `pip install playwright && python3 tests/acceptance.py index.html`.
