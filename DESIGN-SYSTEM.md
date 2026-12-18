# DESIGN-SYSTEM

Nilai di bawah sama dengan token di `:root` pada `index.html`. Ubah di sini dan di CSS bersamaan.

## Warna

| Token | Nilai | Pakai untuk |
|---|---|---|
| --c-ink | #111 | Teks utama |
| --c-muted | #4a4a4a | Teks sekunder |
| --c-line | #9a9a9a | Garis, batas |
| --c-bg / --c-surface | #f4f4f2 / #fff | Latar halaman / kartu |
| --c-primary | #0b5cab | Aksi utama, pilihan |
| --c-ok / --c-ok-bg | #1b6e3a / #eef8f1 | Konfirmasi kursi |
| --c-bad / --c-bad-bg | #a32020 / #fdf1f1 | Error |
| --c-warn-bg | #fff8d6 | Banner prototipe |
| --c-focus | #f5a000 | Cincin fokus |

Aturan: arti tidak boleh hanya lewat warna. Kursi terisi memakai garis putus dan pola, kursi dipilih memakai latar penuh dan `aria-pressed`. Kontras pasangan utama dihitung dengan rumus WCAG: teks utama/putih 18,9; teks sekunder/putih 8,9; putih/biru primary 6,7; putih/tombol nonaktif 4,8; error/latar error 6,8. Semuanya di atas 4,5:1. Pasangan lain belum dihitung.

## Jarak dan ukuran

Skala jarak 4, 8, 12, 16, 24 px (`--s1` sampai `--s5`). Radius 8 dan 12 px. Target sentuh minimal 44 px (`--tap`), sesuai pedoman target sentuh platform seluler yang umum dipakai. Lebar maksimum kolom 430 px.

## Tipografi

Font sistem. Badan 16 px, kecil 13 px, judul layar 20 px, judul header 17 px. Tidak memakai font eksternal.

## Komponen

| Komponen | Aturan |
|---|---|
| Tombol utama | Tinggi min 48 px, latar primary, satu per layar. |
| Tombol sekunder | Garis primary, latar putih. |
| Chip | Tinggi min 44 px, bentuk kapsul, `aria-pressed`. |
| Kursi | Min 44 x 44 px, panah di atas nomor. Garis solid (tersedia), putus (terisi), biru penuh (dipilih). |
| Kotak info | Garis ok untuk sukses, bad untuk error. Tinggi min 64 px agar tata letak tidak melompat. |
| Banner | Selalu terlihat di semua layar. |
