"""tools/patch.py の試験。多角形の外の画素が1つも変わらないことを固定する。"""
import os, sys, unittest
from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import patch  # noqa: E402


class Patch(unittest.TestCase):
    def setUp(self):
        self.src = Image.effect_noise((300, 300), 60).convert("RGB")

    def test_only_inside_changes(self):
        lay = patch.layer(self.src, Image.new("RGB", (patch.SIZE, patch.SIZE), (255, 0, 0)), (100, 100, 200, 200))
        out = Image.composite(lay, self.src, patch.mask(self.src.size, [(130, 130), (170, 130), (170, 170), (130, 170)], 3))
        self.assertEqual(out.getpixel((150, 150)), (255, 0, 0))
        diff = ImageChops.difference(out, self.src).getbbox()
        self.assertGreaterEqual(min(diff[:2]), 110)
        self.assertLessEqual(max(diff[2:]), 190)

    def test_drift(self):
        moved = ImageChops.offset(self.src, 2, 1)
        self.assertEqual(patch.drift(self.src, moved, (100, 100, 200, 200)), (2, 1))
        self.assertEqual(patch.drift(self.src, self.src, (100, 100, 200, 200)), (0, 0))

    def test_crop_size(self):
        self.assertEqual(patch.crop(self.src, (50, 50, 150, 150), [(80, 80), (120, 80), (100, 120)]).size, (patch.SIZE, patch.SIZE))


if __name__ == "__main__":
    unittest.main()
