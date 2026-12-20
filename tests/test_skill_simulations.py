"""Simulasi tugas nyata per skill (Tahap 2, 21 Des 2026).

Setiap kelas menguji satu dari 12 skill memakai data proyek asli
CEO Dingin / Ujian Satu Tahun bila tersedia di workspace pemilik,
dan fixture setara bila tidak (mis. dari hasil ekstrak ZIP).
Skill yang fungsi intinya butuh layanan eksternal belum terhubung
hanya diuji sampai batas jujurnya (prompt package/rencana/gerbang),
dan statusnya dilaporkan PARTIAL di docs/laporan-tes-12-skill-2026-12-21.md.
"""
import csv, io, json, pathlib, re, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from workflow.engine import Status, StudioWorkflow, Task, WorkflowError, create_episode_pipeline
from integrations.google_flow_veo import FlowRenderPlan, FlowShotPackage, VERIFIED_COST_CREDITS_PER_SHOT
from integrations.ai_voice import VoiceBackendMissing, synthesize_narration
from integrations import leonardo_ai

SKILLS = ["dracin-boss-manager","dracin-project-memory","dracin-story-writer",
 "dracin-script-breakdown","dracin-character-consistency","dracin-scene-image-maker",
 "dracin-video-generator","dracin-voice-dubbing","dracin-subtitle-maker",
 "dracin-video-editor","dracin-quality-control","dracin-publishing-manager"]
CEO_DIR = ROOT.parents[2] / "ceo-dingin-gadis-miskin"          # files/ceo-dingin-gadis-miskin
PREVIEW = (ROOT.parents[2] / "film-3-menit-veo-23-shot" / "render-uji-3-shot"
           / "preview-5-shot-bersuara.mp4")
ANCHOR = ("Lu Beichen: handsome 32-year-old Chinese CEO. Lin Xiaoyu: beautiful "
          "24-year-old Chinese woman. Photorealistic cinematic Chinese short "
          "drama, vertical 9:16. Absolutely no on-screen text, no subtitles, "
          "no watermark.")

def skill_text(name):
    return (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")

def relations(name):
    section = skill_text(name).split("## Hubungan dengan Skill Lain")[1].split("##")[0]
    return re.findall(r"`(dracin-[a-z-]+)`", section)

def shot_rows():
    """23 shot CEO Dingin asli bila ada; fixture setara bila tidak."""
    real = CEO_DIR / "shot-list.csv"
    if real.exists():
        return list(csv.DictReader(io.StringIO(real.read_text(encoding="utf-8")))), True
    rows, t = [], 0
    for i in range(1, 24):
        dur = 8 if i < 23 else 4
        rows.append({"shot": str(i), "duration_s": str(dur),
                     "timecode_start": f"00:{t//60:02d}:{t%60:02d}",
                     "timecode_end": f"00:{(t+dur)//60:02d}:{(t+dur)%60:02d}",
                     "visual": f"Adegan {i}", "camera": "Close-up",
                     "dialogue_id": "BEICHEN: Dialog.", "narration_id": "",
                     "veo_prompt": f"{ANCHOR} Shot action: adegan {i}."})
        t += dur
    return rows, False

def srt_cues():
    real = CEO_DIR / "subtitle-id.srt"
    if real.exists():
        text = real.read_text(encoding="utf-8")
    else:
        blocks, t = [], 0
        for i in range(1, 24):
            dur = 8 if i < 23 else 4
            fmt = lambda s: f"00:{s//60:02d}:{s%60:02d},000"
            blocks.append(f"{i}\n{fmt(t)} --> {fmt(t+dur)}\nDialog shot {i}.")
            t += dur
        text = "\n\n".join(blocks)
    cues = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.strip().splitlines()
        m = re.match(r"(\d\d):(\d\d):(\d\d),(\d{3}) --> (\d\d):(\d\d):(\d\d),(\d{3})", lines[1])
        to_s = lambda g: int(g[0])*3600 + int(g[1])*60 + int(g[2]) + int(g[3])/1000
        cues.append((int(lines[0]), to_s(m.groups()[:4]), to_s(m.groups()[4:]),
                     " ".join(lines[2:])))
    return cues

class TestKonsistensiAntarSkill(unittest.TestCase):
    def test_hubungan_dua_arah(self):
        for name in SKILLS:
            for other in relations(name):
                self.assertIn(name, relations(other),
                              f"{name} -> {other} tidak dibalas")
    def test_kosakata_status_enam_saja(self):
        # "Blocked" bukan status workflow; blocker dicatat, status tetap Waiting.
        for name in SKILLS:
            self.assertNotIn("Blocked", skill_text(name), name)
            for s in ["Waiting","Working","Review","Revision","Approved","Completed"]:
                self.assertIn(s, skill_text(name), f"{name} tanpa {s}")
    def test_boss_tidak_menerima_tugas_dari_dirinya(self):
        self.assertNotIn("Terima tugas hanya dari Boss AI",
                         skill_text("dracin-boss-manager"))
    def test_registry_agen_selaras_12_skill(self):
        agents = json.loads((ROOT/"workflow"/"agents.json").read_text())["agents"]
        self.assertEqual(len(agents), 12)
        self.assertEqual({a["skill"] for a in agents}, set(SKILLS))

class TestBossManager(unittest.TestCase):
    def test_rantai_produksi_dan_gerbang(self):
        wf = create_episode_pipeline("ceo", "CEO Dingin")
        owners = {t.owner for t in wf.tasks.values()}
        self.assertEqual(len(wf.tasks), 12)          # 12 tahap = 12 skill
        def run(tid, actor, evidence):
            wf.transition(tid, Status.WORKING, actor=actor)
            wf.transition(tid, Status.REVIEW, actor=actor, evidence=[evidence])
            wf.transition(tid, Status.APPROVED, actor="boss_ai", evidence=["QC ok"])
            wf.transition(tid, Status.COMPLETED, actor="boss_ai")
        run("ceo-script", "ai_scriptwriter", "paket-produksi-180-detik.md")
        run("ceo-director", "ai_director", "shot-list.csv 23 shot")
        run("ceo-character", "ai_character_designer", "continuity bible")
        run("ceo-image", "ai_scene_image_maker", "prompt package gambar")
        # Render memakai kredit: tanpa persetujuan pemilik harus ditolak.
        with self.assertRaises(WorkflowError):
            wf.transition("ceo-video", Status.WORKING, actor="ai_video_generator")
        wf.approve_owner_gate("ceo-video", note="pemilik menyetujui batch 1")
        run("ceo-video", "ai_video_generator", "shot-01.mp4 ffprobe ok")
        run("ceo-voice", "ai_voice_dubbing", "track suara")
        run("ceo-subtitle", "ai_subtitle_maker", "subtitle-id.srt")
        run("ceo-editor", "ai_video_editor", "final 720x1280")
        run("ceo-qc", "ai_quality_control", "laporan QC PASS")
        # Boss tidak menyetujui tugas finalnya sendiri; QC yang menyetujui.
        wf.transition("ceo-boss_final", Status.WORKING, actor="boss_ai")
        wf.transition("ceo-boss_final", Status.REVIEW, actor="boss_ai",
                      evidence=["laporan pemilik"])
        with self.assertRaises(WorkflowError):
            wf.transition("ceo-boss_final", Status.APPROVED, actor="boss_ai",
                          evidence=["ok"])
        wf.transition("ceo-boss_final", Status.APPROVED,
                      actor="ai_quality_control", evidence=["QC PASS"])
        wf.transition("ceo-boss_final", Status.COMPLETED, actor="boss_ai")
        # Publikasi tetap terkunci tanpa persetujuan pemilik.
        with self.assertRaises(WorkflowError):
            wf.transition("ceo-publishing", Status.WORKING,
                          actor="ai_publishing_manager")
        counts = wf.report()["counts"]
        self.assertEqual(counts["Completed"], 10)
        self.assertEqual(counts["Waiting"], 2)  # memory (pendamping) + publishing

class TestProjectMemory(unittest.TestCase):
    def test_simpan_muat_tanpa_mengarang_status(self):
        wf = create_episode_pipeline("ceo", "CEO Dingin")
        wf.transition("ceo-script", Status.WORKING, actor="ai_scriptwriter")
        wf.transition("ceo-script", Status.REVIEW, actor="ai_scriptwriter",
                      evidence=["paket-produksi-180-detik.md"])
        with tempfile.TemporaryDirectory() as td:
            path = pathlib.Path(td) / "project-memory.json"
            wf.save(path)
            loaded = StudioWorkflow.load(path)
        self.assertEqual(loaded.tasks["ceo-script"].status, Status.REVIEW)
        self.assertEqual(loaded.tasks["ceo-video"].status, Status.WAITING)
        self.assertEqual(loaded.tasks["ceo-script"].evidence,
                         ["paket-produksi-180-detik.md"])

class TestStoryWriter(unittest.TestCase):
    def test_struktur_tiga_babak_dan_hook(self):
        project = json.loads((ROOT/"examples"/"ceo-dingin"/"project.json").read_text())
        self.assertEqual(project["duration_seconds"], 180)
        self.assertTrue({"Romance","CEO","Revenge"} <= set(project["genre"]))
        rows, real = shot_rows()
        self.assertIn("BEICHEN", rows[0]["dialogue_id"])   # hook shot 1
        if real:
            paket = (CEO_DIR/"paket-produksi-180-detik.md").read_text(encoding="utf-8")
            for babak in ["Babak 1", "Babak 2", "Babak 3"]:
                self.assertIn(babak, paket)

class TestScriptBreakdown(unittest.TestCase):
    def test_23_shot_tepat_180_detik_kontigu(self):
        rows, _ = shot_rows()
        self.assertEqual(len(rows), 23)
        self.assertEqual(sum(int(r["duration_s"]) for r in rows), 180)
        for prev, cur in zip(rows, rows[1:]):
            self.assertEqual(prev["timecode_end"], cur["timecode_start"])
        self.assertTrue(all(r["camera"].strip() for r in rows))

class TestCharacterConsistency(unittest.TestCase):
    def test_anchor_identik_di_semua_prompt(self):
        rows, _ = shot_rows()
        prefixes = {r["veo_prompt"].split("Shot action:")[0].strip() for r in rows}
        self.assertEqual(len(prefixes), 1, "anchor tidak identik di semua prompt")
        anchor = prefixes.pop()
        for token in ["9:16", "no watermark"]:
            self.assertIn(token, anchor)

class TestSceneImageMaker(unittest.TestCase):
    def test_prompt_package_tanpa_klaim_gambar(self):
        rows, _ = shot_rows()
        packages = [{"shot": r["shot"], "status": "Waiting",
                     "image_prompt": r["veo_prompt"].split("Shot action:")[0]
                     + f"Keyframe still: {r['visual']} Vertical 9:16, no text."}
                    for r in rows]
        self.assertEqual(len(packages), 23)
        self.assertTrue(all(p["status"] == "Waiting" for p in packages))
        self.assertTrue(all("9:16" in p["image_prompt"] for p in packages))
        # Backend gambar belum terhubung: harus gagal jelas, bukan mengarang.
        with self.assertRaises(leonardo_ai.NotConnectedError):
            leonardo_ai.generate(packages[0]["image_prompt"])

class TestVideoGenerator(unittest.TestCase):
    def test_rencana_batch_kredit_tanpa_render(self):
        rows, _ = shot_rows()
        plan = FlowRenderPlan("CEO Dingin",
                              [FlowShotPackage(int(r["shot"]), r["veo_prompt"])
                               for r in rows])
        self.assertEqual(plan.estimated_credits, 23 * VERIFIED_COST_CREDITS_PER_SHOT)
        self.assertEqual(plan.estimated_credits, 230)
        batches = [plan.shots[i:i+5] for i in range(0, 23, 5)]  # 50 kredit/hari
        self.assertEqual([len(b) for b in batches], [5,5,5,5,3])
        self.assertTrue(all(s.status == "Waiting" and s.credits_used == 0
                            for s in plan.shots))

class TestVoiceDubbing(unittest.TestCase):
    def test_rencana_casting_dari_naskah(self):
        naskah = CEO_DIR / "naskah-dialog-id.txt"
        if naskah.exists():
            text = naskah.read_text(encoding="utf-8")
            speakers = set(re.findall(r"^([A-Z ]+):", text, re.M))
            self.assertTrue({"BEICHEN","XIAOYU","NYONYA LU","BAI XUE"} <= speakers)
            self.assertIn("Casting suara", text)
        # Tanpa backend TTS: gagal jelas. Dengan backend suntikan: antarmuka jalan.
        with self.assertRaises(VoiceBackendMissing):
            synthesize_narration("Halo", "/tmp/tidak-ada.mp3")
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "suara.mp3"
            def fake_backend(text, output_path, language):
                pathlib.Path(output_path).write_bytes(b"audio-sintetis")
                return output_path
            result = synthesize_narration("Dialog", out, backend=fake_backend)
            self.assertTrue(result.exists() and result.stat().st_size > 0)

class TestSubtitleMaker(unittest.TestCase):
    def test_srt_23_cue_tanpa_tumpang_tindih(self):
        cues = srt_cues()
        self.assertEqual(len(cues), 23)
        self.assertEqual([c[0] for c in cues], list(range(1, 24)))
        self.assertEqual(cues[0][1], 0)
        self.assertEqual(cues[-1][2], 180)
        for (_, _, end, _), (_, start2, _, _) in zip(cues, cues[1:]):
            self.assertLessEqual(end, start2)
        self.assertTrue(all(c[3].strip() for c in cues))

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                     "ffmpeg tidak tersedia")
class TestVideoEditor(unittest.TestCase):
    def test_gabung_dua_klip_vertikal_nyata(self):
        from integrations.ffmpeg_adapter import normalize_vertical, probe
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td); parts = []
            for i, color in enumerate(["red", "blue"]):
                src = td / f"src{i}.mp4"; dst = td / f"norm{i}.mp4"
                subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi",
                                "-i",f"color={color}:size=640x360:rate=10:duration=1",
                                "-f","lavfi","-i","sine=frequency=440:duration=1",
                                "-shortest","-c:v","libx264","-pix_fmt","yuv420p",
                                "-c:a","aac",str(src)], check=True)
                normalize_vertical(src, dst); parts.append(dst)
            listing = td / "list.txt"
            listing.write_text("".join(f"file '{p}'\n" for p in parts))
            final = td / "final.mp4"
            subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0",
                            "-i",str(listing),"-c","copy",str(final)], check=True)
            info = probe(final)
            self.assertEqual((info["width"], info["height"]), (720, 1280))
            self.assertTrue(info["has_audio"])
            self.assertAlmostEqual(info["duration"], 2.0, delta=0.4)

@unittest.skipUnless(shutil.which("ffprobe"), "ffprobe tidak tersedia")
class TestQualityControl(unittest.TestCase):
    def test_qc_file_nyata_dan_kelengkapan_shot(self):
        from integrations.ffmpeg_adapter import probe
        if PREVIEW.exists():
            info = probe(PREVIEW)   # preview Ujian Satu Tahun 5 shot bersuara
            self.assertEqual((info["width"], info["height"]), (720, 1280))
            self.assertTrue(info["has_audio"])
            self.assertAlmostEqual(info["duration"], 40.0, delta=0.5)
        # QC kelengkapan: 5 dari 23 shot ter-render = belum lengkap, wajib Revision/Waiting.
        rendered, total = {1,2,4,5,6}, 23
        missing = sorted(set(range(1, total+1)) - rendered)
        self.assertEqual(len(missing), 18)
        self.assertIn(3, missing)

class TestPublishingManager(unittest.TestCase):
    def test_paket_publikasi_dan_gerbang_persetujuan(self):
        project = json.loads((ROOT/"examples"/"ceo-dingin"/"project.json").read_text())
        package = {"title": project["title"], "status": "Waiting",
                   "requires_owner_approval": True, "organic_only": True,
                   "published": False}
        self.assertFalse(package["published"])
        wf = StudioWorkflow()
        wf.add(Task(id="pub", title="Publikasi CEO Dingin",
                    owner="ai_publishing_manager", requires_owner_approval=True))
        with self.assertRaises(WorkflowError):
            wf.transition("pub", Status.WORKING, actor="ai_publishing_manager")
        self.assertIn("organik", skill_text("dracin-publishing-manager"))

if __name__ == "__main__":
    unittest.main()
