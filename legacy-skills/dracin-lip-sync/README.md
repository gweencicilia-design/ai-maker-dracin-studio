# dracin-lip-sync

Skill Muse untuk merencanakan, memeriksa, dan melakukan QC lip-sync dialog drama vertikal.

## Isi
- `SKILL.md` — instruksi utama dan batasan keselamatan
- `references/` — preflight, kontrak adapter, QC, troubleshooting
- `templates/` — brief adegan dan laporan tes
- `scripts/validate_report.py` — validasi struktur laporan secara lokal

## Batas kemampuan
Paket ini bukan model lip-sync atau server render. Paket tidak menyertakan MuseTalk, Wav2Lip, Wan S2V, model weights, API, kredensial, atau layanan cloud. Backend harus dipilih, dikonfigurasi, dan diuji secara terpisah.

## Uji validator
```bash
python scripts/validate_report.py templates/lipsync-test-report.json
```

Template awal berstatus `BLOCKED`; itu memang disengaja sampai bukti backend dan render nyata tersedia.

## Instalasi
Unggah folder `dracin-lip-sync` ke repository skill yang digunakan Muse sesuai struktur repository Anda. Jangan menimpa skill atau konfigurasi lama. Setelah Muse dapat membaca `SKILL.md`, jalankan audit read-only terlebih dahulu.
