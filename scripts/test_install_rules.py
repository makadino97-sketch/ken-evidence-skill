import tempfile
from pathlib import Path
import unittest
from install_rules import apply_rules, START, END
class InstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1])
        self.p=Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def test_preview(self):
        self.assertEqual(apply_rules(self.p,"codex","vi")["state"],"preview")
        self.assertFalse((self.p/"AGENTS.md").exists())
    def test_new_file_and_idempotence(self):
        self.assertEqual(apply_rules(self.p,"claude","en",True)["state"],"applied")
        path=self.p/"CLAUDE.md"
        self.assertEqual(path.read_text(encoding="utf-8").count(START),1)
        self.assertEqual(apply_rules(self.p,"claude","en",True)["state"],"unchanged")
    def test_preserve_and_backup(self):
        p=self.p/"AGENTS.md"; p.write_bytes(b"Existing safety rules.\r\n")
        r=apply_rules(self.p,"codex","vi",True)
        self.assertEqual(Path(r["backup"]).read_bytes(),b"Existing safety rules.\r\n")
        self.assertTrue(p.read_bytes().startswith(b"Existing safety rules.\r\n"))
    def test_marker_replace(self):
        apply_rules(self.p,"gemini","vi",True)
        apply_rules(self.p,"gemini","en",True)
        t=(self.p/"GEMINI.md").read_text(encoding="utf-8")
        self.assertEqual(t.count(START),1);self.assertEqual(t.count(END),1)
        self.assertIn("Author:",t)
    def test_bad_marker(self):
        p=self.p/"AGENTS.md";p.write_text(START,encoding="utf-8")
        with self.assertRaises(ValueError): apply_rules(self.p,"codex","vi",True)
        self.assertEqual(p.read_text(encoding="utf-8"),START)
if __name__=="__main__": unittest.main()
