import pathlib, shutil, subprocess, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from integrations import gemini, grok, groq, leonardo_ai
from integrations.ai_voice import VoiceBackendMissing, synthesize_narration
from integrations.google_flow_veo import FlowRenderPlan, FlowShotPackage

class TestStubsHonest(unittest.TestCase):
    def test_leonardo_not_connected(self):
        self.assertEqual(leonardo_ai.STATUS, "manual_workflow_only")
        with self.assertRaises(leonardo_ai.NotConnectedError):
            leonardo_ai.generate("prompt")
    def test_grok_not_connected(self):
        self.assertEqual(grok.STATUS, "key_rejected_waiting_new_key")
        with self.assertRaises(grok.NotConnectedError):
            grok.generate("prompt")
    def test_gemini_connected_tested_pass(self):
        self.assertEqual(gemini.STATUS, "connected_tested_pass")
        self.assertEqual(gemini.DEFAULT_MODEL, "gemini-3.5-flash-lite")
        with self.assertRaises(gemini.NotConnectedError):
            gemini.generate("prompt")
    def test_groq_connected_tested_pass(self):
        self.assertEqual(groq.STATUS, "connected_tested_pass")
        self.assertEqual(groq.DEFAULT_MODEL, "qwen/qwen3.8-27b")
        with self.assertRaises(groq.NotConnectedError):
            groq.generate("prompt")
    def test_voice_requires_backend(self):
        with self.assertRaises(VoiceBackendMissing):
            synthesize_narration("Halo", "/tmp/x.mp3")
    def test_flow_plan_records_only_actual_results(self):
        plan = FlowRenderPlan("CEO Dingin",
                              [FlowShotPackage(1, "prompt satu"),
                               FlowShotPackage(2, "prompt dua")])
        self.assertEqual(plan.estimated_credits, 20)
        self.assertEqual(plan.shots[0].status, "Waiting")
        plan.record_result(1, ok=True, output_file="shot-01.mp4", credits_used=10)
        plan.record_result(2, ok=False, failure_message="audio gagal", credits_used=0)
        self.assertEqual((plan.shots[0].status, plan.shots[1].status),
                         ("Rendered", "Failed"))

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                     "ffmpeg tidak tersedia")
class TestFFmpegAdapter(unittest.TestCase):
    def test_normalize_synthetic_clip(self):
        from integrations.ffmpeg_adapter import normalize_vertical, probe
        with tempfile.TemporaryDirectory() as td:
            src = pathlib.Path(td)/"src.mp4"; dst = pathlib.Path(td)/"out.mp4"
            subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi",
                            "-i","testsrc=size=640x360:rate=10:duration=1",
                            "-f","lavfi","-i","sine=frequency=440:duration=1",
                            "-shortest","-c:v","libx264","-pix_fmt","yuv420p",
                            "-c:a","aac",str(src)], check=True)
            normalize_vertical(src, dst)
            info = probe(dst)
            self.assertEqual((info["width"], info["height"]), (720, 1280))
            self.assertTrue(info["has_audio"])
            self.assertAlmostEqual(info["duration"], 1.0, delta=0.3)

if __name__ == "__main__":
    unittest.main()
