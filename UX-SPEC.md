# UX-SPEC

Keputusan UX per layar. Kolom "Sumber" menunjuk bukti dari worksheet. Label: FAKTA (dari observasi/wawancara), INTERPRETASI, ASUMSI.

## 1. Prinsip

1. Arah hadap harus terlihat saat memilih kursi, tanpa pindah layar (KU-1, FAKTA: responden mencari di luar aplikasi).
2. Informasi tidak bergantung pada warna atau simbol saja: panah + teks (KU-3, INTERPRETASI).
3. Pengguna selalu tahu posisinya: langkah, kereta, kursi terpilih.
4. Setiap kegagalan menjelaskan penyebab dan jalan keluar.
5. Jangan menampilkan seolah-olah data nyata: banner prototipe selalu terlihat.

## 2. Keputusan per layar

| Layar | Keputusan | Alasan | Sumber |
|---|---|---|---|
| 1 Cari Kereta | Tiga kolom saja (asal, tujuan, tanggal) | Fokus ke tugas inti, bukan fitur pencarian | Lingkup W8 |
| 1 | Error stasiun sama berisi cara memperbaiki | Pesan yang hanya menyebut larangan tidak memberi jalan keluar | Prinsip 4 |
| 2 Pilih Kereta | Kartu menampilkan nama, kelas, jam, harga | Cukup untuk memilih, arah hadap diurus layar 3 | Lingkup |
| 3 Pilih Kursi | Penanda ↑/↓ di setiap kursi + nomor | Arah terlihat tanpa ketuk | KU-1 |
| 3 | Label "DEPAN KERETA" di atas, "BELAKANG KERETA" di bawah denah | Panah tanpa acuan bisa ditafsirkan salah (↑ menurut siapa?) | INTERPRETASI, perlu dibuktikan di usability test |
| 3 | Legenda dua baris: simbol arah, dan status kursi | Simbol baru perlu dijelaskan di tempat | KU-3 |
| 3 | Chip filter dengan jumlah kursi tersedia | Pengguna tahu hasil sebelum menekan | KU-1 |
| 3 | Kotak info kalimat penuh untuk kursi terpilih | Menghindari salah tafsir simbol | KU-3 |
| 3 | Bilah aksi bawah yang menyebut kursi terpilih | Tombol tidak tertinggal di bawah denah panjang; konfirmasi pilihan | Prinsip 3 |
| 4 Periksa Pesanan | Baris "Arah hadap" dalam kata | Pengguna yakin sebelum lanjut | KU-4, INTERPRETASI (prioritas rendah) |
| 4 | "Ganti kursi" mempertahankan pilihan | Mengubah pilihan tidak mengulang dari nol | FR-8 |
| 5 Selesai | Pernyataan jelas "bukan tiket" | Menghindari salah paham | Prinsip 5 |

## 3. Hal yang sengaja tidak dikerjakan

- Istilah sub-kelas dan kontras filter dari temuan W1 belum dibahas (tidak diambil).
- Data arah hadap nyata (KU-2) tidak bisa dipenuhi tanpa operator.

## 4. Wireframe Checklist (Workbook P12)

| Item | Bukti |
|---|---|
| Navigation | Tombol kembali, penunjuk langkah berlabel (AC-07) |
| Hierarchy | Judul layar, denah dominan, satu tombol utama per layar |
| CTA | Cari kereta / Lanjut dengan kursi X / Konfirmasi / Ulangi |
| Content | Legenda, label DEPAN/BELAKANG, keterangan kalimat (AC-02) |
| Feedback | Kursi terpilih berubah, kotak info, aria-live |
| Error state | Stasiun sama, kursi terisi (AC-09) |
| Empty state | Filter tanpa kursi tersedia di Kereta Contoh C (AC-04) |

## 5. Hipotesis yang akan diuji di Worksheet 13

- H1: Pengguna dapat menyebut arah hadap kursi pilihan tanpa bantuan.
- H2: Label DEPAN/BELAKANG mengurangi salah tafsir panah. Hipotesis ini belum didukung data.
