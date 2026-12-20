#!/usr/bin/env python3
"""Groq API helper untuk AI MAKER DRACIN STUDIO (provider alternatif).

PENTING: Groq BUKAN Grok. Groq (api.groq.com) adalah penyedia inferensi
model open-source; Grok adalah model xAI (api.x.ai, skill terpisah
grok-ai-connector). Jangan pernah mengklaim hasil Groq sebagai Grok.

Endpoint OpenAI-compatible resmi:
https://api.groq.com/openai/v1/chat/completions (Bearer API key).
API key TIDAK pernah ada di file ini: kredensial disimpan di secure
credential storage Muse sebagai koneksi ``custom.groq`` (host terdaftar
api.groq.com) dan helper hanya memakai surrogate dynamic_credentials;
redirect ditolak.

Model dapat dikonfigurasi via argumen --model atau env non-rahasia
GROQ_MODEL; default "qwen/qwen3.8-27b" — ganti sesuai model
free tier yang tersedia di akun pemilik. Tanpa API key tersimpan,
setiap panggilan gagal dengan pesan jelas; tidak mengarang hasil.

Status: connected_tested_pass — test-connection PASS 21 Des 2026,
model qwen/qwen3.8-27b, respons "GROQ OK", usage 25 token. Header
User-Agent ai-maker-dracin-studio/1.0 wajib (tanpa itu Cloudflare
403 code 1010).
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

ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
CONNECTION = "custom.groq"
ALLOWED_HOSTS = ["api.groq.com"]
DEFAULT_MODEL = os.environ.get("GROQ_MODEL", "qwen/qwen3.8-27b")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


class GroqNotConnectedError(RuntimeError):
    pass


def _chat(messages, model=None, temperature=0.8, max_tokens=None):
    """Satu panggilan chat completions; mengembalikan {model,text,usage}."""
    payload = {"model": model or DEFAULT_MODEL, "messages": messages,
               "temperature": temperature}
    if max_tokens:
        payload["max_tokens"] = max_tokens
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "User-Agent": "ai-maker-dracin-studio/1.0"},
        method="POST",
    )
    try:
        add_surrogate_to_request(request, CONNECTION,
                                 allowed_hosts=ALLOWED_HOSTS)
    except Exception as exc:  # kredensial belum tersimpan / koneksi belum ada
        raise GroqNotConnectedError(
            "Groq belum terhubung: API key Groq belum tersimpan di secure "
            "credential storage Muse (koneksi custom.groq). Minta "
            "pemilik memasukkannya lewat secure credential prompt, bukan "
            "chat. (Groq bukan Grok.) Detail: " + str(exc)
        ) from exc
    try:
        with urllib.request.build_opener(NoRedirect()).open(
                request, timeout=120) as response:
            data = read_json_response(response)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(
            f"Groq API menolak request (HTTP {exc.code}): {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Tidak bisa menghubungi api.groq.com: {exc}") from exc
    choices = data.get("choices") or []
    text = ""
    if choices:
        text = (choices[0].get("message") or {}).get("content") or ""
    return {"model": data.get("model", payload["model"]), "text": text,
            "usage": data.get("usage")}


_SYSTEM = ("Kamu penulis drama pendek vertikal (dracin) profesional untuk "
           "AI MAKER DRACIN STUDIO. Tulis dalam bahasa Indonesia kecuali "
           "diminta lain. Hasilmu bahan mentah untuk direview Boss AI dan "
           "pemilik, bukan hasil final.")


def _ask(user_prompt, model=None, temperature=0.8):
    return _chat([{"role": "system", "content": _SYSTEM},
                  {"role": "user", "content": user_prompt}],
                 model=model, temperature=temperature)


def groq_brainstorm_ideas(genre="romance CEO", count=5, model=None):
    """Brainstorming ide dracin segar per genre."""
    return _ask(
        f"Berikan {count} ide dracin genre {genre} yang berbeda-beda. "
        "Tiap ide: judul, logline satu kalimat, hook 5 detik pertama.",
        model=model)


def groq_generate_dialogue(scene, characters="", model=None):
    """Dialog emosional natural bahasa Indonesia untuk satu adegan."""
    return _ask(
        "Tulis dialog dracin bahasa Indonesia yang emosional dan natural "
        f"untuk adegan: {scene}\nTokoh: {characters or 'sesuai adegan'}.\n"
        "Format per baris: NAMA: dialog. Maksimal 12 baris, singkat dan "
        "layak diucapkan dalam shot 8 detik.", model=model)


def groq_develop_story(idea, model=None):
    """Kembangkan ide menjadi sinopsis + struktur 3 babak 180 detik."""
    return _ask(
        "Kembangkan ide berikut menjadi cerita dracin 3 menit (180 "
        f"detik, vertikal 9:16): {idea}\nSertakan judul, logline, hook "
        "5 detik pertama, tokoh utama, struktur 3 babak, konflik, dan "
        "penutup cliffhanger/memuaskan.", model=model)


def test_connection(model=None):
    """Panggilan minimal untuk membuktikan koneksi + model + usage."""
    result = _chat([{"role": "user", "content": "Balas persis: GROQ OK"}],
                   model=model, temperature=0, max_tokens=16)
    result["ok"] = "GROQ OK" in result["text"].upper()
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Groq (bukan Grok) helper AI MAKER DRACIN STUDIO")
    parser.add_argument("--model", default=None,
                        help="Model Groq (default: env GROQ_MODEL atau "
                             "qwen/qwen3.8-27b; sesuaikan akun)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("test-connection", help="Tes koneksi API minimal")
    p = sub.add_parser("brainstorm-ideas")
    p.add_argument("--genre", default="romance CEO")
    p.add_argument("--count", type=int, default=5)
    p = sub.add_parser("generate-dialogue")
    p.add_argument("scene"); p.add_argument("--characters", default="")
    p = sub.add_parser("develop-story"); p.add_argument("idea")
    args = parser.parse_args(argv)
    try:
        if args.command == "test-connection":
            result = test_connection(model=args.model)
        elif args.command == "brainstorm-ideas":
            result = groq_brainstorm_ideas(args.genre, args.count,
                                           model=args.model)
        elif args.command == "generate-dialogue":
            result = groq_generate_dialogue(args.scene, args.characters,
                                            model=args.model)
        else:
            result = groq_develop_story(args.idea, model=args.model)
    except (GroqNotConnectedError, RuntimeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)},
                         ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps({"ok": True, **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
