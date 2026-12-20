#!/usr/bin/env python3
"""MULTI AI ORCHESTRATOR — AI MAKER DRACIN STUDIO.

Boss AI memilih provider per tugas, fallback selalu berlabel jujur,
retry maks 1x, kegagalan dilaporkan apa adanya (tidak diklaim selesai).
API key tidak pernah dibaca/ditampilkan di sini; helper provider memakai
secure credential storage Muse.
"""
import argparse, json, subprocess, sys
from pathlib import Path

HOME = Path.home()
SKILLS = HOME / "workspace/custom-skills"
REPO = HOME / "workspace/goals/muse-dracin-studio/files/ai-maker-dracin-studio-repo/ai-maker-dracin-studio"

# Status dari bukti nyata 21 Des 2026 (docs/integrasi.md repo). Kredit tidak
# dikarang: usage hanya yang tercatat dari respons API.
PROVIDERS = [
    {"provider": "Google Gemini", "status": "Connected",
     "model": "gemini-3.5-flash-lite",
     "usage_terakhir": "tes fungsi v1.1.0: script 561 token, analisis gambar 1.538 token (21 Des 2026)",
     "catatan": "connected_tested_pass; naskah, storyboard, analisis gambar, konsistensi"},
    {"provider": "Groq (BUKAN Grok)", "status": "Connected",
     "model": "qwen/qwen3.8-27b",
     "usage_terakhir": "test-connection PASS, 25 token (21 Des 2026)",
     "catatan": "connected_tested_pass; fallback berlabel untuk ide/dialog Grok"},
    {"provider": "Grok xAI", "status": "Error",
     "model": "grok-4 (default, belum teruji)",
     "usage_terakhir": None,
     "catatan": "key_rejected_waiting_new_key: 'Incorrect API key'; API berbayar tidak diaktifkan tanpa persetujuan pemilik; workflow manual tersedia"},
    {"provider": "Leonardo AI", "status": "Disconnected",
     "model": "Phoenix 1.0 (default docs resmi, belum teruji)",
     "usage_terakhir": None,
     "catatan": "prepared_not_tested; menunggu Production API Key + persetujuan kredit; workflow manual tersedia"},
    {"provider": "Google Flow/Veo", "status": "Disconnected",
     "model": "Veo 3.1 Lite",
     "usage_terakhir": "10 kredit/shot terverifikasi; saldo terakhir dicek 0 kredit (21 Des 2026)",
     "catatan": "render menunggu saldo kredit harian terisi + persetujuan pemilik"},
    {"provider": "Generator gambar Muse", "status": "Connected",
     "model": "media Muse",
     "usage_terakhir": "gambar adegan 720x1280 tergenerate (21 Des 2026)",
     "catatan": "fallback berlabel untuk gambar Leonardo"},
]

ROUTING = {
    "ide_konflik_dialog_tren": ("Grok xAI", "Groq (fallback berlabel, bukan Grok)"),
    "naskah_storyboard_analisis_konsistensi": ("Google Gemini", None),
    "karakter_lokasi_adegan": ("Leonardo AI", "Generator gambar Muse (fallback berlabel)"),
    "video": ("Google Flow/Veo", None),
    "voice_subtitle_editor_qc": ("Backend lokal studio (TTS/FFmpeg/validator)", None),
}

def cmd_status(args):
    out = {"providers": PROVIDERS, "routing": {k: {"utama": v[0], "fallback": v[1]} for k, v in ROUTING.items()},
           "aturan": ["retry maks 1x", "fallback selalu berlabel", "cek biaya/kredit sebelum produksi massal",
                      "folder per episode", "identitas visual ke project memory",
                      "kegagalan dilaporkan, tidak diklaim selesai",
                      "publikasi/kredit wajib persetujuan pemilik"]}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if args.write:
        p = REPO / "docs/provider-status.json"
        p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
        print(f"# ditulis ke {p}", file=sys.stderr)
    return 0

def run_helper(cmd, retries=1):
    """Jalankan helper provider; maks 1 retry; kembalikan (ok, parsed, stderr)."""
    last = ""
    for attempt in range(retries + 1):
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        last = r.stderr.strip()
        if r.returncode == 0:
            try:
                return True, json.loads(r.stdout), last
            except json.JSONDecodeError:
                return True, {"text": r.stdout.strip()}, last
    return False, None, last

def cmd_run_test(args):
    outdir = Path(args.output_dir).expanduser()
    outdir.mkdir(parents=True, exist_ok=True)
    stages = []

    # Tahap 1: ide — Grok tidak tersedia (key ditolak) -> Groq fallback berlabel
    ok, data, err = run_helper([sys.executable, str(SKILLS/"groq-ai-connector/scripts/groq.py"),
                                "brainstorm-ideas", "--genre", "romance CEO drama keluarga revenge", "--count", "1"])
    stages.append({"tahap": "ide", "provider_utama": "Grok xAI",
                   "provider_dipakai": "Groq (fallback berlabel, BUKAN Grok)",
                   "alasan_fallback": "Grok key ditolak 'Incorrect API key', menunggu key benar",
                   "ok": ok, "model": (data or {}).get("model"), "usage": (data or {}).get("usage"),
                   "error": None if ok else err})
    if ok:
        (outdir/"01-ide-groq-fallback.json").write_text(json.dumps(data, ensure_ascii=False, indent=2))
    idea = (data or {}).get("text", "") if ok else ""
    brief = ("Drama China pendek vertikal 3 menit: " + (idea[:600] if idea else
             "CEO dingin jatuh cinta kepada gadis miskin, konflik keluarga, revenge."))

    # Tahap 2: naskah ringkas via Gemini
    ok2, data2, err2 = run_helper([sys.executable, str(SKILLS/"gemini-ai-connector/scripts/gemini.py"),
                                   "generate-dracin-script", brief + " Tulis ringkas: hook 5 detik, 3 babak, dialog kunci. Maks 250 kata."])
    stages.append({"tahap": "naskah", "provider_dipakai": "Google Gemini", "ok": ok2,
                   "model": (data2 or {}).get("model"), "usage": (data2 or {}).get("usage"),
                   "error": None if ok2 else err2})
    if ok2:
        (outdir/"02-naskah-gemini.json").write_text(json.dumps(data2, ensure_ascii=False, indent=2))
    script = (data2 or {}).get("text", "") if ok2 else brief

    # Tahap 3: storyboard ringkas via Gemini
    ok3, data3, err3 = run_helper([sys.executable, str(SKILLS/"gemini-ai-connector/scripts/gemini.py"),
                                   "create-storyboard", script[:1500] + " Buat storyboard ringkas 6 shot vertikal 9:16."])
    stages.append({"tahap": "storyboard", "provider_dipakai": "Google Gemini", "ok": ok3,
                   "model": (data3 or {}).get("model"), "usage": (data3 or {}).get("usage"),
                   "error": None if ok3 else err3})
    if ok3:
        (outdir/"03-storyboard-gemini.json").write_text(json.dumps(data3, ensure_ascii=False, indent=2))

    # Tahap 4: gambar adegan — Leonardo belum terhubung -> gambar Muse fallback berlabel
    imgs = sorted(outdir.glob("*.webp")) + sorted(outdir.glob("*.png")) + sorted(outdir.glob("*.jpg"))
    stages.append({"tahap": "gambar_adegan", "provider_utama": "Leonardo AI",
                   "provider_dipakai": "Generator gambar Muse (fallback berlabel)",
                   "alasan_fallback": "Leonardo prepared_not_tested, menunggu Production API Key + persetujuan kredit",
                   "ok": bool(imgs), "file": [str(p) for p in imgs],
                   "error": None if imgs else "belum ada gambar di folder output"})

    result = {"tes": "produksi drama pendek ide->gambar adegan", "stages": stages,
              "tahap_berikutnya_belum_dijalankan": ["video (Flow saldo 0)", "voice", "subtitle",
              "editor", "QC final", "persetujuan pemilik", "export"],
              "publikasi": "tidak dilakukan (wajib persetujuan pemilik)"}
    (outdir/"hasil-tes-orchestrator.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if all(s["ok"] for s in stages) else 1

# --- Multi-AI Provider Manager: automatic video provider switching ---
# Priority: 1 Flow/Veo, 2 Grok (official video API only), 3 Gemini/Veo
# (proven capability+quota only), 4 Leonardo (image; video if supported),
# 5 Groq (script/dialogue/prompt ONLY, never a video generator).
VIDEO_PRIORITY = [
    {"provider": "Google Flow/Veo", "priority": 1, "capability": "video",
     "capability_proven": True, "status": "Disconnected",
     "quota": {"remaining_credits_last_check": 0, "cost_per_shot_credits": 10,
               "checked": "21 Des 2026 (catatan saldo terakhir, tanpa browser)"},
     "estimated_cost": "10 kredit gratis/shot (Veo 3.1 Lite 9:16 8 dtk, terverifikasi)",
     "blocker": "saldo kredit habis (0), menunggu refresh harian terbukti terisi"},
    {"provider": "Grok xAI", "priority": 2, "capability": "video_if_official_api",
     "capability_proven": False, "status": "Error", "quota": None,
     "estimated_cost": "unknown (API berbayar, tidak diaktifkan tanpa persetujuan pemilik)",
     "blocker": "key ditolak 'Incorrect API key'; kemampuan video API resmi belum terbukti"},
    {"provider": "Gemini/Veo", "priority": 3, "capability": "video_if_capability_and_quota",
     "capability_proven": False, "status": "Connected", "quota": None,
     "estimated_cost": "unknown untuk video (teks/analisis gambar terbukti di free tier)",
     "blocker": "Gemini teks + analisis gambar terbukti; generasi video via API BELUM terbukti capability/quota-nya"},
    {"provider": "Leonardo AI", "priority": 4, "capability": "image_character_video_if_supported",
     "capability_proven": False, "status": "Disconnected", "quota": None,
     "estimated_cost": "unknown (kredit API berbayar, tanpa pembelian otomatis)",
     "blocker": "belum ada Production API Key; dukungan video belum terbukti"},
    {"provider": "Groq (BUKAN Grok)", "priority": 5, "capability": "script_dialogue_prompt_only",
     "capability_proven": True, "status": "Connected", "quota": None,
     "estimated_cost": "free tier teks (usage token tercatat per panggilan)",
     "blocker": "bukan video generator — hanya membantu script/dialog/prompt"},
]

QUEUE_FILE = REPO / "docs/video-job-queue.json"

def _load_queue():
    if QUEUE_FILE.exists():
        try:
            return json.loads(QUEUE_FILE.read_text())
        except json.JSONDecodeError:
            return []
    return []

def select_video_provider(task):
    """Pilih provider video berurutan; kembalikan keputusan + rantai alasan.
    Tidak pernah membeli kredit, tidak memakai API tidak resmi, generasi
    berbayar wajib persetujuan pemilik."""
    reasons, selected = [], None
    for p in VIDEO_PRIORITY:
        name = p["provider"]
        if p["capability"] == "script_dialogue_prompt_only":
            reasons.append({"provider": name, "keputusan": "bukan video generator",
                            "alasan": "Groq hanya script/dialog/prompt, tidak pernah ditandai video generator"})
            continue
        if not p["capability_proven"]:
            reasons.append({"provider": name, "keputusan": "dilewati", "alasan": p["blocker"]})
            continue
        quota = (p.get("quota") or {}).get("remaining_credits_last_check")
        if quota is not None and quota <= 0:
            reasons.append({"provider": name, "keputusan": "dilewati",
                            "alasan": f"kredit habis (saldo terakhir {quota}); {p['blocker']}"})
            continue
        selected = p
        reasons.append({"provider": name, "keputusan": "dipilih",
                        "alasan": "capability terbukti dan quota tersedia"})
        break
    decision = {
        "task": task,
        "primary_provider": VIDEO_PRIORITY[0]["provider"],
        "active_provider": selected["provider"] if selected else None,
        "fallback_order": [p["provider"] for p in VIDEO_PRIORITY],
        "switching_reasons": reasons,
        "preserve": {"character_identity": task.get("character_identity"),
                     "scene_continuity": task.get("scene_continuity"),
                     "duration_s": task.get("duration_s"),
                     "aspect_ratio": task.get("aspect_ratio"),
                     "quality": task.get("quality"),
                     "catatan": "dipertahankan sebisa provider terpilih mendukungnya"},
        "owner_approval_required_before_paid_generation": True,
        "auto_purchase_credits": False,
        "unofficial_api": False,
    }
    if selected is None:
        decision["job_status"] = "QUEUED"
        decision["queue_reason"] = "tidak ada provider video tersedia; tugas disimpan di antrean"
        queue = _load_queue()
        entry = {"job_id": f"video-{len(queue)+1:04d}", "status": "QUEUED",
                 "task": task, "switching_reasons": reasons,
                 "prompt_assist": "Groq/Gemini dapat menyiapkan prompt sambil menunggu provider video"}
        queue.append(entry)
        QUEUE_FILE.parent.mkdir(parents=True, exist_ok=True)
        QUEUE_FILE.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n")
        decision["queued_job"] = entry
    else:
        decision["job_status"] = "READY_PENDING_OWNER_APPROVAL"
    return decision

def cmd_select_video(args):
    task = {"project": args.project, "shot": args.shot, "prompt": args.prompt,
            "character_identity": args.character_identity,
            "scene_continuity": args.scene_continuity,
            "duration_s": args.duration, "aspect_ratio": args.aspect_ratio,
            "quality": args.quality}
    print(json.dumps(select_video_provider(task), ensure_ascii=False, indent=2))
    return 0

def simulate_failover():
    """SIMULATED: uji keputusan failover dengan provider pura-pura.
    BUKAN bukti nyata, tidak memanggil API, tidak mengubah antrean asli."""
    scenarios = [
        ("SIMULATED A: Flow pura-pura punya kredit",
         {"Google Flow/Veo": True, "Grok xAI": False, "Gemini/Veo": False, "Leonardo AI": False},
         "Google Flow/Veo"),
        ("SIMULATED B: Flow habis, Grok pura-pura tersedia",
         {"Google Flow/Veo": False, "Grok xAI": True, "Gemini/Veo": False, "Leonardo AI": False},
         "Grok xAI"),
        ("SIMULATED C: Flow+Grok gagal, Gemini/Veo pura-pura tersedia",
         {"Google Flow/Veo": False, "Grok xAI": False, "Gemini/Veo": True, "Leonardo AI": False},
         "Gemini/Veo"),
        ("SIMULATED D: hanya Leonardo pura-pura tersedia",
         {"Google Flow/Veo": False, "Grok xAI": False, "Gemini/Veo": False, "Leonardo AI": True},
         "Leonardo AI"),
        ("SIMULATED E: semua provider video pura-pura tidak tersedia",
         {"Google Flow/Veo": False, "Grok xAI": False, "Gemini/Veo": False, "Leonardo AI": False},
         None),
    ]
    results = []
    for name, fake_available, expected in scenarios:
        reasons, selected = [], None
        for p in VIDEO_PRIORITY:
            pname = p["provider"]
            if p["capability"] == "script_dialogue_prompt_only":
                reasons.append({"provider": pname, "keputusan": "SIMULATED bukan video generator"})
                continue
            if fake_available.get(pname):
                selected = pname
                reasons.append({"provider": pname, "keputusan": "SIMULATED dipilih (pura-pura tersedia)"})
                break
            reasons.append({"provider": pname, "keputusan": "SIMULATED dilewati (pura-pura tidak tersedia)"})
        results.append({
            "label": "SIMULATED", "scenario": name,
            "simulated_selected_provider": selected,
            "simulated_job_status": "SIMULATED_READY" if selected else "SIMULATED_QUEUED",
            "expected_provider": expected,
            "decision_correct": selected == expected,
            "switching_reasons": reasons,
            "note": "SIMULATED: keputusan switching saja; tidak ada API dipanggil, "
                    "tidak ada video dibuat, antrean asli tidak diubah",
        })
    return {"label": "SIMULATED",
            "warning": "SIMULATED — bukan pengujian nyata, jangan dicampur bukti nyata",
            "real_queue_unchanged": [j["job_id"] for j in _load_queue()],
            "all_decisions_correct": all(r["decision_correct"] for r in results),
            "scenarios": results}

def cmd_simulate_failover(args):
    out = simulate_failover()
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["all_decisions_correct"] else 1

def cmd_queue_list(args):
    print(json.dumps({"queue_file": str(QUEUE_FILE), "jobs": _load_queue()},
                     ensure_ascii=False, indent=2))
    return 0

def cmd_test_connections(args):
    """Tes koneksi hemat + label jujur. Grok tidak di-request ulang."""
    results = []
    for name, helper in [("Google Gemini", "gemini-ai-connector/scripts/gemini.py"),
                         ("Groq (BUKAN Grok)", "groq-ai-connector/scripts/groq.py"),
                         ("Leonardo AI", "leonardo-ai-connector/scripts/leonardo.py")]:
        ok, data, err = run_helper([sys.executable, str(SKILLS/helper), "test-connection"], retries=0)
        results.append({"provider": name, "label": "PASS" if ok else "BLOCKED",
                        "model": (data or {}).get("model"), "usage": (data or {}).get("usage"),
                        "error": None if ok else err[:300]})
    results.append({"provider": "Grok xAI", "label": "BLOCKED",
                    "error": "tidak di-request ulang: key tercatat ditolak 'Incorrect API key', menunggu key benar + persetujuan API berbayar"})
    results.append({"provider": "Google Flow/Veo", "label": "PARTIAL",
                    "error": "render terbukti sebelumnya (10 kredit/shot); saldo terakhir tercatat 0 kredit, tanpa cek browser pada tes ini"})
    out = {"connection_tests": results,
           "video_priority": VIDEO_PRIORITY,
           "primary_provider": VIDEO_PRIORITY[0]["provider"],
           "active_provider": None,
           "fallback_order": [p["provider"] for p in VIDEO_PRIORITY],
           "queued_jobs": _load_queue(), "failed_jobs": []}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if args.write:
        p = REPO / "docs/provider-status.json"
        status = {"providers": PROVIDERS, "video_provider_manager": out,
                  "routing": {k: {"utama": v[0], "fallback": v[1]} for k, v in ROUTING.items()}}
        p.write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
        print(f"# ditulis ke {p}", file=sys.stderr)
    return 0

def main():
    ap = argparse.ArgumentParser(description="Multi AI Orchestrator AI MAKER DRACIN STUDIO")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status", help="Status provider JSON (Connected/Disconnected/Error)")
    s.add_argument("--write", action="store_true", help="Tulis docs/provider-status.json di repo")
    s.set_defaults(fn=cmd_status)
    r = sub.add_parser("run-test", help="Tes produksi ide->naskah->storyboard->gambar")
    r.add_argument("--output-dir", required=True)
    r.set_defaults(fn=cmd_run_test)
    v = sub.add_parser("select-video", help="Pilih provider video berurutan / antrekan tugas")
    v.add_argument("--project", default="CEO Dingin Jatuh Cinta kepada Gadis Miskin")
    v.add_argument("--shot", default="shot-01")
    v.add_argument("--prompt", default="")
    v.add_argument("--character-identity", default="Lu Beichen + Lin Xiaoyu (anchor konsistensi paket produksi)")
    v.add_argument("--scene-continuity", default="gala keluarga Lu, hook 5 detik pertama")
    v.add_argument("--duration", type=int, default=8)
    v.add_argument("--aspect-ratio", default="9:16")
    v.add_argument("--quality", default="720x1280")
    v.set_defaults(fn=cmd_select_video)
    f = sub.add_parser("simulate-failover", help="SIMULATED: uji keputusan failover provider pura-pura (bukan bukti nyata)")
    f.set_defaults(fn=cmd_simulate_failover)
    q = sub.add_parser("queue-list", help="Daftar antrean tugas video")
    q.set_defaults(fn=cmd_queue_list)
    t = sub.add_parser("test-connections", help="Tes koneksi provider + label PASS/PARTIAL/BLOCKED")
    t.add_argument("--write", action="store_true", help="Tulis docs/provider-status.json di repo")
    t.set_defaults(fn=cmd_test_connections)
    args = ap.parse_args()
    return args.fn(args)

if __name__ == "__main__":
    sys.exit(main())
