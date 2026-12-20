---
name: whisperx-subtitle-validation
description: Memvalidasi transkripsi dan alignment WhisperX untuk subtitle Episode 1.
---

# WhisperX — Subtitle & Alignment Validation

## Tujuan
Memastikan keluaran WhisperX berupa SRT dan JSON alignment tersedia, valid, dan sinkron dengan audio Episode 1.

## Input
- Audio final/approved Episode 1.
- Hasil `.srt`.
- Hasil JSON alignment.
- Metadata model dan konfigurasi yang benar-benar digunakan, bila tersedia.

## Prosedur
1. Pastikan file audio sumber adalah versi yang disetujui.
2. Temukan hasil WhisperX yang sudah ada; jangan mengulang job yang sedang berjalan.
3. Validasi struktur SRT: nomor urut, format timestamp, teks, dan urutan waktu.
4. Validasi JSON: dapat diparse, struktur segmen/kata konsisten, dan timestamp numerik.
5. Pastikan `start < end`, timestamp tidak negatif, dan segmen berada dalam durasi audio.
6. Periksa overlap, jeda tidak wajar, kata terpotong, dan ketidaksesuaian terhadap audio.
7. Ambil sampel awal, tengah, dan akhir untuk pemeriksaan manual.
8. Catat temuan dan lokasi file bukti.

## Kriteria PASS
- SRT dan JSON tersedia serta dapat dibaca.
- Timestamp berada dalam durasi audio.
- Tidak ada kerusakan struktur atau urutan waktu.
- Sampel audio cocok dengan teks dan timing.
- QC timestamp disetujui.

## Status
Gunakan `PASS`, `FAIL`, atau `BLOCKED`. Jangan mengubah status skill induk otomatis. Jika output belum tersedia, laporkan `BLOCKED`, bukan membuat file pengganti.
