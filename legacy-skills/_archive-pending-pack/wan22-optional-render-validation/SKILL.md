---
name: wan22-optional-render-validation
description: Menguji hasil render Wan 2.2 sebagai jalur alternatif opsional, tanpa menghambat Google Flow.
---

# Wan 2.2 — Optional Render Validation

## Tujuan
Menyediakan prosedur verifikasi Wan 2.2 sebagai alternatif. Wan 2.2 bukan blocker produksi selama Google Flow tetap menjadi mesin render utama yang disetujui.

## Aturan
- Jangan mengunduh model besar, memasang dependensi, atau memulai render berbayar tanpa persetujuan.
- Jangan menganggap konfigurasi workflow sebagai bukti render berhasil.
- Jangan menjalankan job ulang jika ada job aktif.
- Jangan mengubah mesin render utama dari Google Flow.

## Prosedur
1. Periksa apakah model, workflow, dan backend tersedia; laporkan yang belum tersedia.
2. Pastikan pengguna telah menyetujui penggunaan storage, compute, dan biaya yang diperlukan.
3. Jika belum ada persetujuan atau prasyarat, berhenti dengan status `BLOCKED` atau `DEFERRED`.
4. Jika render yang telah disetujui selesai, verifikasi file video dapat diputar.
5. Periksa resolusi, rasio 9:16 bila diwajibkan, frame rate, durasi, gerak karakter, konsistensi identitas, dan artefak.
6. Simpan metadata render yang benar-benar tersedia: model/revisi, workflow, seed, steps, sampler, CFG, dan waktu.
7. Buat laporan QC dan rekomendasi. Jangan mengubah pipeline produksi utama.

## Status
Gunakan `PASS`, `FAIL`, `BLOCKED`, atau `DEFERRED`. Status `DEFERRED` berarti sengaja ditunda karena bukan prioritas produksi.
