# Pengujian

```bash
python3 tests/run_tests.py
python3 -m unittest discover -s tests -v
```

Kelompok uji: struktur folder, validasi 12 SKILL.md (frontmatter, section wajib,
referensi antar-skill), mesin workflow (transisi, dependensi, bukti, revisi,
self-approval, gerbang kredit/publikasi), adapter FFmpeg (klip sintetis nyata
bila ffmpeg tersedia), stub integrasi belum terhubung, dan pemindaian rahasia
(API key/token/password) di seluruh repo.

Tahap 2 (21 Desember 2026) menambahkan `tests/test_skill_simulations.py`:
simulasi tugas nyata per skill memakai data proyek CEO Dingin dan preview
Ujian Satu Tahun bila tersedia (fixture setara bila tidak, mis. dari ZIP),
plus uji konsistensi antar-skill (hubungan dua arah, kosakata enam status,
registry 12 agen selaras 12 skill). Hasil per skill ada di
`docs/laporan-tes-12-skill-2026-12-21.md`. Skill yang fungsi intinya butuh
layanan eksternal belum terhubung dilaporkan PARTIAL, bukan PASS penuh.
