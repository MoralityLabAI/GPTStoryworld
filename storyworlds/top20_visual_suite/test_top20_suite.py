import json
import pathlib
import re
import sys
import unittest

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
SUITE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
import sweepweave_validator as sv


class TestTop20VisualSuite(unittest.TestCase):
    def _parse_catalog(self):
        txt = (SUITE_DIR / "catalog.mjs").read_text(encoding="utf-8")
        ids = re.findall(r'^\s*id:\s*"([^"]+)"', txt, re.M)
        paths = re.findall(r'^\s*jsonPath:\s*"([^"]+)"', txt, re.M)
        styles = re.findall(r'^\s*styleId:\s*"([^"]+)"', txt, re.M)
        families = re.findall(r'^\s*styleFamily:\s*"([^"]+)"', txt, re.M)
        assets = re.findall(r'^\s*artAsset:\s*"([^"]+)"', txt, re.M)
        return ids, paths, styles, families, assets

    def test_catalog_has_20_unique_worlds_and_20_unique_styles(self):
        ids, paths, styles, families, assets = self._parse_catalog()
        self.assertEqual(len(ids), 20)
        self.assertEqual(len(set(ids)), 20)
        self.assertEqual(len(paths), 20)
        self.assertEqual(len(styles), 20)
        self.assertEqual(len(set(styles)), 20)
        self.assertEqual(len(families), 20)
        self.assertEqual(len(assets), 6)

        # Every styleId must be implemented in renderers/*.mjs
        renderer_src = "\n".join(
            p.read_text(encoding="utf-8")
            for p in (SUITE_DIR / "renderers").glob("*.mjs")
        )
        for sid in styles:
            self.assertIn(f"{sid}(", renderer_src, f"Renderer missing for styleId={sid}")

    def test_prerendered_webp_assets_valid(self):
        _, _, _, _, assets = self._parse_catalog()
        for rel in assets:
            p = (SUITE_DIR / rel).resolve()
            self.assertTrue(p.exists(), f"Missing art asset: {p}")
            self.assertGreater(p.stat().st_size, 20_000, f"Art asset suspiciously small: {p}")
            with Image.open(p) as im:
                self.assertEqual(im.size, (1280, 720), f"Unexpected art dimensions for {p.name}")

    def test_all_20_storyworlds_exist_and_pass_sweepweave_validator(self):
        ids, paths, _, _, _ = self._parse_catalog()
        for wid, rel in zip(ids, paths):
            p = (SUITE_DIR / rel).resolve()
            self.assertTrue(p.exists(), f"Missing JSON for {wid}: {p}")
            errs = sv.validate_storyworld(str(p))
            self.assertEqual(len(errs), 0, f"{wid} failed SweepWeave validator with {len(errs)} errors: {errs[:3]}")
            data = json.loads(p.read_text(encoding="utf-8"))
            self.assertGreater(len(data.get("encounters", [])), 0, f"{wid} has 0 encounters")


if __name__ == "__main__":
    unittest.main()
