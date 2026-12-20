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
import base64
import json
import mimetypes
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


def _generate(prompt, model=None, temperature=0.8, max_output_tokens=None,
              image_path=None):
    """Satu panggilan generateContent; mengembalikan {model,text,usage}.

    image_path opsional: gambar lokal dikirim multimodal sebagai
    inlineData base64 (mimeType dari ekstensi) sesuai REST resmi Gemini.
    """
    use_model = model or DEFAULT_MODEL
    endpoint = (f"https://{HOST}/v1beta/models/{use_model}:generateContent")
    generation = {"temperature": temperature}
    if max_output_tokens:
        generation["maxOutputTokens"] = max_output_tokens
    parts = [{"text": prompt}]
    if image_path:
        mime = mimetypes.guess_type(image_path)[0] or "image/jpeg"
        with open(image_path, "rb") as fh:
            encoded = base64.b64encode(fh.read()).decode("ascii")
        parts.append({"inlineData": {"mimeType": mime, "data": encoded}})
    payload = {"contents": [{"parts": parts}],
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


def gemini_generate_dracin_script(brief, model=None, max_output_tokens=None):
    """Untuk dracin-story-writer: naskah drama pendek berseri dari brief."""
    return _generate(
        _BASE + "Tulis naskah drama pendek berseri (episode 180 detik, "
        "vertikal 9:16) dari brief berikut: " + brief + "\nSertakan "
        "judul episode, hook 5 detik pertama, tokoh, dialog Indonesia "
        "emosional singkat per adegan, konflik keluarga/revenge bila "
        "relevan, dan penutup cliffhanger yang membuat penasaran.",
        model=model, max_output_tokens=max_output_tokens)


def gemini_analyze_reference_image(image_path, focus="", model=None,
                                   max_output_tokens=None):
    """Untuk character-consistency/scene-image-maker: analisis gambar
    referensi nyata (multimodal inlineData) untuk deskripsi konsisten."""
    prompt = (
        _BASE + "Analisis gambar referensi adegan dracin ini. Deskripsikan "
        "secara spesifik dan dapat dipakai ulang sebagai anchor konsistensi: "
        "tiap tokoh (perkiraan usia, wajah, rambut, kostum, ekspresi, "
        "posisi), lokasi/latar, pencahayaan, dan gaya visual. Tandai "
        "risiko teks/watermark bila terlihat.")
    if focus:
        prompt += "\nFokus tambahan: " + focus
    return _generate(prompt, model=model, temperature=0.2,
                     max_output_tokens=max_output_tokens,
                     image_path=image_path)


def gemini_create_storyboard(script, model=None, max_output_tokens=None):
    """Untuk dracin-script-breakdown: storyboard per adegan/shot."""
    return _generate(
        _BASE + "Buat storyboard dari naskah berikut: tabel per shot "
        "(nomor, timecode, visual, angle/gerakan kamera, tokoh, dialog, "
        "catatan konsistensi). Total 180 detik, shot 8 detik, vertikal "
        "9:16.\n\n" + script, model=model, temperature=0.4,
        max_output_tokens=max_output_tokens)


def gemini_analyze_character_consistency(material, model=None,
                                         max_output_tokens=None):
    """Untuk dracin-character-consistency: analisis deskripsi/prompt
    tokoh dan kesinambungan antar-episode."""
    return _generate(
        _BASE + "Analisis konsistensi karakter dari bahan berikut "
        "(deskripsi tokoh, prompt, atau ringkasan episode): wajah, "
        "rambut, kostum, ciri visual, dan kesinambungan antar-episode. "
        "Laporkan konflik dan tulis deskripsi karakter konsisten final "
        "yang identik untuk dipakai semua episode.\n\n" + material,
        model=model, temperature=0.2,
        max_output_tokens=max_output_tokens)


def gemini_generate_scene_prompts(storyboard, model=None,
                                  max_output_tokens=None):
    """Untuk dracin-scene-image-maker/video-generator: prompt gambar
    dan video per adegan dengan anchor konsistensi identik."""
    return _generate(
        _BASE + "Dari storyboard berikut, buat prompt gambar dan prompt "
        "video (Google Flow/Veo, vertikal 9:16, photorealistic cinematic "
        "Chinese short drama, no text/subtitle/watermark) per shot. "
        "Sertakan satu anchor konsistensi tokoh yang identik di semua "
        "prompt.\n\n" + storyboard, model=model, temperature=0.4,
        max_output_tokens=max_output_tokens)


def gemini_review_episode_script(script, model=None,
                                 max_output_tokens=None):
    """Untuk dracin-quality-control/boss-manager: review naskah episode
    dan kesinambungan cerita antar-episode."""
    return _generate(
        _BASE + "Review naskah episode berikut: kekuatan hook, konflik, "
        "dialog, kesinambungan dengan episode sebelumnya (bila disebut), "
        "risiko produksi, dan daftar revisi spesifik. Jangan menyatakan "
        "lulus bila ada kekurangan.\n\n" + script, model=model,
        temperature=0.2, max_output_tokens=max_output_tokens)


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
    p = sub.add_parser("generate-dracin-script"); p.add_argument("brief")
    p = sub.add_parser("analyze-reference-image")
    p.add_argument("image_path"); p.add_argument("focus", nargs="?",
                                                 default="")
    p = sub.add_parser("create-storyboard"); p.add_argument("script")
    p = sub.add_parser("analyze-character-consistency")
    p.add_argument("material")
    p = sub.add_parser("generate-scene-prompts"); p.add_argument("storyboard")
    p = sub.add_parser("review-episode-script"); p.add_argument("script")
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
        elif args.command == "quality-control":
            result = gemini_quality_control_review(
                args.material, model=args.model)
        elif args.command == "generate-dracin-script":
            result = gemini_generate_dracin_script(
                args.brief, model=args.model)
        elif args.command == "analyze-reference-image":
            result = gemini_analyze_reference_image(
                args.image_path, focus=args.focus, model=args.model)
        elif args.command == "create-storyboard":
            result = gemini_create_storyboard(
                args.script, model=args.model)
        elif args.command == "analyze-character-consistency":
            result = gemini_analyze_character_consistency(
                args.material, model=args.model)
        elif args.command == "generate-scene-prompts":
            result = gemini_generate_scene_prompts(
                args.storyboard, model=args.model)
        else:
            result = gemini_review_episode_script(
                args.script, model=args.model)
    except (GeminiNotConnectedError, RuntimeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)},
                         ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps({"ok": True, **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
