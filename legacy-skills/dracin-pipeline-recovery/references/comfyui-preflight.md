# ComfyUI connection preflight

## Gejala dari dashboard
`comfyui-connect-preflight` masih Pending-test karena belum ada endpoint ComfyUI eksternal yang terhubung.

## Langkah diagnosis
1. Tanyakan lokasi ComfyUI: PC lokal, server pribadi, atau layanan cloud.
2. Pastikan ComfyUI sedang berjalan pada host yang dapat dijangkau dari lingkungan Muse. `localhost` pada iPhone/Muse/cloud bukan otomatis PC pengguna.
3. Catat URL dasar endpoint yang memang dikonfigurasi pengguna. Jangan menebak URL, port, route, atau API.
4. Periksa dokumentasi dan versi ComfyUI yang digunakan untuk menentukan endpoint health/status yang valid.
5. Lakukan tes jaringan read-only dan catat waktu, kode respons, serta pesan error yang tidak sensitif.
6. Jangan mencetak header Authorization, token, cookie, atau secret dalam log.
7. Jika ComfyUI hanya berjalan di PC pengguna, jelaskan bahwa Muse cloud tidak otomatis dapat mengakses `localhost` PC. Minta pengguna memilih solusi jaringan/tunnel yang aman; jangan membuka port publik atau menonaktifkan firewall tanpa persetujuan.

## Hasil diagnosis
- `NOT_CONFIGURED`: URL/endpoint belum disediakan.
- `UNREACHABLE`: endpoint ada tetapi tidak dapat dijangkau.
- `AUTH_REQUIRED`: endpoint meminta autentikasi.
- `HEALTHY`: tes health yang valid berhasil.
- `UNKNOWN`: versi/API tidak dapat diverifikasi.

## Kriteria lulus
Endpoint dapat dijangkau dari lingkungan eksekusi Muse, health/status tervalidasi, autentikasi aman, dan satu job uji non-destruktif dapat dikirim serta statusnya dibaca kembali. Jangan menyimpan kredensial dalam manifest.
