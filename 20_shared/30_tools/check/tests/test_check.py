"""test_check.py - tests for check.py on scratch skeletons built here; includes failing counterexamples.
Usage: python -m unittest discover -s 20_shared/30_tools/check/tests   (or pytest -p no:cacheprovider)
Exit codes: 0 all pass; 1 a test failed.
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check  # noqa: E402

PART = "---\ntype: Rule\ntitle: X\nstatus: draft\n---\n# X\n\n## Brief\n\n## Core\n\n## Reference\n"


def build(root, parts=28):
    (root / "START-HERE.md").write_text("# START\n[c](10_rulebook/charter.md)\n", encoding="utf-8")
    rb = root / "10_rulebook"
    (rb / "00_general").mkdir(parents=True)
    (rb / "charter.md").write_text("---\ntype: Charter\ntitle: C\nstatus: draft\n---\n# C\n", encoding="utf-8")
    for i in range(parts):
        (rb / "00_general" / f"p{i:02d}.md").write_text(PART, encoding="utf-8")


def run(root, *args):
    out = io.StringIO()
    with mock.patch.object(sys, "argv", ["check.py", "--root", str(root), *args]), contextlib.redirect_stdout(out):
        code = check.main()
    return code, out.getvalue()


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        build(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_skeleton_passes(self):
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        self.assertIn("[check] OK", out)

    def test_broken_link_fails(self):
        (self.root / "START-HERE.md").write_text("[x](missing.md)\n", encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("missing.md", out)

    def test_broken_html_href_fails(self):
        (self.root / "docs").mkdir()
        (self.root / "docs" / "index.html").write_text('<a href="https://x.invalid/">a</a><a href="gone.html">b</a>\n', encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("gone.html", out)
        self.assertNotIn("x.invalid", out)

    def test_external_and_placeholder_links_ignored(self):
        (self.root / "START-HERE.md").write_text("[a](https://x.invalid/) [b](#top) [c](<project>/a.md)\n", encoding="utf-8")
        self.assertEqual(run(self.root)[0], 0)

    def test_links_in_code_ignored(self):
        (self.root / "START-HERE.md").write_text("`[a](nope.md)`\n```\n[b](nope2.md)\n```\n", encoding="utf-8")
        self.assertEqual(run(self.root)[0], 0)

    def test_missing_front_matter_key_fails(self):
        (self.root / "10_rulebook" / "charter.md").write_text("---\ntype: Charter\ntitle: C\n---\n", encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("缺 status", out)

    def test_shared_md_checked_not_as_part(self):
        cards = self.root / "20_shared" / "20_work" / "cards"
        cards.mkdir(parents=True)
        (cards / "_template.md").write_text("---\ntype: Card\ntitle: T\nstatus: todo\n---\n## Goal\n", encoding="utf-8")
        self.assertEqual(run(self.root)[0], 0)
        (cards / "_template.md").write_text("## Goal\n", encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("_template.md 沒有 front matter", out)

    def test_card_header_placeholder_fails(self):
        cards = self.root / "20_shared" / "20_work" / "cards"
        cards.mkdir(parents=True)
        tpl = "---\ntype: Card\nid: <id>\ntitle: <title>\nstatus: todo\n---\n## Goal\n<1 line>\n"
        (cards / "_template.md").write_text(tpl, encoding="utf-8")
        (cards / "_template-lead.md").write_text(tpl, encoding="utf-8")
        self.assertEqual(run(self.root)[0], 0)
        (cards / "L0003_my-first.md").write_text(tpl, encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("L0003_my-first.md 檔頭還有佔位 <id>、<title>", out)
        filled = tpl.replace("<id>", "L0003").replace("<title>", "First")
        (cards / "L0003_my-first.md").write_text(filled, encoding="utf-8")
        self.assertEqual(run(self.root)[0], 0, "body placeholders are not checked")

    def test_part_section_order_fails(self):
        p = self.root / "10_rulebook" / "00_general" / "p00.md"
        p.write_text(PART.replace("## Core\n\n## Reference", "## Reference\n\n## Core"), encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("p00.md", out)

    def test_part_count_fails(self):
        (self.root / "10_rulebook" / "00_general" / "p27.md").unlink()
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("規章份數 27，應為 28", out)

    def test_root_not_found_stops(self):
        with tempfile.TemporaryDirectory() as other:
            code, out = run(Path(other))
        self.assertEqual(code, 2)
        self.assertIn("STOP", out)

    def test_fixed_values(self):
        self.assertEqual(check.PARTS, 28)
        self.assertEqual(check.REQUIRED_KEYS, ("type", "title", "status"))
        self.assertEqual(check.SECTIONS, ("Brief", "Core", "Reference"))
        self.assertEqual(check.HEADER_DIRS, ("10_rulebook", "20_shared"))
        self.assertEqual(check.CARDS_DIR, "20_shared/20_work/cards")
        self.assertEqual(check.TEMPLATE_PREFIX, "_template")


if __name__ == "__main__":
    unittest.main()
