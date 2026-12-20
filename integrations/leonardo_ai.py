"""Leonardo AI — BELUM TERHUBUNG (stub terdokumentasi).

Tidak ada koneksi, endpoint, atau API key di modul ini, dan tidak boleh
ditambahkan ke repository. Aktivasi mensyaratkan: (1) API resmi Leonardo AI,
(2) akun milik pemilik studio, (3) izin eksplisit pemilik termasuk batas
biaya, (4) kredensial disimpan di penyimpanan aman di luar repo,
(5) uji nyata sebelum status integrasi dinaikkan dari "belum terhubung".
"""
from __future__ import annotations

STATUS = "not_connected"

class NotConnectedError(RuntimeError):
    pass

def generate(*args, **kwargs):
    raise NotConnectedError(
        "Leonardo AI belum terhubung. Butuh API resmi + akun dan izin eksplisit "
        "pemilik; lihat docs/integrasi.md. Jangan mengarang koneksi."
    )
