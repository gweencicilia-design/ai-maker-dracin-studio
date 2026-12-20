# Kaggle Research — AI MAKER DRACIN STUDIO

Modul **penelitian dan eksperimen**, bukan server produksi dan bukan
pengganti Google Flow/Veo.

## Aturan
- Kaggle hanya untuk eksperimen: uji model open-source, analisis
  naskah/karakter, eksperimen ML dengan GPU yang tersedia.
- Jangan menjalankan server API produksi di Kaggle; jangan jadikan
  Kaggle layanan generasi video/gambar untuk pengguna.
- Patuhi kebijakan Kaggle; jangan mengakali batas GPU/quota.
- Jangan menyimpan API key di notebook publik (atau notebook mana
  pun). Gunakan Kaggle Secrets / secure credential prompt Muse.
- Dataset hanya yang diizinkan; catat lisensinya di registry.
  Lisensi tidak jelas = `needs_verification`, jangan pakai produksi.

## Status (21 Des 2026)
- Account connection: **Disconnected** — kredensial Kaggle belum
  terhubung di Muse (pemilik memasukkannya via secure prompt).
- Notebook access: unknown. GPU availability: unknown.
  Quota: unknown. Semuanya unknown sampai akun terhubung dan run
  nyata terbukti — angka tidak dikarang.

## Isi folder
- `template-eksperimen.ipynb` — template notebook aman tanpa secret.
- Registry notebook/eksperimen dikelola helper skill
  `dracin-kaggle-research` (`scripts/kaggle_research.py`).
