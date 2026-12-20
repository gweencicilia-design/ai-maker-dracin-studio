#!/usr/bin/env python3
"""Leonardo AI REST API helper untuk AI MAKER DRACIN STUDIO.

Endpoint resmi (dokumentasi docs.leonardo.ai, base v1 sesuai konfigurasi
pemilik): https://cloud.leonardo.ai/api/rest/v1
- POST /generations            buat generation gambar (async)
- GET  /generations/{id}       cek status: generations_by_pk.status
                               (PENDING/COMPLETE/FAILED),
                               generations_by_pk.generated_images[].url
- POST /init-image             {extension} -> uploadInitImage
                               {id, url, fields} presigned S3 (2 menit);
                               upload multipart fields+file TANPA header
                               Authorization Leonardo
- GET  /me                     info user (read-only, untuk test-connection)

Parameter terdokumentasi yang dipakai: prompt (wajib), modelId (UUID,
wajib), width, height, num_images, seed, contrast (wajib untuk Phoenix,
nilai 3/3.5/4), alchemy, controlnets[] {initImageId, initImageType
GENERATED|UPLOADED, preprocessorId, strengthType Low|Mid|High},
init_image_id + init_strength (image-to-image).
Model default dari dokumentasi resmi Phoenix: Phoenix 1.0
de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3; Character Reference preprocessorId
397 untuk Phoenix (133 untuk SDXL) — ganti via argumen bila model lain.
Model dapat dikonfigurasi via --model-id atau env non-rahasia
LEONARDO_MODEL_ID.

API key TIDAK pernah ada di file ini: kredensial di secure credential
storage Muse sebagai koneksi ``custom.leonardo-ai`` (host terdaftar
cloud.leonardo.ai, Bearer), helper hanya memakai surrogate
dynamic_credentials; redirect ditolak. Tanpa key tersimpan setiap
panggilan gagal dengan pesan jelas; tidak mengarang hasil.

Status: prepared_not_tested — menunggu Production API Key pemilik lewat
secure credential prompt, lalu tes 1 gambar karakter (generation ID,
status, URL hasil) sebelum dinyatakan PASS. Setiap generation memakai
kredit API pemilik: jangan generate tanpa persetujuan pemilik.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response  # noqa: E402

BASE = "https://cloud.leonardo.ai/api/rest/v1"
CONNECTION = "custom.leonardo-ai"
ALLOWED_HOSTS = ["cloud.leonardo.ai"]
# Phoenix 1.0 UUID dari dokumentasi resmi docs.leonardo.ai/v1.0/docs/phoenix
DEFAULT_MODEL_ID = os.environ.get(
    "LEONARDO_MODEL_ID", "de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3")
# Character Reference preprocessorId: 397 Phoenix, 133 SDXL (docs resmi)
DEFAULT_CHARACTER_PREPROCESSOR_ID = 397


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


class LeonardoNotConnectedError(RuntimeError):
    pass


def _request(method, path, payload=None):
    request = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        headers={"accept": "application/json",
                 "content-type": "application/json",
                 "User-Agent": "ai-maker-dracin-studio/1.0"},
        method=method,
    )
    try:
        add_surrogate_to_request(request, CONNECTION,
                                 allowed_hosts=ALLOWED_HOSTS)
    except Exception as exc:
        raise LeonardoNotConnectedError(
            "Leonardo belum terhubung: Production API Key belum tersimpan "
            "di secure credential storage Muse (koneksi "
            "custom.leonardo-ai). Minta pemilik memasukkannya lewat "
            "secure credential prompt, bukan chat. Detail: " + str(exc)
        ) from exc
    try:
        with urllib.request.build_opener(NoRedirect()).open(
                request, timeout=120) as response:
            return read_json_response(response)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(
            f"Leonardo API menolak request (HTTP {exc.code}): {body}") from exc


def _generation_payload(prompt, model_id=None, width=720, height=1280,
                        num_images=1, seed=None, contrast=3.5,
                        controlnets=None, init_image_id=None,
                        init_strength=None):
    payload = {"prompt": prompt,
               "modelId": model_id or DEFAULT_MODEL_ID,
               "width": width, "height": height,
               "num_images": num_images}
    if contrast is not None:
        payload["contrast"] = contrast
    if seed is not None:
        payload["seed"] = seed
    if controlnets:
        payload["controlnets"] = controlnets
    if init_image_id:
        payload["init_image_id"] = init_image_id
        payload["init_strength"] = init_strength if init_strength is not None else 0.5
    return payload


def _start_generation(payload):
    data = _request("POST", "/generations", payload)
    job = data.get("sdGenerationJob") or data.get("generate") or {}
    generation_id = job.get("generationId") or data.get("generationId")
    if not generation_id:
        raise RuntimeError(f"Respons Leonardo tanpa generationId: {data}")
    result = {"ok": True, "generation_id": generation_id,
              "model_id": payload["modelId"], "status": "PENDING"}
    cost = job.get("apiCreditCost", data.get("apiCreditCost"))
    if cost is not None:
        result["api_credit_cost"] = cost
    return result


def leonardo_generate_character(prompt, **kwargs):
    """Karakter utama/pendukung: prompt wajib memuat anchor konsistensi
    wajah, rambut, kostum dari dracin-character-consistency."""
    return _start_generation(_generation_payload(prompt, **kwargs))


def leonardo_generate_scene(prompt, **kwargs):
    """Lokasi/latar adegan vertikal 9:16 secara default."""
    return _start_generation(_generation_payload(prompt, **kwargs))


def leonardo_generate_character_reference(prompt, reference_image_id,
                                          reference_image_type="UPLOADED",
                                          preprocessor_id=DEFAULT_CHARACTER_PREPROCESSOR_ID,
                                          strength_type="Mid", **kwargs):
    """Generate dengan Character Reference (controlnets) agar wajah/
    kostum konsisten. preprocessorId tergantung keluarga model:
    397 Phoenix, 133 SDXL. Bukan face swap; kemiripan tidak dijamin."""
    controlnets = [{"initImageId": reference_image_id,
                    "initImageType": reference_image_type,
                    "preprocessorId": preprocessor_id,
                    "strengthType": strength_type}]
    return _start_generation(
        _generation_payload(prompt, controlnets=controlnets, **kwargs))


def leonardo_upload_init_image(image_path):
    """Upload gambar referensi: POST /init-image lalu multipart ke
    presigned URL S3 tanpa header Authorization Leonardo."""
    path = Path(image_path)
    extension = path.suffix.lower().lstrip(".")
    if extension not in ("png", "jpg", "jpeg", "webp"):
        raise ValueError(f"Ekstensi tidak didukung Leonardo: {extension}")
    data = _request("POST", "/init-image", {"extension": extension})
    upload = data.get("uploadInitImage") or {}
    fields = upload.get("fields")
    if isinstance(fields, str):
        fields = json.loads(fields)
    url, image_id = upload.get("url"), upload.get("id")
    if not (url and image_id and fields is not None):
        raise RuntimeError(f"Respons init-image tidak lengkap: {data}")
    if not url.startswith("https://"):
        raise RuntimeError("Presigned URL bukan HTTPS, upload ditolak")
    boundary = uuid.uuid4().hex
    body = b""
    for key, value in fields.items():
        body += (f"--{boundary}\r\nContent-Disposition: form-data; "
                 f'name="{key}"\r\n\r\n{value}\r\n').encode()
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    body += (f"--{boundary}\r\nContent-Disposition: form-data; "
             f'name="file"; filename="{path.name}"\r\n'
             f"Content-Type: {mime}\r\n\r\n").encode()
    body += path.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    request = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}",
                 "User-Agent": "ai-maker-dracin-studio/1.0"})
    with urllib.request.build_opener(NoRedirect()).open(
            request, timeout=120) as response:
        if response.status not in (200, 204):
            raise RuntimeError(f"Upload presigned gagal: HTTP {response.status}")
    return {"ok": True, "init_image_id": image_id, "extension": extension}


def leonardo_image_to_image(prompt, init_image_id=None, image_path=None,
                            init_strength=0.5, **kwargs):
    """Image-to-image: init_image_id hasil upload, atau image_path lokal
    yang diupload dulu lewat leonardo_upload_init_image."""
    if image_path and not init_image_id:
        init_image_id = leonardo_upload_init_image(image_path)["init_image_id"]
    if not init_image_id:
        raise ValueError("init_image_id atau image_path wajib diisi")
    return _start_generation(_generation_payload(
        prompt, init_image_id=init_image_id,
        init_strength=init_strength, **kwargs))


def leonardo_check_generation_status(generation_id):
    data = _request("GET", f"/generations/{generation_id}")
    gen = data.get("generations_by_pk") or {}
    images = [{"id": img.get("id"), "url": img.get("url")}
              for img in gen.get("generated_images") or []]
    return {"ok": True, "generation_id": generation_id,
            "status": gen.get("status"), "images": images}


def leonardo_download_result(generation_id, output_dir):
    """Unduh generated_images ke folder proyek per episode/adegan
    (output_dir ditentukan pemanggil, mis. assets/ep01/scene-03/)."""
    status = leonardo_check_generation_status(generation_id)
    if status["status"] != "COMPLETE":
        return {"ok": False, "generation_id": generation_id,
                "status": status["status"], "downloaded": [],
                "error": "Generation belum COMPLETE, belum ada hasil unduh"}
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    downloaded = []
    for index, image in enumerate(status["images"], start=1):
        url = image["url"]
        if not url or not url.startswith("https://"):
            raise RuntimeError(f"URL hasil bukan HTTPS: {url}")
        suffix = Path(url.split("?")[0]).suffix or ".png"
        target = out / f"leonardo-{generation_id[:8]}-{index}{suffix}"
        request = urllib.request.Request(
            url, headers={"User-Agent": "ai-maker-dracin-studio/1.0"})
        with urllib.request.build_opener(NoRedirect()).open(
                request, timeout=120) as response:
            target.write_bytes(response.read())
        downloaded.append({"path": str(target), "url": url,
                           "image_id": image["id"]})
    return {"ok": True, "generation_id": generation_id,
            "status": "COMPLETE", "downloaded": downloaded}


def _wait(generation_id, timeout=300, interval=5):
    deadline = time.time() + timeout
    while time.time() < deadline:
        status = leonardo_check_generation_status(generation_id)
        if status["status"] in ("COMPLETE", "FAILED"):
            return status
        time.sleep(interval)
    raise TimeoutError(f"Generation {generation_id} belum selesai "
                       f"dalam {timeout} detik")


def test_connection():
    """Read-only GET /me; tidak memakai kredit generation."""
    data = _request("GET", "/me")
    details = (data.get("user_details") or [{}])[0]
    user = details.get("user") or {}
    return {"ok": True, "user_id": user.get("id"),
            "api_concurrency_slots": details.get("apiConcurrencySlots")}


def _common(parser):
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--model-id", default=None,
                        help="UUID model (default env LEONARDO_MODEL_ID "
                             "atau Phoenix 1.0 dari docs resmi)")
    parser.add_argument("--width", type=int, default=720)
    parser.add_argument("--height", type=int, default=1280)
    parser.add_argument("--num-images", type=int, default=1)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--contrast", type=float, default=3.5,
                        help="Wajib untuk Phoenix: 3, 3.5, atau 4")
    parser.add_argument("--wait", action="store_true",
                        help="Polling sampai COMPLETE/FAILED")
    parser.add_argument("--output-dir", default=None,
                        help="Folder proyek per episode/adegan; bila diisi "
                             "dan --wait, hasil diunduh ke sini")


def _kwargs(args):
    return {"model_id": args.model_id, "width": args.width,
            "height": args.height, "num_images": args.num_images,
            "seed": args.seed, "contrast": args.contrast}


def _finish(args, result):
    if getattr(args, "wait", False):
        status = _wait(result["generation_id"])
        result = {**result, **status}
        if args.output_dir and status["status"] == "COMPLETE":
            result["download"] = leonardo_download_result(
                result["generation_id"], args.output_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok") else 1


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Leonardo AI connector AI MAKER DRACIN STUDIO "
                    "(prepared_not_tested; generation memakai kredit API "
                    "pemilik, perlu persetujuan pemilik)")
    sub = parser.add_subparsers(dest="command", required=True)
    _common(sub.add_parser("generate-character"))
    _common(sub.add_parser("generate-scene"))
    ref = sub.add_parser("generate-character-reference")
    _common(ref)
    ref.add_argument("--reference-image-id", required=True)
    ref.add_argument("--reference-image-type", default="UPLOADED",
                     choices=["UPLOADED", "GENERATED"])
    ref.add_argument("--preprocessor-id", type=int,
                     default=DEFAULT_CHARACTER_PREPROCESSOR_ID,
                     help="397 Phoenix, 133 SDXL")
    ref.add_argument("--strength-type", default="Mid",
                     choices=["Low", "Mid", "High"])
    i2i = sub.add_parser("image-to-image")
    _common(i2i)
    i2i.add_argument("--init-image-id", default=None)
    i2i.add_argument("--image-path", default=None)
    i2i.add_argument("--init-strength", type=float, default=0.5)
    up = sub.add_parser("upload-init-image")
    up.add_argument("--image-path", required=True)
    check = sub.add_parser("check-status")
    check.add_argument("--generation-id", required=True)
    dl = sub.add_parser("download-result")
    dl.add_argument("--generation-id", required=True)
    dl.add_argument("--output-dir", required=True)
    sub.add_parser("test-connection")
    args = parser.parse_args(argv)
    try:
        if args.command == "test-connection":
            result = test_connection()
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if args.command == "check-status":
            result = leonardo_check_generation_status(args.generation_id)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if args.command == "download-result":
            result = leonardo_download_result(args.generation_id,
                                              args.output_dir)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0 if result["ok"] else 1
        if args.command == "upload-init-image":
            result = leonardo_upload_init_image(args.image_path)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if args.command == "generate-character":
            return _finish(args, leonardo_generate_character(
                args.prompt, **_kwargs(args)))
        if args.command == "generate-scene":
            return _finish(args, leonardo_generate_scene(
                args.prompt, **_kwargs(args)))
        if args.command == "generate-character-reference":
            return _finish(args, leonardo_generate_character_reference(
                args.prompt, args.reference_image_id,
                args.reference_image_type, args.preprocessor_id,
                args.strength_type, **_kwargs(args)))
        if args.command == "image-to-image":
            return _finish(args, leonardo_image_to_image(
                args.prompt, args.init_image_id, args.image_path,
                args.init_strength, **_kwargs(args)))
    except (LeonardoNotConnectedError, RuntimeError, ValueError,
            TimeoutError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)},
                         ensure_ascii=False), file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
