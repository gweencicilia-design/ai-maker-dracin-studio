---
name: comfyui-connection-preflight
description: Melakukan preflight koneksi ComfyUI dari runtime Muse secara aman dan read-only.
---

# ComfyUI — Runtime Connection Preflight

## Tujuan
Memastikan Muse benar-benar dapat menjangkau ComfyUI dan membaca endpoint diagnostik tanpa mengubah server atau workflow.

## Keamanan
- Mode read-only saja.
- Jangan menebak host, port, token, atau URL.
- Jangan meminta pengguna menempelkan API key, password, cookie, atau token privat.
- Jangan membuka port publik, membuat tunnel, mengubah firewall, atau mengubah konfigurasi tanpa persetujuan.
- `localhost` dari runtime Muse menunjuk ke lingkungan Muse itu sendiri, bukan otomatis PC pengguna.

## Prosedur
1. Ambil URL backend hanya dari konfigurasi koneksi yang telah disetujui dan dapat dibaca.
2. Tampilkan host/port secara aman; redaksi kredensial bila ada.
3. Uji keterjangkauan dari runtime Muse.
4. Lakukan GET read-only ke `/system_stats` dan `/object_info` hanya jika endpoint dan aksesnya memang tersedia.
5. Catat HTTP status, waktu respons, dan ringkasan struktur respons. Jangan menyalin rahasia.
6. Jika gagal, kategorikan: `NO_CONFIG`, `DNS_ERROR`, `CONNECTION_REFUSED`, `TIMEOUT`, `HTTP_ERROR`, `AUTH_REQUIRED`, atau `INVALID_RESPONSE`.
7. Jangan mengubah URL atau konfigurasi. Berikan langkah koreksi yang memerlukan persetujuan jika dibutuhkan.

## Kriteria PASS
- Koneksi berhasil dari runtime Muse yang sebenarnya.
- Kedua endpoint memberi respons valid.
- Bukti menyertakan waktu uji, host yang sudah disamarkan bila perlu, HTTP status, dan ringkasan.
- Tidak ada perubahan konfigurasi.

Jika hanya ada URL konfigurasi tanpa respons nyata, status tetap `BLOCKED`.
