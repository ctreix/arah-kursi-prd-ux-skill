---
name: ux-skill
description: Prosedur dan checklist UX untuk merancang atau meninjau layar pemilihan kursi kereta pada proyek simulasi arah hadap. Dipakai sebelum dan sesudah mengubah UI.
---

# UX Skill

Skill ini mengubah proses UX dari Worksheet 1-13 menjadi prosedur yang dapat diulang oleh agen AI atau mahasiswa.

## Kapan dipakai

Setiap kali ada permintaan membuat, mengubah, atau meninjau layar di proyek ini.

## Prosedur

1. **Rumuskan masalah pengguna.** Tulis satu kalimat: siapa, ingin apa, terhambat apa. Pisahkan masalah, penyebab, kebutuhan, dan solusi. Tandai FAKTA / INTERPRETASI / ASUMSI.
2. **Telusuri ke kebutuhan.** Hubungkan perubahan ke KU-x di README. Tanpa KU, tanyakan apakah perubahan perlu.
3. **Tentukan tugas pengguna.** Format: Start > Action > Task > Result (Workbook P12).
4. **Rancang dengan checklist** di bawah. Gunakan token di DESIGN-SYSTEM.md.
5. **Tulis kriteria penerimaan** yang dapat diuji (Given/When/Then) sebelum atau bersamaan dengan kode.
6. **Bangun, lalu jalankan** `tests/acceptance.py`.
7. **Uji dengan pengguna** (Think Aloud). Skill ini tidak menggantikan langkah ini.
8. **Catat** di CHANGELOG, termasuk yang belum beres.

## Checklist rancangan

| Area | Pertanyaan |
|---|---|
| Navigation | Apakah pengguna tahu sedang di mana dan bagaimana kembali? |
| Hierarchy | Apakah hal terpenting paling menonjol? Satu aksi utama per layar? |
| CTA | Apakah teks tombol menyebut hasilnya ("Lanjut dengan kursi 2A")? |
| Content | Apakah istilah dikenal pengguna? Apakah simbol baru dijelaskan di tempat? |
| Feedback | Apakah setiap aksi menghasilkan respons yang terlihat dan terbaca? |
| Error state | Apakah pesan berisi penyebab dan cara memperbaiki? |
| Empty state | Apakah keadaan kosong bisa terjadi, dan ada jalan keluar? |
| Aksesibilitas | Target 44 px, tidak hanya warna, label aksesibel, fokus terlihat dan tidak hilang |
| Kejujuran | Apakah ada klaim tanpa data? Apakah tampilan bisa disangka resmi? |

## Aturan penulisan

Kalimat pendek, kata sehari-hari, aktif. Tombol menyatakan aksi. Pesan error menyatakan masalah lalu solusi. Hindari "mohon maaf" berulang dan istilah teknis.

## Aturan pelaporan

Pisahkan observasi dari interpretasi. Sebut ukuran sampel. Jangan menyatakan "terbukti" dari 3 sampai 5 pengguna. Akui batas.

## Keluaran yang diharapkan

Perubahan kode, pembaruan UX-SPEC/INTERACTION-SPEC/ACCEPTANCE-CRITERIA bila relevan, hasil `tests/acceptance.py`, dan baris CHANGELOG.
