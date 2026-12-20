# Grok Manual Workflow (tanpa API berbayar)

Status: **PARTIAL** — workflow + prompt package siap dan tervalidasi kering;
belum ada hasil nyata dari website Grok. API xAI opsional tetap menunggu
API key valid + persetujuan pemilik; jangan mengaktifkan API berbayar
otomatis dan jangan melakukan request berbayar tanpa persetujuan.

## Alur
1. Boss AI menyiapkan prompt package (konteks proyek, tokoh, permintaan
   spesifik, format output) — contoh: `examples/ceo-dingin/manual-workflows/grok-prompt-package.md`.
2. Pemilik membuka grok.com dengan akunnya, menempel prompt, generate.
3. Pemilik menyimpan hasil (teks) ke folder proyek, mis.
   `files/<proyek>/manual-results/grok-<tanggal>-<topik>.md`, beserta
   catatan tanggal + prompt yang dipakai.
4. Boss AI membaca hasil tersimpan, skill pemakai (story-writer) mereview;
   hasil adalah bahan mentah, bukan final.
5. Gerbang persetujuan: tidak ada publikasi/pemakaian final tanpa review
   Boss AI dan persetujuan pemilik bila menyangkut kredit/publikasi.
6. Catat di laporan produksi: sumber "Grok website manual", tanggal,
   file hasil. Jangan mengklaim hasil API.

## Aturan
- Jangan memasukkan API key/password ke prompt package atau repo.
- Bila website meminta pembayaran/upgrade: berhenti, laporkan ke pemilik.
