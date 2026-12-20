#!/usr/bin/env python3
"""Jalankan semua pengujian repo dan laporkan PASS/FAIL per kelompok."""
import pathlib, sys, unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

GROUPS = {
    "Struktur folder": "tests.test_skills.TestStructure",
    "Validasi 12 SKILL.md + hubungan antar-skill": "tests.test_skills.TestSkills",
    "Pemindaian rahasia (API key/token/password)": "tests.test_skills.TestNoSecrets",
    "Mesin workflow (transisi/dependensi/bukti/revisi/self-approval/gerbang)":
        "tests.test_workflow",
    "Integrasi (stub jujur, Flow plan, voice, FFmpeg nyata)":
        "tests.test_integrations",
    "Simulasi tugas 12 skill + konsistensi antar-skill (data proyek asli)":
        "tests.test_skill_simulations",
}

def main() -> int:
    loader = unittest.TestLoader()
    failed = 0
    for label, name in GROUPS.items():
        suite = loader.loadTestsFromName(name)
        result = unittest.TextTestRunner(verbosity=0).run(suite)
        ok = result.wasSuccessful()
        failed += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'}  {label} "
              f"({result.testsRun} tes, {len(result.failures)} gagal, "
              f"{len(result.errors)} error, {len(result.skipped)} dilewati)")
    print(f"\nHasil: {len(GROUPS)-failed}/{len(GROUPS)} kelompok PASS")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
