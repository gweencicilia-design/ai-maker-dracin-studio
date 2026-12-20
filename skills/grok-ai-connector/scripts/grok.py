#!/usr/bin/env python3
"""Grok AI (xAI API) helper untuk AI MAKER DRACIN STUDIO.

Endpoint resmi: https://api.x.ai/v1/chat/completions (Bearer API key).
API key TIDAK pernah ada di file ini: kredensial disimpan di secure
credential storage Muse sebagai koneksi ``custom.xai-grok`` dan helper
hanya memakai surrogate dari dynamic_credentials; Muse menukar surrogate
dengan key asli hanya pada request yang disetujui ke host terdaftar
api.x.ai. Redirect ditolak.

Model dapat dikonfigurasi via argumen --model atau env non-rahasia
GROK_MODEL; default "grok-4" — ganti sesuai model yang tersedia di akun
API pemilik. Tanpa API key tersimpan, setiap panggilan gagal dengan
pesan jelas; helper tidak pernah mengarang hasil.

Status: BELUM TERUJI terhadap API nyata sampai pemilik memasukkan API
key lewat secure credential prompt dan test-connection berhasil.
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

ENDPOINT = "https://api.x.ai/v1/chat/completions"
CONNECTION = "custom.xai-grok"
ALLOWED_HOSTS = ["api.x.ai"]
DEFAULT_MODEL = os.environ.get("GROK_MODEL", "grok-4")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


class GrokNotConnectedError(RuntimeError):
    pass


def _chat(messages, model=None, temperature=0.8, max_tokens=None):
    """Satu panggilan chat completions; mengembalikan dict hasil + usage."""
    payload = {"model": model or DEFAULT_MODEL, "messages": messages,
               "temperature": temperature}
    if max_tokens:
        payload["max_tokens"] = max_tokens
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        add_surrogate_to_request(request, CONNECTION, allowed_hosts=ALLOWED_HOSTS)
    except Exception as exc:  # kredensial belum tersimpan / koneksi belum ada
        raise GrokNotConnectedError(
            "Grok belum terhubung: API key xAI belum tersimpan di secure "
            "credential storage Muse (koneksi custom.xai-grok). Minta "
            "pemilik memasukkannya lewat secure credential prompt, bukan "
            "chat. Detail: " + str(exc)
        ) from exc
    try:
        with urllib.request.build_opener(NoRedirect()).open(
                request, timeout=120) as response:
            data = read_json_response(response)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(
            f"xAI API menolak request (HTTP {exc.code}): {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Tidak bisa menghubungi api.x.ai: {exc}") from exc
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


def grok_generate_story(brief, model=None):
    """Ide/sinopsis + struktur 3 babak dracin 180 detik dari brief."""
    return _ask(
        "Buat cerita dracin 3 menit (180 detik, vertikal 9:16) dari brief "
        f"berikut: {brief}\nSertakan: judul, logline, hook 5 detik pertama, "
        "tokoh utama, struktur 3 babak, konflik keluarga/revenge bila cocok, "
        "dan penutup cliffhanger atau memuaskan.", model=model)


def grok_generate_dialogue(scene, characters="", model=None):
    """Dialog emosional natural bahasa Indonesia untuk satu adegan."""
    return _ask(
        f"Tulis dialog dracin bahasa Indonesia yang emosional dan natural "
        f"untuk adegan: {scene}\nTokoh: {characters or 'sesuai adegan'}.\n"
        "Format per baris: NAMA: dialog. Maksimal 12 baris, singkat dan "
        "layak diucapkan dalam shot 8 detik.", model=model)


def grok_generate_ideas(genre="romance CEO", count=5, model=None):
    """Daftar ide dracin segar per genre."""
    return _ask(
        f"Berikan {count} ide dracin genre {genre} yang berbeda-beda. "
        "Tiap ide: judul, logline satu kalimat, hook 5 detik pertama.",
        model=model)


def grok_analyze_dracin_trends(topic="dracin CEO romance", model=None):
    """Analisis tren dracin (berbasis pengetahuan model, bukan data live)."""
    return _ask(
        f"Analisis tren dracin topik: {topic}. Bahas pola hook, konflik, "
        "dan ending yang sedang digemari penonton drama pendek vertikal, "
        "serta 3 rekomendasi untuk studio kami. Catatan: ini analisis "
        "berbasis pengetahuan model, bukan data pasar real-time.",
        model=model, temperature=0.5)


def grok_rewrite_script(script, instruction="lebih emosional dan ringkas",
                        model=None):
    """Tulis ulang naskah/dialog sesuai instruksi."""
    return _ask(
        f"Tulis ulang naskah berikut agar {instruction}. Pertahankan tokoh, "
        f"alur, dan bahasa Indonesia.\n\n{script}", model=model,
        temperature=0.6)


def test_connection(model=None):
    """Panggilan minimal untuk membuktikan koneksi + model + usage."""
    result = _chat([{"role": "user",
                     "content": "Balas persis: GROK OK"}], model=model,
                   temperature=0, max_tokens=16)
    result["ok"] = "GROK OK" in result["text"].upper()
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Grok AI (xAI) helper AI MAKER DRACIN STUDIO")
    parser.add_argument("--model", default=None,
                        help="Model xAI (default: env GROK_MODEL atau grok-4; "
                             "sesuaikan dengan akun API pemilik)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("test-connection", help="Tes koneksi API minimal")
    p = sub.add_parser("generate-story"); p.add_argument("brief")
    p = sub.add_parser("generate-dialogue")
    p.add_argument("scene"); p.add_argument("--characters", default="")
    p = sub.add_parser("generate-ideas")
    p.add_argument("--genre", default="romance CEO")
    p.add_argument("--count", type=int, default=5)
    p = sub.add_parser("analyze-trends")
    p.add_argument("--topic", default="dracin CEO romance")
    p = sub.add_parser("rewrite-script")
    p.add_argument("script")
    p.add_argument("--instruction", default="lebih emosional dan ringkas")
    args = parser.parse_args(argv)
    try:
        if args.command == "test-connection":
            result = test_connection(model=args.model)
        elif args.command == "generate-story":
            result = grok_generate_story(args.brief, model=args.model)
        elif args.command == "generate-dialogue":
            result = grok_generate_dialogue(args.scene, args.characters,
                                            model=args.model)
        elif args.command == "generate-ideas":
            result = grok_generate_ideas(args.genre, args.count,
                                         model=args.model)
        elif args.command == "analyze-trends":
            result = grok_analyze_dracin_trends(args.topic, model=args.model)
        else:
            result = grok_rewrite_script(args.script, args.instruction,
                                         model=args.model)
    except (GrokNotConnectedError, RuntimeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)},
                         ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps({"ok": True, **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
