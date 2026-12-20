---
name: gemini-ai-connector
description: Google Gemini API provider utama AI MAKER DRACIN STUDIO — naskah dracin berseri, analisis gambar referensi, storyboard, konsistensi karakter, prompt adegan, review episode, rencana Boss, dan QC via Gemini generateContent resmi; API key hanya di secure credential storage Muse.
version: 1.1.0
---

# Gemini AI Connector (`gemini-ai-connector`)

## Identitas
- **Jabatan:** Provider AI utama (teks/analisis)
- **Perusahaan:** AI MAKER DRACIN STUDIO
- **Backend nyata:** Google Gemini API, endpoint resmi `POST https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent`, header `x-goog-api-key`, via helper `scripts/gemini.py`
- **Status bukti:** connected_tested_pass — `test-connection` PASS 21 Des 2026, model `gemini-3.5-flash-lite`, respons "GEMINI OK", usage 11 token. Default lama gemini-2.5-flash ditolak 404 tidak tersedia untuk pengguna baru. Fungsi v1.1.0 teruji nyata 21 Des 2026: gemini_generate_dracin_script PASS (561 token), gemini_analyze_reference_image multimodal PASS (1.538 token, gambar gala CEO Dingin).

## Tujuan dan Tanggung Jawab
Menyediakan kemampuan teks/analisis Gemini (free tier bila tersedia di akun pemilik) untuk Boss Manager, Story Writer, Script Breakdown, Character Consistency, dan Quality Control. Hasil Gemini selalu bahan mentah untuk direview Boss AI/pemilik.

## Instruksi Kerja
- API key hanya di secure credential storage Muse; jangan pernah meminta/menulis/mencetak key di chat, log, source code, ZIP, atau GitHub.
- Model via `--model` atau env non-rahasia `GEMINI_MODEL` (default `gemini-3.5-flash-lite`, sesuaikan akun pemilik).
- Jangan memakai API tanpa persetujuan pemilik; catat model + usage dari respons.
- Anti-klaim-simulasi: jangan menyatakan koneksi berhasil sebelum tes API nyata lolos; tanpa key helper gagal dengan pesan jelas.

## Input
Brief/perintah pemilik, naskah, daftar prompt, atau bahan QC, sesuai subcommand.

## Output
JSON `{ok, model, text, usage}` dari helper.

## Workflow
Perintah pemilik → Boss AI memilih fungsi Gemini → helper memanggil generateContent → hasil direview skill pemakai → status pekerjaan mengikuti workflow Waiting–Completed.

## Fungsi
- `gemini_generate_dracin_script` (`generate-dracin-script`) — naskah drama pendek berseri
- `gemini_analyze_reference_image` (`analyze-reference-image`) — analisis gambar referensi multimodal (inlineData base64)
- `gemini_create_storyboard` (`create-storyboard`) — storyboard per adegan/shot
- `gemini_analyze_character_consistency` (`analyze-character-consistency`) — konsistensi tokoh + kesinambungan antar-episode
- `gemini_generate_scene_prompts` (`generate-scene-prompts`) — prompt gambar/video per adegan, anchor identik
- `gemini_review_episode_script` (`review-episode-script`) — review naskah episode + kesinambungan
- Fungsi lama tetap ada: `boss-plan`, `generate-story`, `script-breakdown`, `character-consistency`, `quality-control`, `test-connection`

## Hubungan dengan Skill Lain
- `dracin-story-writer` — naskah berseri (`generate-dracin-script`)
- `dracin-script-breakdown` — storyboard/pecah shot (`create-storyboard`)
- `dracin-character-consistency` — analisis referensi + konsistensi (`analyze-reference-image`, `analyze-character-consistency`)
- `dracin-scene-image-maker` — prompt adegan + analisis referensi (`generate-scene-prompts`)
- `dracin-quality-control` — review episode/QC (`review-episode-script`)
- `dracin-boss-manager` — rencana pembagian tugas (`boss-plan`)

## Error Handling
- Tanpa key: gagal jelas "Gemini belum terhubung", status pekerjaan tetap Waiting, catat blocker.
- HTTP error dari API: laporkan kode + pesan API apa adanya, jangan mengarang hasil.
- Kuota free tier habis: berhenti, laporkan ke Boss AI/pemilik; jangan membeli/mengaktifkan billing tanpa persetujuan.

## Testing Instructions
1. `python3 scripts/gemini.py --help` — 12 subcommand tampil.
2. Tanpa key: `test-connection` harus gagal jelas exit 1.
3. Setelah key masuk via secure prompt: `test-connection` harus membalas GEMINI OK + usage; baru status boleh naik.
4. Tes fungsi nyata tercatat di laporan tes Gemini 2026-12-21 (script + analisis gambar PASS).
