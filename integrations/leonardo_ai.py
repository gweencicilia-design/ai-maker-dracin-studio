"""Leonardo AI — integrasi REST API resmi disiapkan, BELUM TERUJI.

Skill ``leonardo-ai-connector``
(``skills/leonardo-ai-connector/scripts/leonardo.py``) memanggil endpoint
resmi https://cloud.leonardo.ai/api/rest/v1 (POST /generations,
GET /generations/{id}, POST /init-image presigned, GET /me) dengan
Bearer Production API Key hanya di secure credential storage Muse
(koneksi custom.leonardo-ai, surrogate dynamic_credentials, redirect
ditolak). Model via LEONARDO_MODEL_ID, default Phoenix 1.0 UUID dari
dokumentasi resmi. Workflow manual website tetap tersedia
(docs/leonardo-manual-workflow.md).

Status naik hanya setelah pemilik memasukkan API key lewat secure
credential prompt dan tes 1 gambar karakter berhasil (generation ID,
status COMPLETE, URL hasil). Generation memakai kredit API pemilik:
wajib persetujuan pemilik, jangan membeli kredit otomatis. Jangan
menambahkan API key ke repo.
"""
from __future__ import annotations

STATUS = "prepared_not_tested"
MANUAL_WORKFLOW = "docs/leonardo-manual-workflow.md"
SKILL = "skills/leonardo-ai-connector"


class NotConnectedError(RuntimeError):
    pass


def generate(*args, **kwargs):
    raise NotConnectedError(
        "Leonardo API belum teruji (prepared_not_tested). Gunakan skill "
        f"{SKILL} setelah Production API Key pemilik masuk lewat secure "
        f"credential prompt, atau workflow manual website "
        f"({MANUAL_WORKFLOW}); jangan mengarang koneksi/hasil gambar."
    )
