# dracin-pipeline-recovery v1.0

Paket skill Muse untuk audit dan pemulihan lima skill Pending-test di MUSE DRACIN STUDIO.

## Isi
- `SKILL.md` — instruksi orkestrator dan aturan keselamatan.
- `references/` — prosedur khusus ComfyUI, Hua Mei, Wan 2.2, lip-sync, dan WhisperX.
- `templates/recovery-report-template.json` — format laporan hasil.
- `templates/evidence-checklist.md` — daftar bukti kelulusan.
- `scripts/validate_report.py` — pemeriksa struktur laporan dan gerbang status.

## Instalasi dan pemakaian
1. Audit lokasi skill dan format yang didukung Muse terlebih dahulu.
2. Unggah folder `dracin-pipeline-recovery` ke direktori skill yang benar sesuai dokumentasi Muse Anda.
3. Jangan menimpa skill lama. Jika folder dengan nama sama sudah ada, hentikan dan minta persetujuan.
4. Minta Muse membaca `SKILL.md` dan seluruh referensi.
5. Jalankan pertama kali dalam mode read-only.
6. Setelah laporan awal ditinjau, minta persetujuan sebelum perubahan konfigurasi, instalasi, tes berbayar, atau perubahan status dashboard.

## Catatan penting
Paket ini tidak menyertakan ComfyUI, Wan 2.2 weights, MuseTalk, WhisperX, SDXL, IP-Adapter, Kaggle runtime, fal.ai credits, atau layanan hosting. Paket ini juga tidak memasang apa pun dengan sendirinya.
