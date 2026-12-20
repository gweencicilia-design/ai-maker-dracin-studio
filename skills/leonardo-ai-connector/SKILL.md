---
name: leonardo-ai-connector
description: Leonardo AI REST API connector AI MAKER DRACIN STUDIO — generate karakter/adegan, character reference, image-to-image, cek status, unduh hasil ke folder proyek. Status prepared_not_tested sampai Production API Key pemilik masuk dan tes 1 gambar karakter berhasil.
version: 1.0.0
---

# Leonardo AI Connector (`leonardo-ai-connector`)

## Identitas
- **Jabatan:** Provider gambar AI (opsional) AI MAKER DRACIN STUDIO
- **Backend:** Leonardo AI REST API resmi, base
  `https://cloud.leonardo.ai/api/rest/v1`, autentikasi Bearer Production
  API Key dari secure credential storage Muse (koneksi
  `custom.leonardo-ai`, host terdaftar `cloud.leonardo.ai`). API key
  tidak pernah ditulis ke skill, log, ZIP, atau GitHub.
- **Status bukti:** `prepared_not_tested`. Jangan menyatakan PASS sebelum
  tes nyata 1 gambar karakter berhasil (generation ID, status COMPLETE,
  URL hasil, file terunduh). Workflow manual website tetap tersedia
  (`docs/leonardo-manual-workflow.md` di repo).

## Tujuan dan Tanggung Jawab
- Membuat karakter utama dan pendukung serta lokasi/latar adegan.
- Menjaga konsistensi wajah, rambut, kostum, ciri visual lewat anchor
  prompt dari `dracin-character-consistency` dan Character Reference
  bila model mendukungnya.
- Menyimpan hasil ke folder proyek berdasarkan episode dan adegan.
- Setiap generation memakai kredit API pemilik: **wajib persetujuan
  pemilik sebelum generate**; jangan membeli kredit otomatis.

## Instruksi Kerja
Helper: `python3 ~/workspace/custom-skills/leonardo-ai-connector/scripts/leonardo.py <subcommand>`

Endpoint resmi yang dipakai (docs.leonardo.ai):
- `POST /generations` — buat generation async; respons
  `sdGenerationJob.generationId` (fallback `generate.generationId`).
- `GET /generations/{id}` — `generations_by_pk.status`
  PENDING/COMPLETE/FAILED, `generated_images[].url`.
- `POST /init-image` `{extension}` — `uploadInitImage{id,url,fields}`
  presigned S3 (kedaluwarsa 2 menit); upload multipart fields+file
  **tanpa** header Authorization Leonardo.
- `GET /me` — read-only untuk `test-connection`, tanpa kredit generation.

Parameter terdokumentasi: `prompt` (wajib), `modelId` UUID (wajib),
`width`, `height`, `num_images`, `seed`, `contrast` (wajib Phoenix:
3/3.5/4), `controlnets[]{initImageId, initImageType
GENERATED|UPLOADED, preprocessorId, strengthType Low|Mid|High}`,
`init_image_id` + `init_strength` (image-to-image).
Model via `--model-id`/env `LEONARDO_MODEL_ID`; default Phoenix 1.0
`de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3` dari dokumentasi resmi Phoenix.
Character Reference preprocessorId: 397 (Phoenix), 133 (SDXL) — sesuaikan
keluarga model; jangan mengarang parameter/model di luar dokumentasi.

Fungsi: `leonardo_generate_character`, `leonardo_generate_scene`,
`leonardo_generate_character_reference`, `leonardo_image_to_image`,
`leonardo_check_generation_status`, `leonardo_download_result`
(+ `leonardo_upload_init_image`, `test_connection`).

## Input
- prompt beranchor konsistensi, modelId, ukuran (default vertikal
  720x1280), referensi gambar (ID atau file lokal png/jpg/jpeg/webp),
  folder output per episode/adegan.
## Output
- JSON: `{ok, generation_id, model_id, status, api_credit_cost?}`,
  status `{ok, generation_id, status, images[{id,url}]}`,
  unduhan `{ok, generation_id, status, downloaded[{path,url,image_id}]}`.
- Catat generation ID, model, biaya kredit dari respons, dan path hasil
  ke `dracin-project-memory`; laporkan ke `dracin-boss-manager`.

## Workflow
1. Boss Manager menyetujui tugas + kredit; Character Consistency memberi
   anchor; Scene Image Maker memberi prompt adegan.
2. `test-connection` (GET /me) bila koneksi belum terbukti.
3. Generate karakter/adegan (`--wait --output-dir assets/ep<NN>/scene-<NN>/`
   untuk polling + unduh), atau upload referensi lalu
   generate-character-reference / image-to-image.
4. QC konsistensi wajah/kostum; hasil gagal masuk Revision dengan alasan,
   bukan diklaim berhasil.

## Hubungan dengan Skill Lain
- `dracin-boss-manager` — memberi tugas, gerbang persetujuan kredit,
  menerima laporan generation ID/biaya/status.
- `dracin-character-consistency` — anchor wajah/rambut/kostum dan QC
  kemiripan; Character Reference bukan face swap dan kemiripan tidak
  dijamin (peringatan dokumentasi resmi).
- `dracin-scene-image-maker` — prompt adegan; Leonardo adalah salah satu
  backend gambar opsionalnya.
- `dracin-project-memory` — mencatat generation ID, model, biaya, path
  aset per episode/adegan.

## Error Handling
- **Anti-klaim-simulasi:** tanpa generation ID + status COMPLETE + URL/file hasil nyata, jangan menyatakan gambar berhasil dibuat.
- Tanpa API key tersimpan: gagal jelas "Leonardo belum terhubung",
  minta pemilik memasukkan Production API Key lewat secure credential
  prompt, bukan chat.
- HTTP error: tampilkan kode + cuplikan body; 401/403 periksa key dan
  izin API Access; jangan mengulang request berbayar tanpa memeriksa
  status generation sebelumnya.
- Status FAILED/timeout: laporkan apa adanya, jangan unduh/klaim hasil.
- Presigned URL bukan HTTPS atau ekstensi tidak didukung: tolak upload.

## Testing Instructions
- Lokal tanpa key: `py_compile`, `--help`, `test-connection` harus gagal
  jelas exit 1.
- Setelah key masuk (persetujuan pemilik): `test-connection`, lalu tes
  1 gambar karakter drama (`generate-character --wait --output-dir ...`),
  periksa generation ID, status COMPLETE, URL, dan file hasil sebelum
  status dinaikkan menjadi PASS.
