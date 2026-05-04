import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LINTER_PATH = ROOT / "skill" / "taste-os" / "scripts" / "lint_taste_os.py"


def load_linter():
    spec = importlib.util.spec_from_file_location("lint_taste_os", LINTER_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class TasteOSLintTests(unittest.TestCase):
    def test_public_template_passes(self):
        linter = load_linter()
        skill_root = ROOT / "skill" / "taste-os"
        self.assertEqual(linter.main(["lint_taste_os.py", str(skill_root)]), 0)

    def test_valid_fixture_passes(self):
        linter = load_linter()
        fixture = ROOT / "tests" / "fixtures" / "valid-skill"
        self.assertEqual(linter.main(["lint_taste_os.py", str(fixture)]), 0)

    def test_invalid_fixture_fails(self):
        linter = load_linter()
        fixture = ROOT / "tests" / "fixtures" / "invalid-skill"
        self.assertEqual(linter.main(["lint_taste_os.py", str(fixture)]), 1)


if __name__ == "__main__":
    unittest.main()
