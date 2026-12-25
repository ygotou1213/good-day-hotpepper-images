"""tools/composite_check.py の今の合否の動きを固定する試験（2026-12-25。agent-ops ai-coding-rules 1.3）。作った画像だけを使う。"""
import os, subprocess, sys, tempfile, unittest
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import composite_check as cc  # noqa: E402

TOOL = os.path.join(ROOT, "tools", "composite_check.py")


def make(path, subject_gray, bg_gray, stripes=False):
    im = Image.new("RGB", (100, 100), (bg_gray,) * 3)
    d = ImageDraw.Draw(im)
    d.rectangle((40, 40, 60, 60), fill=(subject_gray,) * 3)
    if stripes:  # 人物の所だけ細かい縞（くっきり）
        for x in range(40, 61, 2):
            d.line((x, 40, x, 60), fill=(0, 0, 0))
    im.save(path)


def run(path):
    return subprocess.run([sys.executable, TOOL, path, "--subject", "42,42,58,58",
                           "--bg", "0,0,30,30", "--bg", "70,70,99,99"], capture_output=True, text=True)


class CompositeCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def test_box_parses_four_ints(self):
        self.assertEqual(cc.box("1,2,3,4"), (1, 2, 3, 4))
        with self.assertRaises(AssertionError):
            cc.box("1,2,3")

    def test_same_light_passes(self):
        p = os.path.join(self.tmp.name, "ok.png"); make(p, 120, 120)
        r = run(p)
        self.assertEqual(r.returncode, 0, r.stdout); self.assertIn("PASS", r.stdout)

    def test_brighter_subject_fails(self):
        p = os.path.join(self.tmp.name, "bright.png"); make(p, 200, 100)
        r = run(p)
        self.assertEqual(r.returncode, 1); self.assertIn("❌ 明るさ", r.stdout)

    def test_sharper_subject_fails(self):
        p = os.path.join(self.tmp.name, "sharp.png"); make(p, 120, 120, stripes=True)
        r = run(p)
        self.assertEqual(r.returncode, 1); self.assertIn("❌ くっきり", r.stdout)

    def test_needs_two_backgrounds(self):
        p = os.path.join(self.tmp.name, "x.png"); make(p, 120, 120)
        r = subprocess.run([sys.executable, TOOL, p, "--subject", "42,42,58,58", "--bg", "0,0,30,30"],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
