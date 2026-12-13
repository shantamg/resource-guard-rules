import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
BLOCK = (ROOT / "rule-block.md").read_text().strip()
BEGIN, *_, END = BLOCK.splitlines()
TARGETS = (".claude/CLAUDE.md", ".codex/AGENTS.md")


class AddRulesTest(unittest.TestCase):
    def run_installer(self, home, payload):
        return subprocess.run(
            [sys.executable, ROOT / "add-rules.py"],
            input=payload, text=True, capture_output=True,
            env={**os.environ, "HOME": home},
        )

    def test_rejects_invalid_blocks_without_touching_files(self):
        cases = {
            "empty": "",
            "marker-less": "not rules",
            "begin only": BEGIN,
            "end only": END,
            "two blocks": f"{BLOCK}\n{BLOCK}\n",
            "duplicate begin": f"{BEGIN}\n{BLOCK}",
            "duplicate end": f"{BLOCK}\n{END}",
            "reverse order": f"{END}\n{BEGIN}",
            "leading text": f"extra\n{BLOCK}",
            "trailing text": f"{BLOCK}\nextra",
        }
        for name, payload in cases.items():
            with self.subTest(name=name):
                home = tempfile.mkdtemp()
                for target in TARGETS:
                    path = Path(home) / target
                    path.parent.mkdir()
                    path.write_text("existing rules\n")
                result = self.run_installer(home, payload)
                for target in TARGETS:
                    path = Path(home) / target
                    with self.subTest(target=target):
                        self.assertEqual(path.read_text(), "existing rules\n")
                        self.assertFalse(path.with_name(path.name + ".before-resource-gate").exists())
                self.assertEqual(result.returncode, 1)
                self.assertIn("nothing changed", result.stderr)

    def test_accepts_one_block_with_surrounding_whitespace(self):
        home = tempfile.mkdtemp()
        for target in TARGETS:
            (Path(home) / target).parent.mkdir()
        result = self.run_installer(home, f" \n{BLOCK}\n\t")
        self.assertEqual(result.returncode, 0, result.stderr)
        for target in TARGETS:
            self.assertEqual((Path(home) / target).read_text(), BLOCK + "\n")
