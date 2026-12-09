import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import audit_gemini_skills as ags


class TestGeminiSkills(unittest.TestCase):
    def test_audit_passes_cleanly(self):
        res = ags.audit()
        self.assertTrue(res["ok"], f"Gemini skills audit failed: {res['errors']}")
        self.assertEqual(res["skill_count"], 5)


if __name__ == "__main__":
    unittest.main()
