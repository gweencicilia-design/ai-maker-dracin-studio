# WhisperX subtitles recovery

## Gejala dari dashboard
WhisperX belum terpasang dan belum diuji.

## Diagnosis dan tes
1. Periksa apakah WhisperX tersedia pada runtime yang dituju; catat versi dan lokasi.
2. Periksa Python/runtime, dependency, dukungan perangkat, dan model yang diperlukan.
3. Audit read-only dahulu. Jangan memasang paket atau mengubah environment tanpa persetujuan.
4. Setelah disetujui, pasang pada environment terisolasi sesuai dokumentasi versi yang dipilih; jangan merusak environment Muse yang lama.
5. Gunakan audio uji pendek yang disetujui.
6. Periksa teks, bahasa, timestamp, segmentasi, dan ekspor SRT/VTT.
7. Catat apakah alignment dan diarization dipakai serta hasilnya; jangan mengklaim keduanya jika tidak dijalankan.

## Kriteria lulus
WhisperX dapat dijalankan pada runtime target, menghasilkan transkrip dan subtitle dengan timestamp yang dapat diperiksa, dan hasil uji diterima QC.
