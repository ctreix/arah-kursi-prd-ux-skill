# INTERACTION-SPEC

## 1. Alur utama

Layar 1 (Cari) > 2 (Kereta) > 3 (Kursi) > 4 (Periksa) > 5 (Selesai). Tombol kembali tersedia di layar 2-4. Layar 5 hanya punya "Ulangi simulasi".

## 2. Status elemen

| Elemen | Status | Tampilan dan perilaku |
|---|---|---|
| Kursi | tersedia | Garis solid, panah + nomor. Ketuk memilih. |
| Kursi | terisi | Garis putus-putus, pola diagonal. Ketuk menampilkan pesan error, tidak memilih. |
| Kursi | dipilih | Latar biru, teks putih, `aria-pressed=true`. Hanya satu kursi dipilih. Ketuk kursi lain memindahkan pilihan. |
| Kursi | diredupkan | Opasitas 30% bila tidak sesuai filter. Tetap bisa diketuk. |
| Chip filter | aktif | Latar biru, `aria-pressed=true`. Satu filter aktif pada satu waktu. |
| Tombol Lanjut | nonaktif | Abu-abu, teks "Pilih kursi dulu". |
| Tombol Lanjut | aktif | Biru, teks "Lanjut dengan kursi X". |

## 3. Pesan

| Kondisi | Pesan | Tampil di |
|---|---|---|
| Stasiun asal = tujuan | "Stasiun asal dan tujuan tidak boleh sama. Ubah salah satunya." | Bawah form, `role=alert` |
| Tanggal kosong | "Pilih tanggal berangkat." | Bawah form |
| Kursi terisi diketuk | "Kursi {id} sudah terisi. Pilih kursi lain." | Kotak info, `role=alert` |
| Filter tanpa kursi | "Semua kursi dengan arah hadap ini sudah terisi di kereta ini." + tombol "Tampilkan semua kursi" | Atas denah |

## 4. Fokus dan keyboard

- Setelah pindah layar, fokus ke `<main>` dan gulir ke atas.
- Setelah menekan kursi atau chip, fokus kembali ke elemen yang sama (AC-06).
- Urutan Tab mengikuti urutan visual. Enter/Spasi mengaktifkan.
- Fokus terlihat: garis oranye 3 px.

## 5. Pengumuman pembaca layar

Saat kursi dipilih: "Kursi 2A, Searah laju kereta, dipilih". Saat kursi terisi ditekan: pesan error. Dilakukan lewat wilayah `aria-live=polite`.

## 6. Gerak

Tidak ada animasi. `prefers-reduced-motion` dihormati.
