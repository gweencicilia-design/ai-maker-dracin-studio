"""Groq API — provider alternatif, TERHUBUNG DAN TERUJI PASS.

PENTING: Groq BUKAN Grok (xAI). Implementasi nyata ada di skill
``groq-ai-connector`` (``skills/groq-ai-connector/scripts/groq.py``):
endpoint OpenAI-compatible resmi api.groq.com, Bearer API key hanya di
secure credential storage Muse (koneksi ``custom.groq``), surrogate
dynamic_credentials, redirect ditolak. API key tidak pernah ada di
repository ini.

Status jujur: connected_tested_pass. Bukti 21 Des 2026:
``test-connection`` PASS dengan model ``qwen/qwen3.8-27b`` (respons
"GROQ OK", usage 25 token). Model llama-3.3-70b-versatile &
llama-3.1-8b-instant tidak tersedia di akun pemilik, jadi default
``GROQ_MODEL`` kini ``qwen/qwen3.8-27b``. Helper wajib mengirim header
User-Agent ``ai-maker-dracin-studio/1.0`` (tanpa itu Cloudflare
menolak 403 code 1010). API key hanya di secure credential storage.
"""
from __future__ import annotations

STATUS = "connected_tested_pass"
DEFAULT_MODEL = "qwen/qwen3.8-27b"
ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
SKILL = "groq-ai-connector"
HELPER = "skills/groq-ai-connector/scripts/groq.py"
FUNCTIONS = (
    "groq_brainstorm_ideas",
    "groq_generate_dialogue",
    "groq_develop_story",
)


class NotConnectedError(RuntimeError):
    pass


def generate(*args, **kwargs):
    raise NotConnectedError(
        "Gunakan helper skill groq-ai-connector "
        f"({HELPER}); integrasi Groq terhubung dan teruji PASS "
        "(model qwen/qwen3.8-27b). Groq bukan Grok; jangan mengarang hasil."
    )
