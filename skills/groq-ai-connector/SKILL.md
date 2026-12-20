---
name: groq-ai-connector
description: Groq API (BUKAN Grok) provider alternatif AI MAKER DRACIN STUDIO — brainstorming ide, dialog, dan pengembangan cerita via endpoint OpenAI-compatible api.groq.com; API key hanya di secure credential storage Muse.
version: 1.0.0
---

# Groq AI Connector (`groq-ai-connector`)

## Identitas
- **Jabatan:** Provider AI alternatif (teks)
- **Perusahaan:** AI MAKER DRACIN STUDIO
- **Backend nyata:** Groq API, endpoint OpenAI-compatible resmi `https://api.groq.com/openai/v1/chat/completions` (Bearer), via helper `scripts/groq.py`
- **Status bukti:** connected_tested_pass — `test-connection` PASS 21 Des 2026, model `qwen/qwen3.8-27b`, respons "GROQ OK", usage 25 token. Model llama-3.3-70b-versatile & llama-3.1-8b-instant tidak tersedia di akun pemilik; model akun antara lain allam-2-7b, openai/gpt-oss-20b, openai/gpt-oss-120b, qwen/qwen3.8-27b, whisper-large-v3(-turbo). Header User-Agent `ai-maker-dracin-studio/1.0` wajib (tanpa itu Cloudflare 403 code 1010).
- **Peringatan nama:** Groq BUKAN Grok. Grok adalah model xAI (`grok-ai-connector`, api.x.ai). Jangan pernah mengklaim hasil Groq sebagai Grok.

## Tujuan dan Tanggung Jawab
Brainstorming ide, penulisan dialog, dan pengembangan cerita dracin memakai model free tier Groq yang tersedia di akun pemilik, sebagai alternatif/cadangan provider utama.

## Instruksi Kerja
- API key hanya di secure credential storage Muse; jangan pernah meminta/menulis/mencetak key di chat, log, source code, ZIP, atau GitHub.
- Model via `--model` atau env non-rahasia `GROQ_MODEL` (default `qwen/qwen3.8-27b`, sesuaikan akun pemilik).
- Jangan memakai API tanpa persetujuan pemilik; catat model + usage dari respons.
- Anti-klaim-simulasi: jangan menyatakan koneksi berhasil sebelum tes API nyata lolos; tanpa key helper gagal dengan pesan jelas.

## Input
Genre/jumlah ide, adegan + tokoh, atau ide cerita, sesuai subcommand.

## Output
JSON `{ok, model, text, usage}` dari helper.

## Workflow
Kebutuhan brainstorming/dialog/cerita → Boss AI memilih fungsi Groq → helper memanggil chat completions → hasil direview `dracin-story-writer`/Boss AI → status mengikuti workflow Waiting–Completed.

## Hubungan dengan Skill Lain
- `dracin-story-writer` — ide, dialog, pengembangan cerita
- `dracin-boss-manager` — sumber bahan mentah opsional untuk direview
- `grok-ai-connector` — provider berbeda (xAI); jangan dicampur/diklaim sama

## Error Handling
- Tanpa key: gagal jelas "Groq belum terhubung", status pekerjaan tetap Waiting, catat blocker.
- HTTP error dari API: laporkan kode + pesan API apa adanya, jangan mengarang hasil.
- Kuota free tier habis: berhenti, laporkan ke Boss AI/pemilik; jangan membeli/mengaktifkan billing tanpa persetujuan.

## Testing Instructions
1. `python3 scripts/groq.py --help` — 4 subcommand tampil.
2. Tanpa key: `test-connection` harus gagal jelas exit 1.
3. Setelah key masuk via secure prompt: `test-connection` harus membalas GROQ OK + usage; baru status boleh naik.
