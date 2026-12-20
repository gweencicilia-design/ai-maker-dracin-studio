# Dracin lip-sync recovery

## Gejala dari dashboard
MuseTalk/Wan S2V belum diuji pada shot dialog nyata.

## Diagnosis dan tes
1. Identifikasi backend lip-sync yang benar-benar tersedia: MuseTalk, Wan S2V, atau yang lain.
2. Verifikasi versi, dependency, model, dan kompatibilitas input/output.
3. Siapkan satu shot dialog pendek dengan izin penggunaan gambar dan audio.
4. Pastikan audio dialog benar-benar dipakai sebagai input, bukan sekadar musik/narasi tanpa dialog.
5. Jalankan tes pendek setelah pengguna menyetujui penggunaan komputasi/layanan.
6. Evaluasi kesesuaian gerak bibir dengan fonem, timing, jeda, ekspresi, identitas wajah, dan artefak.
7. Catat video, audio input, log, parameter, serta penilaian QC.

## Kriteria lulus
Satu shot dialog nyata berhasil dirender dan lolos pemeriksaan sinkronisasi serta identitas. Keberhasilan menghasilkan audio saja atau video tanpa gerak bibir tidak memenuhi syarat.
