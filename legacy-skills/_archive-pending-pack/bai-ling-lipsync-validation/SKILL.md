---
name: bai-ling-lipsync-validation
description: Memvalidasi keluaran MuseTalk, sinkronisasi bibir, dan konsistensi identitas Gu Chen.
---

# Bai Ling — MuseTalk Lip-sync QC

## Tujuan
Memeriksa video hasil MuseTalk untuk dialog Gu Chen sebelum hasil diterima ke pipeline DRACIN STUDIO.

## Input
- Video sumber/shot yang disetujui.
- Audio dialog final yang sesuai.
- Video output MuseTalk.
- Character Bible Gu Chen dan metadata job bila tersedia.

## Prosedur
1. Periksa apakah job render sedang berjalan. Jangan membatalkan atau menjalankan ulang.
2. Pastikan video output benar-benar tersedia dan dapat diputar.
3. Periksa durasi, resolusi, frame rate, audio, dan integritas file.
4. Bandingkan gerak mulut dengan fonem/suku kata pada audio di awal, tengah, dan akhir dialog.
5. Periksa keterlambatan, gerak mulut yang tertahan, bentuk mulut tidak wajar, dan frame flicker.
6. Periksa identitas Gu Chen: wajah, rambut, usia visual, kostum, dan ciri khas harus tetap sesuai Character Bible.
7. Catat timecode untuk setiap masalah.
8. Buat keputusan PASS / FAIL / BLOCKED dan minta QC akhir dari pemeriksa yang ditunjuk.

## Kriteria PASS
- Video dapat diputar dan audionya benar.
- Sinkronisasi bibir dapat diterima pada seluruh dialog.
- Identitas Gu Chen konsisten.
- Tidak ada artefak berat atau perubahan wajah/kostum.
- QC terdokumentasi.

Jangan mengubah status skill induk menjadi Aktif secara otomatis.
