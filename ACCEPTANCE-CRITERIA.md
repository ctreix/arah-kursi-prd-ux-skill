# ACCEPTANCE-CRITERIA

Setiap kriteria dapat diuji. Uji otomatis: `python3 tests/acceptance.py index.html`.
Format: Given / When / Then. Lebar uji 390 px kecuali disebut lain.

| ID | FR | Kriteria |
|---|---|---|
| AC-01 | FR-1, FR-2 | Given layar Pilih Kursi, Then 40 kursi masing-masing punya `aria-label` berformat "Kursi 2A, tersedia, Searah laju kereta" (nomor, status, arah). |
| AC-02 | FR-4 | Given layar Pilih Kursi, Then teks "DEPAN KERETA" tampil di atas denah dan "BELAKANG KERETA" di bawahnya. |
| AC-03 | FR-3 | Given layar Pilih Kursi, Then dua chip filter arah menampilkan jumlah kursi tersedia dalam kurung. |
| AC-04 | FR-7 | Given Kereta Contoh C, When filter "Searah laju" dipilih, Then tampil pesan kosong dan tombol "Tampilkan semua kursi". |
| AC-05 | UXR-1 | Then semua kursi, chip, tombol, dan kartu kereta yang terlihat berukuran minimal 44 x 44 px. |
| AC-06 | UXR-4 | When kursi ditekan lewat keyboard (Enter), Then fokus tetap berada pada kursi yang sama. |
| AC-07 | KU-3 | Then penunjuk langkah memuat nama langkah dalam teks (Cari, Kereta, Kursi, Periksa, Selesai), bukan angka saja. |
| AC-08 | UXR-5 | Given lebar 360 px, Then halaman tidak bisa digulir ke samping. |
| AC-09 | FR-6 | When kursi terisi ditekan, Then pesan `role=alert` tampil dan tombol Lanjut tetap nonaktif. |
| AC-10 | FR-8 | When "Ganti kursi" ditekan dari Periksa Pesanan, Then layar Pilih Kursi menampilkan kursi sebelumnya masih terpilih. |
| AC-11 | UXR-6 | Given kursi terpilih dan layar 390 x 800, Then tombol Lanjut terlihat tanpa menggulir. |
| AC-12 | FR-5 | Then layar Periksa Pesanan memuat arah hadap kursi dalam kata (Searah / Berlawanan). |

## Definisi Selesai

Semua AC lulus, tidak ada error di konsol, README dan CHANGELOG diperbarui, dan hasil uji dicatat di README bagian 11.2.

## Catatan kejujuran

Kriteria ditulis oleh pembuat aplikasi, bukan pihak independen. Lulus 12/12 berarti sesuai spesifikasi, bukan berarti mudah dipakai. Itu hanya dibuktikan usability test dengan pengguna.
