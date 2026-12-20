"""AI Voice — antarmuka TTS untuk dubbing/narasi bahasa Indonesia.

Backend suara disuntikkan pemanggil (mis. layanan TTS yang tersedia di
lingkungan pemilik). Tanpa backend, fungsi gagal dengan jelas alih-alih
mengarang file suara. Terbukti: narasi Indonesia dihasilkan dan dimix ke
video pada 21 Des 2026 melalui backend TTS lingkungan pemilik.
"""
from __future__ import annotations
from pathlib import Path
from typing import Callable, Optional

class VoiceBackendMissing(RuntimeError):
    pass

def synthesize_narration(text: str, output_path: str | Path, *,
                         language: str = "id",
                         backend: Optional[Callable[..., str]] = None) -> Path:
    if backend is None:
        raise VoiceBackendMissing(
            "Backend TTS belum disuntikkan. Sediakan backend resmi lingkungan "
            "pemilik; modul ini tidak mengarang audio."
        )
    result = backend(text=text, output_path=str(output_path), language=language)
    path = Path(result)
    if not path.exists() or path.stat().st_size == 0:
        raise VoiceBackendMissing(f"Backend TTS tidak menghasilkan file valid: {path}")
    return path
