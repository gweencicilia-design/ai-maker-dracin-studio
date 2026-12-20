import pathlib, re, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPECTED = ["dracin-boss-manager","dracin-project-memory","dracin-story-writer",
 "dracin-script-breakdown","dracin-character-consistency","dracin-scene-image-maker",
 "dracin-video-generator","dracin-voice-dubbing","dracin-subtitle-maker",
 "dracin-video-editor","dracin-quality-control","dracin-publishing-manager"]
SECTIONS = ["## Identitas","## Tujuan dan Tanggung Jawab","## Instruksi Kerja",
 "## Input","## Output","## Workflow","## Hubungan dengan Skill Lain",
 "## Error Handling","## Testing Instructions"]

class TestStructure(unittest.TestCase):
    def test_top_level(self):
        for p in ["README.md","LICENSE",".gitignore","docs","skills","workflow",
                  "integrations","examples","tests","research"]:
            self.assertTrue((ROOT/p).exists(), p)
    def test_docs(self):
        for p in ["instalasi","penggunaan","workflow","integrasi","pengujian"]:
            self.assertTrue((ROOT/"docs"/f"{p}.md").exists(), p)

class TestSkills(unittest.TestCase):
    def test_twelve_skills_valid(self):
        found = sorted(d.name for d in (ROOT/"skills").iterdir() if d.is_dir())
        # 12 skill inti + skill konektor tambahan yang sah
        self.assertEqual(found, sorted(EXPECTED + ["grok-ai-connector", "gemini-ai-connector", "groq-ai-connector", "leonardo-ai-connector", "dracin-multi-ai-orchestrator", "dracin-kaggle-research"]))
        for name in EXPECTED + ["grok-ai-connector", "gemini-ai-connector", "groq-ai-connector", "leonardo-ai-connector", "dracin-multi-ai-orchestrator", "dracin-kaggle-research"]:
            text = (ROOT/"skills"/name/"SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), name)
            fm = text.split("---", 2)[1]
            self.assertIn(f"name: {name}", fm)
            self.assertRegex(fm, r"description: .+")
            self.assertRegex(fm, r"version: \d+\.\d+\.\d+")
            for s in SECTIONS:
                self.assertIn(s, text, f"{name} missing {s}")
            for ref in re.findall(r"`(dracin-[a-z-]+)`", text):
                self.assertIn(ref, EXPECTED + ["dracin-multi-ai-orchestrator", "dracin-kaggle-research"], f"{name} -> {ref} tidak valid")
            self.assertIn("Anti-klaim-simulasi", text)

class TestNoSecrets(unittest.TestCase):
    PATTERNS = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}",
                r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
                r"(?i)(api[_-]?key|password|token)\s*[:=]\s*['\"][^'\"]{8,}['\"]"]
    def test_no_secrets_in_repo(self):
        for f in ROOT.rglob("*"):
            if f.is_file() and ".git" not in f.parts and f.suffix in {".md",".py",".json",".txt",""}:
                text = f.read_text(encoding="utf-8", errors="ignore")
                for pat in self.PATTERNS:
                    self.assertIsNone(re.search(pat, text), f"{f}: {pat}")

if __name__ == "__main__":
    unittest.main()
