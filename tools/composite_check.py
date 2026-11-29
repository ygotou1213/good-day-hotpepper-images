#!/usr/bin/env python3
"""①キービジュアルの「合成感」チェック（2026-11-29新設）。

人物の服（顔・肌ではなく、光を受ける服の広い面）と、背景の複数の領域を比べ、
人物だけが背景より明るい・暖かい・鮮やか・くっきりしていないかを数値で確かめる。

使い方:
  python3 tools/composite_check.py IMAGE --subject x0,y0,x1,y1 --bg x0,y0,x1,y1 --bg x0,y0,x1,y1 [--bg ...]
  ・--subject：人物の服の、光が当たっている側の広い面（コート・ニット等）。顔・肌・小物は選ばない
  ・--bg：背景の領域を2つ以上（明るい所・暗い所・路面などを混ぜる）。人物の髪や輪郭を含めない
合格の基準（判定する2項目。両方満たすと PASS）:
  明るさ   人物 ≤ 背景の最大 + 10
  くっきり 人物の輪郭量 ≤ 背景の最大 × 1.3
参考値（判定しない）:
  暖かさ（赤−青）・彩度 … 服そのものの色（キャメル・赤など）でも上がるため合否に使わない。
  服が白・グレー・アイボリー等の無彩色の時だけ「背景の最大＋10／＋0.05」を目安に見る。
基準の根拠: 2026年12月分①で、ユーザーが「合成感が強い」と指摘した版は明るさ・くっきりが不合格、
採用した版は合格だった。ただし2026年11月分①（キャメルのコート）は、この粗い測り方では指摘版と採用版の
差が出なかった。数値は「明らかに浮いている」ものを見せる前に落とすための最低限の網であり、
設計書の目視チェック（光の向き・影の側・足元の影と映り込み・輪郭の光・背景のボケ）と必ず併用する。
"""
import argparse, colorsys, sys
from PIL import Image, ImageFilter, ImageStat

def box(s):
    v = [int(x) for x in s.split(",")]
    assert len(v) == 4
    return tuple(v)

def measure(im, L, E, b):
    m = ImageStat.Stat(im.crop(b)).mean
    _, _, sat = colorsys.rgb_to_hls(*[x / 255 for x in m])
    return {"lum": ImageStat.Stat(L.crop(b)).mean[0], "warm": m[0] - m[2], "sat": sat,
            "edge": ImageStat.Stat(E.crop(b)).mean[0]}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("image")
    p.add_argument("--subject", type=box, required=True)
    p.add_argument("--bg", type=box, action="append", required=True)
    a = p.parse_args()
    if len(a.bg) < 2:
        sys.exit("--bg は2つ以上指定する")
    im = Image.open(a.image).convert("RGB")
    L = im.convert("L"); E = L.filter(ImageFilter.FIND_EDGES)
    s = measure(im, L, E, a.subject)
    bgs = [measure(im, L, E, b) for b in a.bg]
    mx = {k: max(b[k] for b in bgs) for k in s}
    rules = [("明るさ", s["lum"], mx["lum"] + 10), ("くっきり", s["edge"], mx["edge"] * 1.3)]
    ok = True
    for name, v, lim in rules:
        r = v <= lim; ok &= r
        print(f"{'✅' if r else '❌'} {name}: 人物 {v:.2f} / 上限 {lim:.2f}")
    print(f"（参考）暖かさ: 人物 {s['warm']:.0f} / 背景の最大 {mx['warm']:.0f}　彩度: 人物 {s['sat']:.2f} / 背景の最大 {mx['sat']:.2f}")
    print("PASS" if ok else "FAIL（人物だけ浮いている。光を背景に合わせて撮り直す）")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
