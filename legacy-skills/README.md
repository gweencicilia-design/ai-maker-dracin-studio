# Legacy Skills — Skill Muse Generasi Pertama

Skill-skill ini adalah paket skill Muse asli milik studio (sebelum 12 skill
`dracin-*` di folder `skills/`). Pada 2026-12-21 pemilik memerintahkan skill
ini diinstal ke Muse (`~/workspace/custom-skills/`) dan disimpan di AI Maker.
Folder ini adalah salinan persis yang terinstal.

Status bukti berdasarkan laporan pengujian 2026-12-21
(`laporan-koreksi-pending-test-2026-12-21.md` dan
`laporan-perbaikan-3-skill-fail-2026-12-21.md`). Status PARTIAL berarti
validator/gerbang persetujuan terbukti, tetapi backend nyatanya belum teruji
end-to-end — jangan diklaim aktif penuh.

| Skill | Versi terinstal | Status bukti | Karyawan AI Maker |
|---|---|---|---|
| `dracin-pipeline-recovery` | v1.0.0 | TESTED-PASS | Boss AI / QC |
| `model-license-registry` | v1.0.1 (perbaikan) | TESTED-PASS | Boss AI (lisensi model) |
| `comfyui-connect-preflight` | v1.0.1 (perbaikan) | PARTIAL — belum tes endpoint ComfyUI nyata | Character Designer / Video Generator |
| `dracin_image_generation` (Hua Mei) | v1.0.1 (perbaikan) | PARTIAL — butuh ComfyUI/SDXL/GPU untuk generate nyata | Character Designer |
| `dracin-lip-sync` | v1 | PARTIAL — render MuseTalk nyata belum terbukti | Voice & Dubbing |
| `ffmpeg-vertical-assembly` | v1 | PARTIAL — pipeline terbukti; `scripts/check_ffmpeg.py` punya SyntaxError kemasan yang diketahui | Video Editor |
| `muse-video-2-creator` | v1 | PARTIAL — butuh akses Muse Video 2 | Video Generator |

Catatan versi: unggahan v1 lama `comfyui-connect-preflight` dan Hua Mei
adalah versi FAIL (template JSON tidak valid / SyntaxError validator);
yang diinstal adalah v1.0.1 hasil perbaikan yang lulus retest 30/30.

## Arsip (tidak diinstal)

`_archive-pending-pack/` — `dracin_pending_skills_recovery_pack_v2`
(BLOCKED-PENDING): berisi prosedur QC validasi tanpa script, artefak backend
yang dinilai tidak tersedia, dan menduplikasi skill yang lebih baru
(comfyui preflight, Hua Mei, lip-sync). Disimpan sebagai arsip saja, bukan
skill aktif.
