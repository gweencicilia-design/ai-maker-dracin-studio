# Laporan Tes 12 Skill — AI MAKER DRACIN STUDIO (Tahap 2)

Tanggal: 21 Desember 2026. Pengujian memakai data proyek asli **CEO DINGIN
JATUH CINTA KEPADA GADIS MISKIN** (paket praproduksi 23 shot) dan preview
**Ujian Satu Tahun** (5 shot bersuara), dijalankan sebagai tes yang bisa
diulang di `tests/test_skill_simulations.py` (16 tes simulasi + konsistensi),
di atas 16 tes lama. Total: **6/6 kelompok, 32 tes PASS**.

Aturan status: PASS hanya untuk skill yang fungsi intinya benar-benar
terbukti dalam pengujian ini. Skill yang fungsi intinya membutuhkan layanan
eksternal yang belum terhubung/tidak tersedia saat tes dilaporkan **PARTIAL**
beserta alasannya — tidak dinaikkan menjadi PASS.

## Hasil per skill

| # | Skill | Status | Bukti pengujian |
|---|---|---|---|
| 1 | dracin-boss-manager | **PASS** | Rantai produksi 12 tahap dijalankan di mesin workflow: dependensi, bukti wajib, gerbang kredit menolak render tanpa persetujuan pemilik, Boss ditolak menyetujui tugas finalnya sendiri (QC yang menyetujui), publikasi terkunci tanpa izin pemilik. 10 Completed, 2 Waiting sesuai rancangan. |
| 2 | dracin-project-memory | **PASS** | State workflow disimpan dan dimuat ulang (JSON): status Review/Waiting dan bukti persis sama, tidak ada status karangan. |
| 3 | dracin-story-writer | **PASS** | Paket CEO Dingin terverifikasi: genre Romance/CEO/Revenge, 180 detik, struktur 3 babak tertulis, hook dialog Beichen di shot 1. |
| 4 | dracin-script-breakdown | **PASS** | Shot-list asli: 23 shot, total tepat 180 detik, timecode kontigu tanpa celah/tumpang tindih, semua shot punya angle kamera. |
| 5 | dracin-character-consistency | **PASS** | Anchor konsistensi identik byte-per-byte di 23/23 prompt asli, memuat 9:16 dan larangan watermark. (Konsistensi wajah hasil render lintas shot tetap urusan QC render, bukan klaim skill ini.) |
| 6 | dracin-scene-image-maker | **PARTIAL** | Prompt package keyframe 23 shot tersusun dari storyboard asli dan berstatus Waiting apa adanya; backend gambar (Leonardo) menolak dengan jelas karena belum terhubung. Belum ada gambar yang benar-benar tergenerate. |
| 7 | dracin-video-generator | **PARTIAL** | Rencana batch terverifikasi: 23 shot × 10 kredit = 230 kredit, batch 5/5/5/5/3 per hari kredit gratis, semua Waiting 0 kredit terpakai. Render Flow pernah terbukti terbatas (5 shot Ujian Satu Tahun), tetapi kredit saat tes 0 dan 23 shot CEO Dingin belum dirender. |
| 8 | dracin-voice-dubbing | **PARTIAL** | Rencana casting terbaca dari naskah asli (Beichen, Xiaoyu, Nyonya Lu, Bai Xue + casting suara tertulis); antarmuka TTS gagal jelas tanpa backend dan jalan dengan backend suntikan. Dubbing dialog per tokoh + lip-sync nyata belum terbukti (narasi voice-over pernah terbukti terpisah). |
| 9 | dracin-subtitle-maker | **PASS** | SRT asli: 23 cue berurutan, mulai 00:00, berakhir tepat 03:00, tanpa tumpang tindih, semua cue berisi teks. |
| 10 | dracin-video-editor | **PASS** | FFmpeg nyata: dua klip dinormalisasi 720×1280 lalu digabung; ffprobe membuktikan resolusi, audio, dan durasi gabungan. |
| 11 | dracin-quality-control | **PASS** | ffprobe pada preview asli Ujian Satu Tahun: 720×1280, audio ada, ±40 detik; QC kelengkapan mendeteksi 18 dari 23 shot belum ter-render (termasuk shot 3). |
| 12 | dracin-publishing-manager | **PARTIAL** | Paket publikasi tersusun berstatus Waiting, aturan organik tertulis, gerbang persetujuan terbukti menolak Working tanpa izin pemilik. Belum ada publikasi yang benar-benar dilakukan. |

**Ringkasan: 8 PASS, 4 PARTIAL, 0 FAIL.**

## Error/konflik yang ditemukan dan diperbaiki

1. **Status "Blocked" tidak ada di workflow** — ke-12 SKILL.md menyuruh
   "tandai pekerjaan Blocked", padahal mesin workflow hanya mengenal enam
   status. Diperbaiki: status tetap Waiting, blocker dicatat.
2. **Boss menerima tugas dari dirinya sendiri** — instruksi Boss Manager
   hasil templat berbunyi "Terima tugas hanya dari Boss AI". Diperbaiki:
   perintah diterima dari pemilik studio; baris atasan langsung diluruskan.
3. **Hubungan antar-skill tidak dua arah** — Scene Image Maker menunjuk
   Video Generator tanpa dibalas; Publishing Manager menunjuk QC tanpa
   dibalas. Keduanya dilengkapi; input Video Generator kini menyebut
   keyframe/prompt package dari Scene Image Maker.
4. **Registry agen hanya 8, skill 12** — `workflow/agents.json` warisan
   blueprint belum memuat Project Memory, Scene Image Maker, Subtitle Maker,
   dan Publishing Manager. Dilengkapi menjadi 12 agen dengan field `skill`
   dan status bukti jujur per agen.
5. **Pipeline episode hanya 8 tahap** — `create_episode_pipeline` belum
   selaras 12 skill. Diperluas menjadi 12 tahap (memory, script, director,
   character, image, video, voice, subtitle, editor, qc, boss_final,
   publishing) dengan dependensi dan gerbang yang benar.
6. **Gerbang pemilik salah tempat** — tahap persetujuan akhir Boss ikut
   terkunci gerbang pemilik sehingga tidak bisa dimulai; gerbang yang benar
   adalah di render (kredit) dan publikasi. Diperbaiki.
7. **Hitungan karyawan tidak konsisten** — README/Identitas skill menyebut
   "12 karyawan virtual" padahal 12 skill termasuk Boss. Diluruskan menjadi
   Boss AI + 11 karyawan virtual.

Temuan data (bukan error skill, dicatat untuk QC produksi): pada shot-list
CEO Dingin shot 2, kolom narasi berisi baris dialog Bai Xue sehingga di
naskah dubbing baris itu terbaca sebagai narator. Perlu diluruskan sebelum
dubbing/render batch pertama.

## Cara menjalankan ulang

```bash
python3 tests/run_tests.py
python3 -m unittest discover -s tests -v
```

Tes simulasi memakai data proyek asli bila tersedia di workspace pemilik dan
fixture setara bila tidak (misalnya dari hasil ekstrak ZIP), sehingga tetap
bisa dijalankan ulang di mana pun.
