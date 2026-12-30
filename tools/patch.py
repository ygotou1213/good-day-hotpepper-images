#!/usr/bin/env python3
"""画像の一部だけを大きく切り出して直し、その部分だけ元に戻す（2026-12-30新設）。手・小物用。顔には使わない。

  切り出す: python3 tools/patch.py crop  元.png 切り出し.png --box x0,y0,x1,y1 [--blur "x,y x,y x,y ..."]
            正方形の枠を 1254px に拡大する。--blur は、描き直させたい所（元の手など）をぼかす多角形
  戻す    : python3 tools/patch.py merge 元.png 直した.png 出力.png --box x0,y0,x1,y1 --mask "x,y x,y x,y ..." [--check x0,y0,x1,y1 ...]
            多角形の内側だけを入れ替える。--check は変えていない所の枠で、位置のずれと色の差を表示する
座標はすべて元の画像のもの。
"""
import argparse, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageStat

SIZE = 1254


def box(s):
    v = tuple(int(x) for x in s.split(","))
    if len(v) != 4 or v[2] <= v[0] or v[3] <= v[1]:
        raise argparse.ArgumentTypeError("x0,y0,x1,y1 で書く")
    return v


def poly(s):
    return [tuple(float(a) for a in p.split(",")) for p in s.split()]


def mask(size, pts, r):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return m.filter(ImageFilter.GaussianBlur(r))


def crop(src, b, blur=None):
    im = src.convert("RGB").crop(b).resize((SIZE, SIZE), Image.LANCZOS)
    if blur:
        k = SIZE / (b[2] - b[0])
        im.paste(im.filter(ImageFilter.GaussianBlur(24)), (0, 0), mask(im.size, [((x - b[0]) * k, (y - b[1]) * k) for x, y in blur], 8))
    return im


def layer(src, part, b):
    out = src.convert("RGB")
    out.paste(part.convert("RGB").resize((b[2] - b[0], b[3] - b[1]), Image.LANCZOS), b[:2])
    return out


def drift(a, c, b, reach=4):
    """b の枠で、何画素ずらすと一番合うか。"""
    base, best = a.crop(b).convert("L"), None
    for dx in range(-reach, reach + 1):
        for dy in range(-reach, reach + 1):
            t = c.crop((b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)).convert("L")
            d = ImageStat.Stat(ImageChops.difference(base, t)).mean[0]
            if best is None or d < best[0] - 1e-9:
                best = (d, dx, dy)
    return best[1], best[2]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("crop"); c.add_argument("src"); c.add_argument("out"); c.add_argument("--box", type=box, required=True); c.add_argument("--blur", type=poly)
    m = s.add_parser("merge"); m.add_argument("src"); m.add_argument("part"); m.add_argument("out")
    m.add_argument("--box", type=box, required=True); m.add_argument("--mask", type=poly, required=True); m.add_argument("--check", type=box, action="append", default=[])
    a = p.parse_args()
    if a.box[2] - a.box[0] != a.box[3] - a.box[1]:
        sys.exit("--box は正方形にする")
    src = Image.open(a.src).convert("RGB")
    if a.cmd == "crop":
        return crop(src, a.box, a.blur).save(a.out)
    lay = layer(src, Image.open(a.part), a.box)
    for b in a.check:
        d = [round(y - x, 1) for x, y in zip(ImageStat.Stat(src.crop(b)).mean, ImageStat.Stat(lay.crop(b)).mean)]
        print(b, "ずれ", drift(src, lay, b), "色の差", d)
    Image.composite(lay, src, mask(src.size, a.mask, 8)).save(a.out)


if __name__ == "__main__":
    main()
