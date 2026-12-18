# Changelog

## [0.2.0] - 2026-12-18
Versi PRD + UX Skill, dibangun dari prototipe 0.1.0 (repo PRD only).

### Ditambahkan
- UX-SPEC.md, INTERACTION-SPEC.md, DESIGN-SYSTEM.md, ACCEPTANCE-CRITERIA.md, AGENTS.md, skills/ux-skill/SKILL.md.
- tests/acceptance.py: uji otomatis 12 kriteria penerimaan.
- Denah diberi penanda DEPAN KERETA dan BELAKANG KERETA (AC-02).
- Chip filter menampilkan jumlah kursi tersedia (AC-03).
- Empty state filter dengan tombol "Tampilkan semua kursi". Kereta Contoh C memicunya (AC-04).
- Penunjuk langkah berlabel teks dan aria-current (AC-07).
- Bilah aksi bawah yang selalu terlihat, berisi "Lanjut dengan kursi X" (AC-11).
- Pengumuman aria-live saat kursi dipilih.
- Token desain di CSS, mengikuti DESIGN-SYSTEM.md.

### Diperbaiki
- Fokus keyboard tidak lagi hilang setelah menekan kursi atau filter (AC-06).
- Data kursi terisi berbeda per kereta.
- Pesan error stasiun sama kini menyertakan cara memperbaiki.

### Diketahui belum beres
- Belum diuji dengan pembaca layar sungguhan.
- Data arah hadap rekaan.
- Kriteria penerimaan ditulis oleh pembuat yang sama, jadi belum independen.

## [0.1.0] - 2026-11-24
Versi awal (lihat repo PRD only): 5 layar, indikator arah hadap, filter, error state.
