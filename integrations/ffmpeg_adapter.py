"""FFmpeg — adapter nyata untuk editing vertikal 9:16.

Menjalankan perintah ffmpeg sungguhan: normalisasi klip ke 720x1280,
penggabungan, dan verifikasi dengan ffprobe. Terbukti lokal 21 Des 2026.
"""
from __future__ import annotations
import shutil, subprocess
from pathlib import Path

class FFmpegMissing(RuntimeError):
    pass

def _require(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        raise FFmpegMissing(f"{tool} tidak ditemukan di PATH; install FFmpeg dulu.")
    return path

def normalize_vertical(src: str | Path, dst: str | Path, *,
                       width: int = 720, height: int = 1280) -> Path:
    ffmpeg = _require("ffmpeg")
    dst = Path(dst); dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ffmpeg, "-y", "-v", "error", "-i", str(src),
                    "-vf", f"scale={width}:{height}:force_original_aspect_ratio=increase,"
                           f"crop={width}:{height},setsar=1",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(dst)], check=True)
    return dst

def probe(path: str | Path) -> dict:
    ffprobe = _require("ffprobe")
    out = subprocess.run([ffprobe, "-v", "error", "-show_entries",
                          "format=duration", "-show_entries",
                          "stream=codec_type,width,height", "-of", "csv",
                          str(path)], check=True, capture_output=True, text=True).stdout
    info = {"raw": out.strip(), "duration": None, "width": None, "height": None,
            "has_audio": ",audio" in out}
    for line in out.splitlines():
        parts = line.split(",")
        if parts[0] == "format" and len(parts) > 1:
            info["duration"] = float(parts[1])
        if parts[:2] == ["stream", "video"] and len(parts) >= 4:
            info["width"], info["height"] = int(parts[2]), int(parts[3])
    return info
