"""Leonardo AI — API BELUM TERHUBUNG; workflow manual website tersedia.

Tidak ada koneksi API, endpoint, atau API key di modul ini. Jalur yang
sah saat ini adalah workflow manual akun gratis lewat website Leonardo
(lihat ``docs/leonardo-manual-workflow.md``): prompt package konsisten
wajah/pakaian dibuat studio, pemilik generate di website, hasil gambar
disimpan ke folder aset proyek dan di-QC konsistensinya. Jangan
melakukan pembelian kredit otomatis.

Aktivasi API mensyaratkan: (1) API resmi Leonardo AI, (2) akun pemilik,
(3) izin eksplisit termasuk batas biaya, (4) kredensial di penyimpanan
aman di luar repo, (5) uji nyata sebelum status dinaikkan.
"""
from __future__ import annotations

STATUS = "manual_workflow_only"
MANUAL_WORKFLOW = "docs/leonardo-manual-workflow.md"


class NotConnectedError(RuntimeError):
    pass


def generate(*args, **kwargs):
    raise NotConnectedError(
        "Leonardo API belum terhubung. Gunakan workflow manual website "
        f"({MANUAL_WORKFLOW}); jangan mengarang koneksi atau hasil gambar."
    )
