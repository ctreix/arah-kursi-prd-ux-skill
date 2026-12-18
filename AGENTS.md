# AGENTS.md

Aturan untuk agen AI (atau orang) yang mengubah proyek ini.

## Konteks

Prototipe web statis (satu `index.html`) untuk tugas kuliah Rekayasa Interaksi. Masalah yang disimulasikan: tidak adanya indikator arah hadap kursi di layar Select Seat aplikasi Access by KAI. Bukan aplikasi resmi, data semuanya contoh.

## Bacaan wajib sebelum mengubah apa pun

1. `README.md` (PRD, kebutuhan, ruang lingkup)
2. `UX-SPEC.md`, `INTERACTION-SPEC.md`, `DESIGN-SYSTEM.md`
3. `ACCEPTANCE-CRITERIA.md`
4. `skills/ux-skill/SKILL.md` (prosedur dan checklist UX)

## Aturan

1. Jangan menambah fitur di luar ruang lingkup README bagian 8 tanpa memperbarui PRD lebih dulu.
2. Setiap perubahan UI harus mengikuti token di DESIGN-SYSTEM.md. Jangan menulis warna atau ukuran mentah di CSS.
3. Setiap perubahan perilaku memperbarui INTERACTION-SPEC.md dan, bila perlu, ACCEPTANCE-CRITERIA.md.
4. Jalankan `python3 tests/acceptance.py index.html` sebelum selesai. Semua kriteria harus lulus. Jangan melonggarkan kriteria agar lulus.
5. Perbarui CHANGELOG.md pada setiap perubahan.
6. Pertahankan banner "Prototipe konsep untuk tugas kuliah. Bukan aplikasi resmi KAI." Jangan memakai logo, nama merek, atau tampilan yang meniru KAI.
7. Jangan menambahkan login, pembayaran, atau pengumpulan data pribadi.
8. Jangan menulis hasil riset, angka pengujian, atau kutipan pengguna yang tidak ada di worksheet. Tandai ASUMSI, INTERPRETASI, atau FAKTA.
9. Bahasa antarmuka dan dokumen: Indonesia sederhana. Tanpa dependensi eksternal.

## Selesai berarti

AC lulus 12/12, tidak ada error konsol, dokumen sinkron dengan kode, CHANGELOG diperbarui.
