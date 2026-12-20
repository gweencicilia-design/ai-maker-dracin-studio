"""Google Gemini API — provider utama, TERHUBUNG DAN TERUJI PASS.

Implementasi nyata ada di skill ``gemini-ai-connector``
(``skills/gemini-ai-connector/scripts/gemini.py``): endpoint resmi
generativelanguage.googleapis.com generateContent, header x-goog-api-key,
key hanya di secure credential storage Muse (koneksi
``custom.google-gemini``), surrogate dynamic_credentials, redirect
ditolak. API key tidak pernah ada di repository ini.

Status jujur: connected_tested_pass. Bukti 21 Des 2026:
``test-connection`` PASS dengan model ``gemini-3.5-flash-lite``
(respons "GEMINI OK", usage 11 token). Default lama
``gemini-2.5-flash`` ditolak Google 404 "no longer available to new
users", jadi default ``GEMINI_MODEL`` kini ``gemini-3.5-flash-lite``.
API key hanya di secure credential storage; tidak ada di repo ini.
"""
from __future__ import annotations

STATUS = "connected_tested_pass"
DEFAULT_MODEL = "gemini-3.5-flash-lite"
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
SKILL = "gemini-ai-connector"
HELPER = "skills/gemini-ai-connector/scripts/gemini.py"
FUNCTIONS = (
    "gemini_boss_plan",
    "gemini_generate_story",
    "gemini_script_breakdown",
    "gemini_character_consistency_check",
    "gemini_quality_control_review",
)


class NotConnectedError(RuntimeError):
    pass


def generate(*args, **kwargs):
    raise NotConnectedError(
        "Gunakan helper skill gemini-ai-connector "
        f"({HELPER}); integrasi Gemini terhubung dan teruji PASS "
        "(model gemini-3.5-flash-lite). Jangan mengarang hasil Gemini."
    )
