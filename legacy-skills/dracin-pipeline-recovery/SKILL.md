---
name: dracin-pipeline-recovery
version: 1.0.0
description: Audit dan pemulihan terkontrol untuk pipeline MUSE DRACIN STUDIO: Hua Mei image generation, ComfyUI connection, Wan 2.2 video, lip-sync, dan WhisperX subtitles.
---

# DRACIN PIPELINE RECOVERY

## Tujuan
Membantu Muse mendiagnosis dan menuntaskan bukti pengujian untuk lima skill yang terlihat Pending-test:
1. `dracin_image_generation` — Hua Mei 华美
2. `comfyui-connect-preflight` — Long Fei 龙飞
3. `wan22-video` — Long Fei 龙飞
4. `dracin-lip-sync` — Bai Ling 白灵
5. `whisperx-subtitles` — Jian Feng 剪风

Skill ini adalah orkestrator audit dan pemulihan. Skill ini bukan backend render, bukan installer otomatis, dan tidak membuat koneksi eksternal dengan sendirinya.

## Batas keselamatan wajib
- Mulai dengan audit read-only. Jangan mengubah konfigurasi Muse, Gateway, agent, workflow, data proyek, percakapan, atau dashboard.
- Jangan memasang skill, model, paket, atau dependency tanpa persetujuan eksplisit pengguna.
- Jangan menghapus, menimpa, memindahkan, atau mengganti model/file yang sudah ada.
- Jangan meminta password, token, cookie, API key, atau kredensial rahasia di chat. Minta pengguna memasukkannya langsung ke pengelola rahasia/halaman resmi.
- Jangan mengirim file privat ke Kaggle, fal.ai, atau layanan lain tanpa persetujuan.
- Jangan mengklaim endpoint, model, saldo, GPU, render, instalasi, atau QC berhasil tanpa bukti yang dapat diperiksa.
- Jangan mengubah `Pending-test` menjadi `Aktif` hanya karena preflight lulus. Aktif hanya setelah seluruh kriteria penerimaan skill terkait dipenuhi dan pengguna menyetujui perubahan status.
- Jika backend tidak tersedia, laporkan blocker dan pilihan langkah berikutnya. Jangan membuat hasil render palsu atau mengganti tes nyata dengan simulasi.
- Jangan mengubah skill/agent lain di luar lima target di atas.

## Urutan kerja
### Fase 0 — Catat keadaan awal
1. Baca status dashboard dan catat kelima status awal.
2. Catat versi skill, lokasi eksekusi, waktu pemeriksaan, dan bukti yang tersedia.
3. Jangan mengedit apa pun.
4. Buat salinan laporan awal di `templates/recovery-report-template.json`.

### Fase 1 — ComfyUI connection preflight
Ikuti `references/comfyui-preflight.md`.
- Tentukan apakah ComfyUI berjalan di mesin yang dapat dijangkau Muse.
- Minta endpoint non-rahasia (misalnya URL dasar) hanya jika perlu.
- Uji konektivitas dan endpoint status/health yang memang didukung instalasi tersebut.
- Jangan mengarang path API. Periksa dokumentasi/konfigurasi versi yang sedang dipakai.
- Bedakan: `NOT_CONFIGURED`, `UNREACHABLE`, `AUTH_REQUIRED`, `HEALTHY`, `UNKNOWN`.
- Jangan menyimpan token di laporan.

### Fase 2 — Hua Mei image generation
Ikuti `references/hua-mei-image.md`.
- Pastikan backend yang dipilih (misalnya ComfyUI atau Kaggle) benar-benar dapat diakses.
- Catat model, versi/revisi, VAE, adapter identitas, resolusi, dan parameter yang benar-benar digunakan.
- Pastikan Character Bible tersedia dan referensi wajah milik proyek yang sama.
- Hasilkan hanya tes kecil yang disetujui pengguna; jangan menjalankan batch besar otomatis.
- Wajib ada 3 keyframe/referensi sudut (depan, samping, tiga-perempat) dan bukti QC Yan Zheng.
- Status tetap `Pending-test` bila salah satu bukti wajib belum ada.

### Fase 3 — Wan 2.2 video
Ikuti `references/wan22-video.md`.
- Periksa backend yang dipilih, akses model, ruang penyimpanan, kapasitas komputasi, dan status saldo/kuota layanan jika layanan berbayar dipakai.
- Jangan menganggap fal.ai wajib. Gunakan hanya backend yang telah dipilih dan disetujui pengguna.
- Jangan mengisi saldo, membeli kredit, mengaktifkan langganan, atau mengirim pekerjaan berbayar tanpa persetujuan eksplisit.
- Jalankan satu render uji pendek hanya setelah backend dan biaya disetujui.
- Simpan file hasil, metadata parameter, log, dan hasil pemutaran/QC.
- Render gagal atau hanya preview bukan bukti lulus.

### Fase 4 — Lip-sync
Ikuti `references/lip-sync.md`.
- Pastikan mesin lip-sync benar-benar tersedia dan kompatibel dengan backend video.
- Gunakan satu shot dialog uji yang disetujui, audio yang sah digunakan, dan karakter yang telah disetujui.
- Periksa sinkronisasi fonem/bibir, jeda, ekspresi, identitas wajah, serta artefak.
- Narasi tanpa gerak bibir tidak dihitung sebagai tes lip-sync.
- Jangan menandai lulus hanya dari keberhasilan membuat audio atau video.

### Fase 5 — WhisperX subtitles
Ikuti `references/whisperx-subtitles.md`.
- Periksa instalasi WhisperX, runtime, dependency, model, dan perangkat komputasi.
- Jangan memasang dependency tanpa persetujuan.
- Uji dengan audio pendek yang disetujui.
- Periksa transkrip, timestamp, segmentasi, bahasa, dan ekspor subtitle (SRT/VTT).
- Catat apakah alignment/diarization benar-benar digunakan atau tidak; jangan mengklaim fitur yang tidak diuji.

### Fase 6 — Laporan dan keputusan status
1. Isi laporan bukti per skill.
2. Gunakan hanya status: `PENDING_TEST`, `BLOCKED`, `PASS_PENDING_APPROVAL`, `ACTIVE_APPROVED`.
3. `PASS_PENDING_APPROVAL` berarti tes teknis lulus tetapi menunggu persetujuan pengguna untuk perubahan status.
4. `ACTIVE_APPROVED` hanya boleh dicatat setelah pengguna menyetujui perubahan status dan dashboard benar-benar berhasil diperbarui.
5. Jika dashboard belum diperbarui, jangan mengklaim perubahan status sudah terjadi.
6. Laporkan blocker, tindakan yang memerlukan persetujuan, serta bukti yang belum ada.

## Format keluaran wajib
Berikan ringkasan:
- Status awal dan status akhir setiap skill.
- Tes yang dijalankan dan hasilnya.
- Bukti/file/log yang dihasilkan.
- Blocker yang belum terselesaikan.
- Tindakan berikutnya yang memerlukan persetujuan.
- Pernyataan eksplisit bahwa sistem lama tidak diubah, jika memang benar.

## Kriteria selesai
Recovery selesai hanya jika semua lima skill memiliki hasil audit dan laporan bukti yang lengkap. Ini tidak berarti semua skill otomatis Aktif. Setiap skill hanya dapat lulus berdasarkan kriteria penerimaan khususnya.
