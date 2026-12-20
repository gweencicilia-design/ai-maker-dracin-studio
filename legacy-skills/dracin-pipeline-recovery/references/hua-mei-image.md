# Hua Mei 华美 — image generation recovery

## Gejala dari dashboard
Batch Kaggle dan bukti QC Yan Zheng belum selesai. Skill belum aktif penuh sampai 3 keyframe referensi wajah lulus QC.

## Diagnosis dan pemulihan
1. Verifikasi backend yang dipilih: Kaggle, ComfyUI, atau backend lain yang secara eksplisit disetujui.
2. Verifikasi akses runtime dan model; jangan menyimpulkan model terpasang hanya dari nama model di prompt.
3. Catat model/revisi, lisensi yang sudah diperiksa, VAE, adapter identitas, workflow, resolusi, seed, dan parameter aktual.
4. Pastikan Character Bible memuat identitas karakter, referensi sumber, pakaian, rambut, dan batas perubahan.
5. Jalankan satu tes kecil terlebih dahulu. Batch besar hanya setelah tes kecil lulus dan pengguna menyetujui.
6. Hasilkan tiga tampilan karakter: depan, samping, tiga-perempat. Ketiganya harus menggambarkan karakter yang sama.
7. Kirim hasil ke Yan Zheng untuk QC. Catat hasil per gambar, catatan revisi, dan keputusan.
8. Jangan menyatakan QC lulus jika bukti/keputusan QC belum tersedia.

## Kriteria lulus
- Backend terbukti dapat menjalankan workflow.
- Tiga keyframe tersedia dan dapat dibuka.
- Konsistensi identitas wajah, rambut, pakaian, dan ciri utama diterima.
- Bukti QC Yan Zheng tercatat.
- Manifest produksi lengkap dan merujuk file bukti yang benar.

Jika Kaggle belum berjalan atau bukti batch tidak ada, status tetap `PENDING_TEST` atau `BLOCKED` sesuai penyebab.
