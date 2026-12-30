"""Verify the Livewire reference remains usable when installing one skill."""
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "skills"
GUIDE = Path("references/livewire-4.md")
STANDALONE = ("audit", "migrate", "modern", "refactor", "review", "test")


class LivewirePackagingTest(unittest.TestCase):
    def test_standalone_guides_match_modern(self):
        canonical = (SKILLS / "laravel-quality-modern" / GUIDE).read_bytes()
        self.assertTrue(canonical.strip())

        for name in STANDALONE:
            with self.subTest(skill=name):
                folder = SKILLS / f"laravel-quality-{name}"
                guide = folder / GUIDE
                self.assertIn(folder.resolve(), guide.resolve().parents)
                self.assertEqual(guide.read_bytes(), canonical)
                self.assertIn(f"]({GUIDE.as_posix()})", (folder / "SKILL.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
