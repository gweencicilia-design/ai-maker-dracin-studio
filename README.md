# AI MAKER DRACIN STUDIO

Perusahaan produksi **Chinese Short Drama (Dracin)** berbasis AI: satu **Bos AI (CEO)**
memimpin **11 karyawan virtual** (12 skill termasuk Boss AI) untuk memproduksi drama vertikal 9:16 dari ide cerita
hingga video final siap publikasi. Pemilik studio: **Kirana Gween**.

> Prinsip utama: **jangan mengarang status pekerjaan.** Semua status berasal dari hasil
> eksekusi aktual karyawan, lengkap dengan bukti. Rencana/prompt/tampilan bukan bukti selesai.

## Struktur Perusahaan (12 Skill)

| # | Skill | Jabatan |
|---|-------|---------|
| 1 | `dracin-boss-manager` | Boss AI (CEO) |
| 2 | `dracin-project-memory` | Project Memory Manager |
| 3 | `dracin-story-writer` | AI Scriptwriter |
| 4 | `dracin-script-breakdown` | AI Director |
| 5 | `dracin-character-consistency` | AI Character Designer |
| 6 | `dracin-scene-image-maker` | AI Scene Image Maker |
| 7 | `dracin-video-generator` | AI Video Generator |
| 8 | `dracin-voice-dubbing` | AI Voice & Dubbing |
| 9 | `dracin-subtitle-maker` | AI Subtitle Maker |
| 10 | `dracin-video-editor` | AI Video Editor |
| 11 | `dracin-quality-control` | AI Quality Control |
| 12 | `dracin-publishing-manager` | AI Publishing Manager |

## Workflow Produksi

```
Ide cerita → Naskah → Storyboard → Karakter → Gambar → Video → Dubbing
→ Subtitle → Editing → Quality Control → Persetujuan Bos → Export
```

Setiap pekerjaan berstatus persis salah satu dari:
`Waiting → Working → Review → Revision → Approved → Completed`
(ditegakkan oleh mesin workflow di `workflow/`, termasuk dependensi antar-karyawan,
bukti wajib untuk Review/Approved/Completed, alasan wajib untuk Revision,
larangan menyetujui pekerjaan sendiri, dan gerbang persetujuan pemilik
sebelum render memakai kredit atau publikasi).

## Status Integrasi (jujur, per 21 Desember 2026)

| Integrasi | Status | Keterangan |
|-----------|--------|------------|
| Google Flow / Veo | **Terbukti terbatas** | Render nyata berhasil (Veo 3.1 Lite, 720×1280, 8 detik, 10 kredit/shot) melalui browser dengan akun pemilik. Tidak ada API publik yang dipakai; adapter di repo ini adalah panduan + prompt package, bukan API palsu. |
| FFmpeg | **Terbukti lokal** | Assembly, subtitle terbakar, mixing audio, ekspor 9:16 berjalan lokal. |
| AI Voice (TTS) | **Terbukti lokal** | Narasi bahasa Indonesia dihasilkan dan dimix ke video; antarmuka di `integrations/ai_voice.py`. |
| Leonardo AI | **Belum terhubung** | Stub terdokumentasi. Butuh API resmi + izin pemilik sebelum diaktifkan. |
| Grok | **Belum terhubung** | Stub terdokumentasi. Butuh API resmi + izin pemilik sebelum diaktifkan. |

Tidak ada API key/token/password di repository ini, dan tidak boleh ditambahkan.

## Instalasi

```bash
git clone <url-repository>   # setelah pemilik mempublikasikan repo ini
cd ai-maker-dracin-studio
python3 tests/run_tests.py   # verifikasi struktur, skill, workflow, integrasi
```

Kebutuhan: Python 3.10+ dan FFmpeg (untuk editing). Tidak ada dependensi pip wajib.

## Penggunaan

```python
from workflow.engine import StudioWorkflow, Status, Task

studio = StudioWorkflow()
script = studio.add(Task(id="naskah-ep1", title="Naskah ep.1",
                         owner="dracin-story-writer"))
studio.transition(script.id, Status.WORKING, actor="dracin-story-writer")
studio.transition(script.id, Status.REVIEW, actor="dracin-story-writer",
                  evidence=["files/naskah-ep1.md"])
studio.transition(script.id, Status.APPROVED, actor="boss_ai",
                  evidence=["QC naskah PASS"])
print(studio.report())
```

Detail: `docs/instalasi.md`, `docs/penggunaan.md`, `docs/workflow.md`,
`docs/integrasi.md`, `docs/pengujian.md`. Contoh proyek: `examples/ceo-dingin/`.

## Pengujian

```bash
python3 tests/run_tests.py
python3 -m unittest discover -s tests -v
```

## Legacy Skills

Skill Muse generasi pertama studio (Hua Mei, lip-sync, FFmpeg assembly,
pipeline recovery, dan lainnya) tersimpan di `legacy-skills/` beserta status
bukti jujurnya (TESTED-PASS/PARTIAL) dan pemetaan ke karyawan AI Maker.
Lihat `legacy-skills/README.md`.

## Lisensi

MIT — lihat `LICENSE`.
