import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from install import CLIENTS, SKILLS, install

ROOT = Path(__file__).resolve().parent


class SkillsTest(unittest.TestCase):
    def test_all_skill_examples_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "skill.hz"
            for skill in SKILLS:
                text = (ROOT / "skills" / skill / "SKILL.md").read_text()
                examples = re.findall(r"```haze\n(.*?)\n```", text, re.S)
                self.assertTrue(examples)
                for code in examples:
                    path.write_text(code, encoding="utf-8")
                    subprocess.run([os.environ.get("HAZE_BIN", "haze"), str(path)], check=True)

    def test_install_preserves_user_edits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for client in CLIENTS:
                install(root, client)
                install(root, client)
                target = root / CLIENTS[client] / "skills" / "haze-check" / "SKILL.md"
                target.write_text("custom")
                with self.assertRaises(ValueError):
                    install(root, client)
                self.assertEqual(target.read_text(), "custom")


if __name__ == "__main__":
    unittest.main()
