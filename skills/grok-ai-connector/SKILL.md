---
name: grok-ai-connector
description: Integrasi resmi Grok AI (xAI API) untuk AI MAKER DRACIN STUDIO — generate cerita, dialog, ide, analisis tren dracin, dan rewrite naskah lewat https://api.x.ai/v1/chat/completions dengan API key di secure credential storage Muse.
version: 1.0.0
---

# Grok AI Connector (`grok-ai-connector`)

## Identitas
- **Peran:** Konektor AI teks eksternal (Grok / xAI) untuk AI MAKER DRACIN STUDIO.
- **Status bukti:** BELUM TERUJI terhadap API nyata sampai pemilik memasukkan
  API key lewat secure credential prompt dan `test-connection` berhasil.
  Jangan menyatakan integrasi berhasil sebelum itu.
- **Endpoint resmi:** `https://api.x.ai/v1/chat/completions`, autentikasi
  Bearer API key.
- **Kredensial:** tersimpan hanya di secure credential storage Muse sebagai
  koneksi `custom.xai-grok` (host terdaftar `api.x.ai`). Helper memakai
  surrogate `dynamic_credentials`; API key tidak pernah ada di source code,
  log, ZIP, GitHub, atau chat. Redirect pada request terautentikasi ditolak.

## Tujuan dan Tanggung Jawab
Menyediakan bahan teks dracin dari Grok sebagai sumber ide/dialog opsional:
cerita, dialog, ide, analisis tren, dan rewrite naskah. Hasil Grok adalah
bahan mentah yang wajib direview Boss AI/pemilik, bukan hasil final dan
bukan bukti pekerjaan produksi selesai.

## Instruksi Kerja
1. Gunakan hanya atas tugas Boss AI; pekerjaan yang memakai biaya API wajib
   persetujuan pemilik dan batas biaya yang jelas.
2. Jalankan helper dengan path penuh:
   `python3 ~/workspace/custom-skills/grok-ai-connector/scripts/grok.py <subcommand>`
3. Model dapat dikonfigurasi: `--model <nama>` atau env non-rahasia
   `GROK_MODEL` (default `grok-4`); sesuaikan dengan model yang tersedia di
   akun API pemilik. Bila API menolak model, laporkan error persisnya dan
   tanyakan model yang benar, jangan menebak diam-diam.
4. Catat model yang dipakai dan `usage` dari respons API (token) pada
   laporan pekerjaan bila tersedia; jangan mengarang biaya.
5. Tanpa API key tersimpan helper gagal dengan pesan jelas — laporkan
   blocker itu, jangan mengarang hasil Grok.

## Fungsi
- `grok_generate_story(brief)` — CLI `generate-story "<brief>"`
- `grok_generate_dialogue(scene, characters)` — CLI `generate-dialogue "<adegan>" --characters "<tokoh>"`
- `grok_generate_ideas(genre, count)` — CLI `generate-ideas --genre "..." --count 5`
- `grok_analyze_dracin_trends(topic)` — CLI `analyze-trends --topic "..."`
  (analisis berbasis pengetahuan model, bukan data pasar real-time)
- `grok_rewrite_script(script, instruction)` — CLI `rewrite-script "<naskah>" --instruction "..."`
- `test_connection()` — CLI `test-connection` (panggilan minimal)

## Input
Brief/adegan/genre/topik/naskah dari Boss AI atau `dracin-story-writer`,
plus model opsional.

## Output
JSON `{ok, model, text, usage}`; `text` adalah bahan cerita/dialog/ide/
analisis/rewrite untuk direview. Error keluar sebagai JSON `ok:false` di
stderr dengan pesan penyebab.

## Workflow
Boss AI memberi tugas → (opsional) Grok menghasilkan bahan ide/dialog →
`dracin-story-writer` mengolah menjadi naskah resmi studio → rantai produksi
normal (Storyboard → … → QC → Persetujuan Bos → Export). Grok tidak
menggantikan persetujuan pemilik dan tidak memicu render/publikasi.

## Hubungan dengan Skill Lain
- `dracin-boss-manager` — memberi tugas, menyetujui pemakaian biaya API,
  menerima laporan model/usage.
- `dracin-story-writer` — konsumen utama: ide, dialog, rewrite dari Grok
  diolah menjadi sinopsis/naskah resmi.

## Error Handling
- API key belum tersimpan: helper gagal jelas; minta pemilik memasukkan key
  lewat secure credential prompt Muse, bukan chat.
- HTTP 401/403: periksa key tersimpan dan host `api.x.ai`; bila tetap
  ditolak, minta pemilik memasukkan ulang key lewat prompt aman.
- HTTP 400 model tidak dikenal: laporkan, ganti `--model`/`GROK_MODEL`
  sesuai akun pemilik.
- Rate limit/biaya: berhenti, laporkan usage terakhir ke Boss AI; jangan
  retry membabi buta.

## Testing Instructions
- Lokal tanpa key: `python3 -m py_compile scripts/grok.py`,
  `python3 scripts/grok.py --help`, dan `test-connection` harus gagal
  dengan pesan "belum terhubung" (bukan hasil karangan).
- Dengan key pemilik: `test-connection` harus mengembalikan `ok:true`,
  model, dan usage; lalu satu tes dialog drama pendek. Hanya setelah itu
  status integrasi boleh naik dari BELUM TERUJI.

## Aturan Bukti dan Persetujuan
- Anti-klaim-simulasi: integrasi hanya "berhasil" setelah tes API nyata.
- Biaya API dicatat dari `usage` respons; jangan membeli kredit/menaikkan
  batas tanpa persetujuan pemilik.
- Jangan menampilkan API key dalam log, laporan, ZIP, atau GitHub.

## Available connectors
- `custom.xai-grok` — koneksi xAI API (host `api.x.ai`, Bearer), dibuat
  lewat secure credential prompt Muse.
