# Integrasi

- **Google Flow / Veo — terbukti terbatas.** Render dilakukan melalui browser
  dengan akun pemilik (Veo 3.1 Lite, 9:16, 10 kredit/shot terverifikasi).
  `integrations/google_flow_veo.py` menyiapkan prompt package dan mencatat
  hasil/kredit; ia BUKAN klien API dan tidak mengarang endpoint.
- **FFmpeg — terbukti lokal.** `integrations/ffmpeg_adapter.py` menjalankan
  perintah ffmpeg nyata (normalisasi 720x1280, concat, subtitle, mixing).
- **AI Voice — terbukti lokal.** `integrations/ai_voice.py` adalah antarmuka
  TTS: backend disuntikkan pemanggil; tanpa backend ia gagal dengan jelas.
- **Leonardo AI / Grok — belum terhubung.** Stub di `integrations/` hanya
  mendokumentasikan syarat aktivasi: API resmi, akun pemilik, izin eksplisit.
  Jangan menambahkan API key ke repo.
