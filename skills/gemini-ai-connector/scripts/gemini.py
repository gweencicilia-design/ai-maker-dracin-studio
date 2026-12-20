#!/usr/bin/env python3
"""Google Gemini API helper untuk AI MAKER DRACIN STUDIO (provider utama).

Endpoint resmi: POST https://generativelanguage.googleapis.com/v1beta/
models/{model}:generateContent dengan header x-goog-api-key.
API key TIDAK pernah ada di file ini: kredensial disimpan di secure
credential storage Muse sebagai koneksi ``custom.google-gemini`` (host
terdaftar generativelanguage.googleapis.com) dan helper hanya memakai
surrogate dari dynamic_credentials; redirect ditolak.

Model dapat dikonfigurasi via argumen --model atau env non-rahasia
GEMINI_MODEL; default "gemini-3.5-flash-lite" — ganti sesuai model yang
tersedia di akun/free tier pemilik. Tanpa API key tersimpan, setiap
panggilan gagal dengan pesan jelas; helper tidak pernah mengarang hasil.

Status: connected_tested_pass — test-connection PASS 21 Des 2026,
model gemini-3.5-flash-lite, respons "GEMINI OK", usage 11 token.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response  # noqa: E402

HOST = "generativelanguage.googleapis.com"
CONNECTION = "custom.google-gemini"
ALLOWED_HOSTS = [HOST]
DEFAULT_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


class GeminiNotConnectedError(RuntimeError):
    pass


def _generate(prompt, model=None, temperature=0.8, max_output_tokens=None):
    """Satu panggilan generateContent; mengembalikan {model,text,usage}."""
    use_model = model or DEFAULT_MODEL
    endpoint = (f"https://{HOST}/v1beta/models/{use_model}:generateContent")
    generation = {"temperature": temperature}
    if max_output_tokens:
        generation["maxOutputTokens"] = max_output_tokens
    payload = {"contents": [{"parts": [{"text": prompt}]}],
               "generationConfig": generation}
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        add_surrogate_to_request(request, CONNECTION,
                                 allowed_hosts=ALLOWED_HOSTS)
    except Exception as exc:  # kredensial belum tersimpan / koneksi belum ada
        raise GeminiNotConnectedError(
            "Gemini belum terhubung: API key Google Gemini belum tersimpan "
            "di secure credential storage Muse (koneksi "
            "custom.google-gemini). Minta pemilik memasukkannya lewat "
            "secure credential prompt, bukan chat. Detail: " + str(exc)
        ) from exc
    try:
        with urllib.request.build_opener(NoRedirect()).open(
                request, timeout=120) as response:
            data = read_json_response(response)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(
            f"Gemini API menolak request (HTTP {exc.code}): {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"Tidak bisa menghubungi {HOST}: {exc}") from exc
    text = ""
    candidates = data.get("candidates") or []
    if candidates:
        parts = ((candidates[0].get("content") or {}).get("parts")) or []
        text = "".join(p.get("text", "") for p in parts)
    return {"model": use_model, "text": text,
            "usage": data.get("usageMetadata")}


_BASE = ("Kamu anggota tim AI MAKER DRACIN STUDIO, perusahaan drama pendek "
         "vertikal (dracin) 9:16 bahasa Indonesia. Hasilmu bahan mentah "
         "untuk direview Boss AI dan pemilik, bukan hasil final.\n\n")


def gemini_boss_plan(order, model=None):
    """Untuk dracin-boss-manager: rencana pembagian tugas dari perintah."""
    return _generate(
        _BASE + "Sebagai Boss AI, susun rencana produksi dari perintah "
        f"pemilik berikut: {order}\nBagi tugas ke karyawan: story-writer, "
        "script-breakdown, character-consistency, scene-image-maker, "
        "video-generator, voice-dubbing, subtitle-maker, video-editor, "
        "quality-control, publishing-manager. Sertakan urutan dependensi "
        "dan gerbang persetujuan pemilik (kredit/publikasi).",
        model=model, temperature=0.5)


def gemini_generate_story(brief, model=None):
    """Untuk dracin-story-writer: cerita dracin 180 detik dari brief."""
    return _generate(
        _BASE + "Buat cerita dracin 3 menit (180 detik) dari brief: "
        f"{brief}\nSertakan judul, logline, hook 5 detik pertama, tokoh "
        "utama, struktur 3 babak, dan penutup cliffhanger/memuaskan.",
        model=model)


def gemini_script_breakdown(script, model=None):
    """Untuk dracin-script-breakdown: pecah naskah jadi shot 8 detik."""
    return _generate(
        _BASE + "Pecah naskah berikut menjadi shot-shot 8 detik (total "
        "180 detik = 22x8 + 1x4) vertikal 9:16. Tiap shot: nomor, "
        "timecode, visual, angle/gerakan kamera, dialog singkat.\n\n"
        + script, model=model, temperature=0.4)


def gemini_character_consistency_check(prompts, model=None):
    """Untuk dracin-character-consistency: audit anchor antar-prompt."""
    return _generate(
        _BASE + "Periksa konsistensi tokoh (wajah, rambut, kostum, "
        "identitas) pada daftar prompt berikut. Laporkan perbedaan/"
        "konflik per prompt dan anchor perbaikan yang identik untuk "
        "semua prompt.\n\n" + prompts, model=model, temperature=0.2)


def gemini_quality_control_review(material, model=None):
    """Untuk dracin-quality-control: review QC bahan produksi."""
    return _generate(
        _BASE + "Lakukan review QC atas bahan produksi berikut: "
        "kelengkapan shot, dialog/subtitle, konsistensi tokoh, risiko "
        "teks/watermark, dan daftar revisi spesifik. Jangan menyatakan "
        "lulus bila ada kekurangan.\n\n" + material,
        model=model, temperature=0.2)


def test_connection(model=None):
    """Panggilan minimal untuk membuktikan koneksi + model + usage."""
    result = _generate("Balas persis: GEMINI OK", model=model,
                       temperature=0, max_output_tokens=16)
    result["ok"] = "GEMINI OK" in result["text"].upper()
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Google Gemini helper AI MAKER DRACIN STUDIO")
    parser.add_argument("--model", default=None,
                        help="Model Gemini (default: env GEMINI_MODEL atau "
                             "gemini-3.5-flash-lite; sesuaikan akun pemilik)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("test-connection", help="Tes koneksi API minimal")
    p = sub.add_parser("boss-plan"); p.add_argument("order")
    p = sub.add_parser("generate-story"); p.add_argument("brief")
    p = sub.add_parser("script-breakdown"); p.add_argument("script")
    p = sub.add_parser("character-consistency"); p.add_argument("prompts")
    p = sub.add_parser("quality-control"); p.add_argument("material")
    args = parser.parse_args(argv)
    try:
        if args.command == "test-connection":
            result = test_connection(model=args.model)
        elif args.command == "boss-plan":
            result = gemini_boss_plan(args.order, model=args.model)
        elif args.command == "generate-story":
            result = gemini_generate_story(args.brief, model=args.model)
        elif args.command == "script-breakdown":
            result = gemini_script_breakdown(args.script, model=args.model)
        elif args.command == "character-consistency":
            result = gemini_character_consistency_check(
                args.prompts, model=args.model)
        else:
            result = gemini_quality_control_review(
                args.material, model=args.model)
    except (GeminiNotConnectedError, RuntimeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)},
                         ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps({"ok": True, **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
