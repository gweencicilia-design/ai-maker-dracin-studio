"""Grok AI (xAI API) — integrasi resmi disiapkan, BELUM TERUJI.

Implementasi nyata ada di skill ``grok-ai-connector``
(``skills/grok-ai-connector/scripts/grok.py``): endpoint resmi
https://api.x.ai/v1/chat/completions dengan Bearer API key yang disimpan
hanya di secure credential storage Muse (koneksi ``custom.xai-grok``,
host ``api.x.ai``), memakai surrogate dynamic_credentials dan menolak
redirect. API key tidak pernah ada di repository ini.

Status jujur: API key yang dimasukkan pemilik DITOLAK xAI ("Incorrect
API key provided", 21 Des 2026); menunggu key baru lewat secure
credential prompt. API berbayar TIDAK diaktifkan otomatis dan tidak ada
request berbayar tanpa persetujuan pemilik. Jalur manual tanpa API:
docs/grok-manual-workflow.md. Modul ini hanya menunjuk ke helper tersebut; ia tidak
mengarang koneksi atau hasil.
"""
from __future__ import annotations

STATUS = "key_rejected_waiting_new_key"
ENDPOINT = "https://api.x.ai/v1/chat/completions"
SKILL = "grok-ai-connector"
HELPER = "skills/grok-ai-connector/scripts/grok.py"
FUNCTIONS = (
    "grok_generate_story",
    "grok_generate_dialogue",
    "grok_generate_ideas",
    "grok_analyze_dracin_trends",
    "grok_rewrite_script",
)


class NotConnectedError(RuntimeError):
    pass


def generate(*args, **kwargs):
    raise NotConnectedError(
        "Grok belum teruji: gunakan helper skill grok-ai-connector "
        f"({HELPER}) setelah pemilik memasukkan API key xAI lewat secure "
        "credential prompt Muse. Jangan mengarang hasil Grok."
    )
