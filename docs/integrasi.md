# Integrasi

- **Google Flow / Veo — terbukti terbatas.** Render dilakukan melalui browser
  dengan akun pemilik (Veo 3.1 Lite, 9:16, 10 kredit/shot terverifikasi).
  `integrations/google_flow_veo.py` menyiapkan prompt package dan mencatat
  hasil/kredit; ia BUKAN klien API dan tidak mengarang endpoint.
- **FFmpeg — terbukti lokal.** `integrations/ffmpeg_adapter.py` menjalankan
  perintah ffmpeg nyata (normalisasi 720x1280, concat, subtitle, mixing).
- **AI Voice — terbukti lokal.** `integrations/ai_voice.py` adalah antarmuka
  TTS: backend disuntikkan pemanggil; tanpa backend ia gagal dengan jelas.
- **Leonardo AI — belum terhubung.** Stub di `integrations/` hanya
  mendokumentasikan syarat aktivasi: API resmi, akun pemilik, izin eksplisit.
  Jangan menambahkan API key ke repo.
- **Grok AI (xAI) — integrasi resmi disiapkan, BELUM TERUJI.** Skill
  `grok-ai-connector` (`skills/grok-ai-connector/scripts/grok.py`) memanggil
  endpoint resmi `https://api.x.ai/v1/chat/completions` (Bearer) dengan API
  key hanya di secure credential storage Muse (koneksi `custom.xai-grok`,
  host `api.x.ai`, surrogate dynamic_credentials, redirect ditolak). Fungsi:
  generate story/dialogue/ideas, analyze trends, rewrite script; model via
  `--model`/`GROK_MODEL` (default `grok-4`, sesuaikan akun pemilik). Status
  naik hanya setelah pemilik memasukkan key lewat secure credential prompt
  dan `test-connection` + tes dialog berhasil. Key tidak pernah masuk repo.

## Phase 5 (21 Des 2026)
- **AI Voice / dubbing dialog — terbukti.** TTS Muse menghasilkan dialog
  Indonesia 2 suara karakter dan dimix FFmpeg (lihat laporan Phase 5).
  Lip-sync belum terbukti.
- **Scene image — jalur tersedia, menunggu bukti.** Tidak ada konektor
  Leonardo/Grok khusus di Muse; alternatif resmi yang ada: Krea, FLUX,
  Runway (perlu akun/kredit pemilik) dan generator gambar bawaan Muse.
  Leonardo/Grok tetap stub sampai API resmi + API key dimasukkan pemilik
  lewat pengaturan rahasia yang aman (bukan chat, bukan repo) + izin biaya.
- **Publikasi Facebook — konektor tersedia, akun belum terhubung.**
  `facebook-cli me` mengembalikan {} (belum terhubung) pada 21 Des 2026.
  Pemilik perlu menghubungkan akun; publikasi tetap butuh persetujuan
  pemilik per video dan video final Approved.
- **Flow/Veo — terbukti terbatas** (10 kredit/shot); saldo saat Phase 5
  menunggu pengecekan Boss AI di browser.

## Free AI Providers (21 Des 2026)
| Provider | Status | Model | Batas gratis | Skill pemakai | Pembayaran |
|---|---|---|---|---|---|
| Google Gemini API | connected_tested_pass — test-connection PASS 21 Des 2026, respons "GEMINI OK", usage 11 token; default lama gemini-2.5-flash ditolak 404 "no longer available to new users" | `GEMINI_MODEL`, default `gemini-3.5-flash-lite` | Free tier bila tersedia di akun pemilik; angka pasti belum terverifikasi (unknown) | boss-manager, story-writer, script-breakdown, character-consistency, quality-control | Tidak diaktifkan otomatis |
| Groq API (bukan Grok) | connected_tested_pass — test-connection PASS 21 Des 2026, respons "GROQ OK", usage 25 token; llama-3.3-70b-versatile & llama-3.1-8b-instant tidak tersedia di akun (model akun: allam-2-7b, openai/gpt-oss-20b/120b, qwen/qwen3.8-27b, whisper-large-v3(-turbo)); header User-Agent wajib, tanpa itu Cloudflare 403 code 1010 | `GROQ_MODEL`, default `qwen/qwen3.8-27b` | Free tier bila tersedia di akun pemilik; angka pasti belum terverifikasi (unknown) | story-writer (brainstorming/dialog/cerita), boss-manager | Tidak diaktifkan otomatis |
| Grok xAI API | key_rejected_waiting_new_key — key ditolak "Incorrect API key"; manual workflow PARTIAL | `GROK_MODEL`, default `grok-4` | Tidak diketahui; API berbayar tidak diaktifkan | boss-manager, story-writer | Berbayar — hanya dengan persetujuan pemilik |
| Leonardo AI | manual_workflow_only — PARTIAL, belum ada gambar website | Website akun gratis pemilik | Kredit gratis akun pemilik; angka pasti unknown | scene-image-maker, character-consistency | Pembelian kredit tidak otomatis |
| Google Flow/Veo | Terbukti terbatas, 10 kredit/shot | Veo 3.1 Lite | Kredit harian akun pemilik | video-generator | Tidak membeli kredit tanpa persetujuan |

Semua API key hanya di secure credential storage Muse; tidak ada key di
source code, ZIP, GitHub, atau log. Workflow manual:
`docs/grok-manual-workflow.md`, `docs/leonardo-manual-workflow.md`.
