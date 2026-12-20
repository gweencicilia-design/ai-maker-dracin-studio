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
