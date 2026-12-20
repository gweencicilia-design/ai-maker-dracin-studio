# Leonardo Manual Workflow (akun gratis, tanpa API)

Status: **PARTIAL** — workflow + prompt package siap dan tervalidasi kering;
belum ada gambar nyata dari website Leonardo. API Leonardo opsional tetap
menunggu API resmi + izin biaya pemilik; jangan membeli kredit otomatis.

## Alur
1. Boss AI/Character Designer menyiapkan prompt package gambar dengan
   anchor konsistensi identik (wajah, rambut, pakaian, identitas tokoh) —
   contoh: `examples/ceo-dingin/manual-workflows/leonardo-prompt-package.md`.
2. Pemilik membuka leonardo.ai dengan akun gratisnya, menempel prompt,
   memilih rasio vertikal 9:16 bila tersedia, generate.
3. Simpan hasil ke folder aset proyek Muse:
   `files/<proyek>/assets/leonardo/shot-<NN>-<tokoh>-v<N>.png`
   (contoh `shot-01-lin-xiaoyu-v1.png`), catat prompt + tanggal di
   `assets/leonardo/README.md` proyek.
4. QC konsistensi oleh `dracin-character-consistency` +
   `dracin-quality-control`: wajah/pakaian sama antar-shot, tanpa teks/
   watermark terbaca, rasio 9:16. Gagal QC → Revision dengan alasan.
5. Gerbang persetujuan: gambar hanya dipakai produksi setelah Approved;
   tidak ada pembelian kredit tanpa persetujuan pemilik.

## Aturan
- Jangan memasukkan API key/password ke prompt package atau repo.
- Bila kredit gratis habis/website meminta pembayaran: berhenti, laporkan.
