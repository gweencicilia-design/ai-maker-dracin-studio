---
name: hua-mei-image-validation
description: Memvalidasi hasil Character Bible dan keluaran gambar Hua Mei sebelum status skill dinaikkan.
---

# Hua Mei — Image Generation Evidence & QC

## Tujuan
Memeriksa bukti keluaran karakter Hua Mei untuk DRACIN STUDIO tanpa mengubah konfigurasi generator atau menjalankan ulang job yang masih aktif.

## Input yang diharapkan
- Character Bible/ID karakter yang sudah disetujui.
- Referensi wajah yang memang diizinkan untuk proyek.
- Hasil gambar: `front`, `side`, `three-quarter`, dan `keyframe`.
- Metadata job: nama workflow, model/revisi bila tersedia, resolusi, seed bila tersedia, waktu, dan lokasi artefak.

## Prosedur
1. Periksa apakah job Kaggle terkait masih berjalan. Jika berjalan, jangan membatalkan atau mengulangnya.
2. Temukan keluaran yang sudah tersedia; jangan mengarang file atau path.
3. Pastikan semua sudut wajib tersedia dan dapat dibuka.
4. Bandingkan identitas wajah, rambut, pakaian, aksesori, dan ciri khas terhadap Character Bible yang disetujui.
5. Catat perbedaan secara spesifik; jangan melakukan face swap atau mengubah identitas.
6. Periksa resolusi, orientasi, artefak visual, anatomi, dan konsistensi pencahayaan.
7. Minta QC Yan Zheng atau pemeriksa yang ditunjuk memberi keputusan tertulis.
8. Buat laporan PASS / FAIL / BLOCKED dengan bukti.

## Kriteria PASS
- Semua empat keluaran tersedia dan terbaca.
- Identitas karakter konsisten dengan Character Bible.
- Tidak ada cacat besar yang mengganggu penggunaan keyframe.
- QC manusia/agen pemeriksa yang ditunjuk menyetujui hasil.
- Lokasi artefak dan metadata dapat ditelusuri.

## Status
- `PASS`: seluruh kriteria dan bukti terpenuhi.
- `FAIL`: ada hasil yang gagal QC.
- `BLOCKED`: job belum selesai, artefak tidak tersedia, atau akses belum ada.

Jangan mengubah status skill induk menjadi Aktif. Laporkan rekomendasi status kepada Bos AI untuk persetujuan.
