#!/usr/bin/env python3
"""毎月の画像づくりの関所（2026-12-30新設）。文章の決まりを読み飛ばしても、ここで止まる。

  python3 tools/gate.py plan    YYYY-MM   企画（YYYY-MM/plan.json）が前月までと違う骨組みか。通るまで生成しない
  python3 tools/gate.py sheets  YYYY-MM   見比べる一覧を _review/YYYY-MM/ に作る（Git には入れない）
  python3 tools/gate.py review  YYYY-MM   確認の結果（YYYY-MM/review.json）がそろい、今の画像と一致しているか
  python3 tools/gate.py publish           index.html に出す月の plan と review を確かめる（push の前に自動で動く）

判定の値は、過去の指摘の実例（tests/test_gate.py）で「指摘された月は止まる」ことを確かめて決めた。
AI は値を緩めない・START を先に延ばさない（変える時は理由を書いてユーザーに聞く）。
"""
import glob, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = "2027-02"  # この月から関所を通す
HERO = {
    "side": ["左", "中央", "右"],                                   # 人物の位置（ロゴは反対側）
    "distance": ["顔アップ", "胸上", "腰上", "膝上", "全身"],
    "face": ["左斜め", "右斜め", "正面"],                           # 基準写真にある向きだけ
    "gaze": ["カメラ", "遠く"],                                     # 伏し目は基準写真に無く、崩れる
    "place": ["屋外の街", "屋外の自然", "水辺", "屋内の窓辺", "屋内の部屋", "店・カフェ", "無地の背景"],
    "light": ["朝の光", "昼の日差し", "曇り", "夕方", "夜の灯り", "室内の柔らかい光"],
    "garment": ["コート", "ニット", "ブラウス", "ワンピース", "ジャケット", "浴衣・着物"],
    "action_kind": ["持つ", "留める", "触れる", "開ける", "注ぐ・混ぜる", "書く・描く", "身につける", "抱える", "手を使わない動き"],
}
FREE = ["action", "color"]  # 自由に書く欄。言葉を変えれば違って見えるので、違いの数には入れない
SUB = {
    "side": ["左", "中央", "右"], "action_kind": HERO["action_kind"],
    "place": ["屋外", "窓辺", "明るい部屋", "暗い部屋", "台所・食卓", "水辺", "無地の背景"],
}
COUPON = {
    "surface": ["布", "ニット・毛", "紙", "木", "石", "陶器・タイル", "ガラス・鏡", "金属・箔", "漆・塗り板",
                "植物", "水・氷", "砂・雪", "箱", "畳・かご", "漆喰", "無地"],
    "angle": ["真上", "斜め", "低い位置"],
    "framing": ["中央", "寄り", "引き", "左寄せ", "右寄せ", "上寄せ"],
}
CENTER_MAX = 10  # 無地の2枚を除く22枚のうち、チップが中央の構図はここまで
MENUS = [f"{i:02d}" for i in range(1, 25)]
PLAIN = {"22", "23"}  # 時短系は無地の背景を通年で保つ（ユーザー決定）


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def months_before(root, month, n):
    ms = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(root, "20??-??", "plan.json")))
    return [m for m in ms if m < month][-n:][::-1]


def prev_month(month, back):
    y, m = map(int, month.split("-"))
    k = y * 12 + m - 1 - back
    return f"{k // 12}-{k % 12 + 1:02d}"


def vocab(item, spec, where):
    out = []
    for k, allowed in spec.items():
        v = item.get(k)
        if not v:
            out.append(f"{where}：{k} が書かれていない")
        elif allowed and v not in allowed:
            out.append(f"{where}：{k}＝{v} は使えない（{'／'.join(allowed)}）")
    return out


def check_plan(root, month):
    path = os.path.join(root, month, "plan.json")
    if not os.path.exists(path):
        return [f"{month}/plan.json が無い（先に企画を書く）"]
    plan, err = load(path), []
    for back in (1, 2):
        if not os.path.exists(os.path.join(root, prev_month(month, back), "plan.json")):
            err.append(f"{prev_month(month, back)}/plan.json が無く、比べられない")
    past = {m: load(os.path.join(root, m, "plan.json")) for m in months_before(root, month, 6)}
    p1, p2 = past.get(prev_month(month, 1), {}), past.get(prev_month(month, 2), {})
    near = [(n, p) for n, p in (("前月", p1), ("前々月", p2)) if p]

    # メイン：絵の骨組みを比べる
    h = plan.get("hero", {})
    err += vocab(h, HERO, "メイン") + [f"メイン：{k} が書かれていない" for k in FREE if not h.get(k)]
    h1, h2 = p1.get("hero", {}), p2.get("hero", {})
    if h1:
        same = [k for k in HERO if h.get(k) == h1.get(k)]
        if len(same) > 3:
            err.append(f"メイン：骨組みが前月と {len(same)} 項目同じ（{'・'.join(same)}。8項目中3つまで）")
        if h.get("side") == h1.get("side") and h.get("distance") == h1.get("distance"):
            err.append("メイン：人物の位置も大きさも前月と同じ（どちらかを変える）")
        if h.get("garment") == h1.get("garment"):
            err.append("メイン：服の種類が前月と同じ")
        if h2 and h.get("side") == h1.get("side") == h2.get("side"):
            err.append(f"メイン：人物の位置が3か月続けて {h.get('side')}")
    for name, o in near:
        o = o.get("hero", {})
        for k, label in (("place", "場所の種類"), ("action_kind", "手の動作の種類")):
            if h.get(k) == o.get(k):
                err.append(f"メイン：{label}が{name}と同じ（{h.get(k)}）")

    # サブ：主役・動作・場所・位置を比べる
    s = plan.get("sub", {})
    err += vocab(s, SUB, "サブ") + [f"サブ：{k} が書かれていない" for k in ("motif", "hero_object", "strong_color", "action") if not s.get(k)]
    for name, o in near:
        o = o.get("sub", {})
        if s.get("action_kind") == o.get("action_kind"):
            err.append(f"サブ：手の動作の種類が{name}と同じ（{s.get('action_kind')}）")
    if p1 and sum(s.get(k) == p1.get("sub", {}).get(k) for k in SUB) > 1:
        err.append("サブ：位置・動作・場所のうち2つ以上が前月と同じ")

    # クーポン：素材と構図を比べる（光・小物・色の違いは数えない）
    c = plan.get("coupons", {})
    miss = [k for k in MENUS if k not in c]
    if miss:
        err.append("クーポン：企画が無い番号 " + " ".join(miss))
    kinds, frames, sets = {}, {}, {}
    for k in MENUS:
        it = c.get(k)
        if not it:
            continue
        err += vocab(it, COUPON, f"#{k}") + [f"#{k}：{x} が書かれていない" for x in ("light", "props") if not it.get(x)]
        o = p1.get("coupons", {}).get(k)
        if o and all(it.get(x) == o.get(x) for x in ("angle", "framing")):
            err.append(f"#{k}：カメラの角度も構図も前月と同じ（{it.get('angle')}・{it.get('framing')}）")
        if k in PLAIN:
            continue
        kinds.setdefault(it.get("surface"), []).append(k)
        frames.setdefault(it.get("framing"), []).append(k)
        sets.setdefault(tuple(it.get(x) for x in COUPON), []).append(k)
        for name, q in near:
            if q.get("coupons", {}).get(k, {}).get("surface") == it.get("surface"):
                err.append(f"#{k}：背景の素材が{name}と同じ（{it.get('surface')}）")
    err += [f"クーポン：同じ素材（{x}）が {len(ks)} 枚（1か月に3枚まで）：{' '.join(ks)}" for x, ks in kinds.items() if len(ks) > 3]
    err += [f"クーポン：素材・角度・構図がすべて同じ組がある（{'・'.join(map(str, x))}）：{' '.join(ks)}" for x, ks in sets.items() if len(ks) > 1]
    if c and not miss:
        if len(frames.get("中央", [])) > CENTER_MAX:
            err.append(f"クーポン：チップが中央の構図が {len(frames['中央'])} 枚（{CENTER_MAX}枚まで）")
    return err


def kind_of(rel):
    return "hero" if "/01_hero/" in rel else "sub" if "/02_sub_visual/" in rel else "coupon"


def shown(root, month=None):
    """index.html に出てくる月の画像（書き方によらず、コメントは除く）。"""
    with open(os.path.join(root, "index.html"), encoding="utf-8") as f:
        return [g for g in pictures(f.read()) if month is None or g.startswith(month + "/")]


def pictures(html):
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    return list(dict.fromkeys(re.findall(r"(20\d\d-\d\d/[^\"'()<>\s?#]+\.(?:png|jpe?g|webp))", html, flags=re.I)))


def already_public(root):
    """公開中のページにすでに出ていて、中身も同じ画像。決まりを足した後に、前の月の画像で止まらないようにする。"""
    def git(*a):
        r = subprocess.run(["git", "-C", root, *a], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else ""
    return {f for f in pictures(git("show", "origin/main:index.html")) if os.path.exists(os.path.join(root, f))
            and git("rev-parse", f"origin/main:{f}").strip() == git("hash-object", f).strip() != ""}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def inside(box, size):
    v = [int(x) for x in box.split(",")]
    return len(v) == 4 and 0 <= v[0] < v[2] <= size[0] and 0 <= v[1] < v[3] <= size[1]


def overlap(a, b):
    a, b = ([int(x) for x in s.split(",")] for s in (a, b))
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def check_composite(path, b):
    from PIL import Image
    if not b.get("subject") or len(b.get("bg", [])) < 2:
        return "合成感を測る枠が無い"
    with Image.open(path) as im:
        size = im.size
    if not all(inside(x, size) for x in [b["subject"], *b["bg"]]) or any(overlap(b["subject"], x) for x in b["bg"]):
        return "合成感を測る枠が画像の外か、人物と背景が重なっている"
    cmd = [sys.executable, os.path.join(ROOT, "tools", "composite_check.py"), path, "--subject", b["subject"]]
    for x in b["bg"]:
        cmd += ["--bg", x]
    return "composite_check が FAIL" if subprocess.run(cmd, capture_output=True).returncode else None


def check_review(root, month, skip=()):
    files, path = [f for f in shown(root, month) if f not in skip], os.path.join(root, month, "review.json")
    if not files:
        return [] if shown(root, month) else [f"index.html に {month} の画像が無い（先に index.html を当月分にする）"]
    if not os.path.exists(path):
        return [f"{month}/review.json が無い（確認の結果を書く）"]
    data, checks, err = load(path).get("images", {}), load(os.path.join(ROOT, "tools", "checks.json")), []
    by_sha = {r.get("sha256"): r for r in data.values()}  # 確定後にファイルを移しても、同じ画像なら確認は有効
    for rel in files:
        full, kind = os.path.join(root, rel), kind_of(rel)
        if not os.path.exists(full):
            err.append(f"{rel}：ファイルが無い")
            continue
        r = by_sha.get(sha(full))
        if not r:
            err.append(f"{rel}：" + ("確認した後に画像が変わっている（もう一度確認する）" if rel in data else "確認の結果が無い"))
            continue
        for who in ("author", "independent"):
            ans = r.get(who, {})
            if len(ans.get("first_impression", "")) < 10:
                err.append(f"{rel}：{who} の第一印象（掲載の大きさで見た一言）が無い")
            for q in checks[kind]:
                v = ans.get(q["id"])
                if v != "ok":
                    err.append(f"{rel}：{who} の {q['id']} が {v or '未回答'}")
        if r.get("author", {}).get("first_impression") == r.get("independent", {}).get("first_impression"):
            err.append(f"{rel}：作った側とチェック役の第一印象が同じ文（別々に見る）")
        if kind == "hero":
            if r.get("face_edits") != 0:
                err.append(f"{rel}：顔に加工を重ねている（0 でない）。撮り直す")
            e = check_composite(full, r.get("composite", {}))
            if e:
                err.append(f"{rel}：{e}")
        if kind in ("hero", "sub") and not (isinstance(r.get("rounds"), int) and 1 <= r["rounds"] <= 3):
            err.append(f"{rel}：撮り直し・手直しの回数 rounds が無いか3回を超えている（構図から変える）")
    return err


def publish(root):
    err, skip = [], already_public(root)
    for m in sorted({f[:7] for f in shown(root) if f not in skip}):
        if m >= START:
            err += check_plan(root, m) + check_review(root, m, skip)
    return err


def sheets(root, month):
    from PIL import Image, ImageDraw
    out = os.path.join(root, "_review", month)
    os.makedirs(out, exist_ok=True)

    def grid(rows, w, h, name):
        cols = max(len(r) for r in rows)
        im = Image.new("RGB", (cols * w, len(rows) * h), "white")
        d = ImageDraw.Draw(im)
        for y, r in enumerate(rows):
            for x, (label, f) in enumerate(r):
                d.text((x * w + 3, y * h + 2), label, fill="red")
                if f and os.path.exists(f):
                    t = Image.open(f).convert("RGB")
                    t.thumbnail((w - 4, h - 18))
                    im.paste(t, (x * w, y * h + 16))
        im.save(os.path.join(out, name), quality=90)
        print(os.path.join(out, name))

    def one(m, pat):
        g = sorted(glob.glob(os.path.join(root, m, pat)))
        return g[0] if g else None

    ms = [prev_month(month, b) for b in (3, 2, 1)]
    for key, pat in (("hero", "01_hero/hero.png"), ("sub", "02_sub_visual/sub_visual.png")):
        now = sorted(glob.glob(os.path.join(root, month, pat.replace(".png", "*.png"))))
        past = [(m, one(m, pat)) for m in ms]
        cand = [(os.path.basename(f), f) for f in now]
        grid([past + cand], 340, 275, f"{key}_vs_past.jpg")      # 掲載の大きさに近い小さな表示
    refs = sorted(glob.glob(os.path.join(root, "_reference", "ref-?-*.png")))
    now = sorted(glob.glob(os.path.join(root, month, "01_hero", "hero*.png")))
    ng = [f for f in sorted(glob.glob(os.path.join(root, "_reference", "ng-examples", "*"))) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]  # 不採用になった実例
    pick = lambda w: [f for f in ng if os.path.basename(f).startswith(w)]
    row = lambda fs, tag="": [(tag + os.path.basename(f), f) for f in fs]
    grid([row(refs), row(now), row(pick("face"), "NG ")], 700, 560, "face_vs_ref.jpg")
    hands = sorted(glob.glob(os.path.join(root, "_reference", "hand-references", "hand-set-*.png")))
    subs = sorted(glob.glob(os.path.join(root, month, "02_sub_visual", "sub_visual*.png")))
    grid([row(hands), row(now + subs), row(pick("hand"), "NG ")], 700, 560, "hand_vs_master.jpg")
    rest = [f for f in ng if f not in pick("face") + pick("hand")]
    grid([row(now + subs), row(rest, "NG ")], 700, 560, "other_vs_ng.jpg")  # なじみ・サブ・クーポンなど残りの実例
    rows = [[(f"{m} #{k}", one(m, f"03_coupons/0*/{k}_*.png")) for m in ms[1:] + [month]] for k in MENUS]
    grid([a + b for a, b in zip(rows[:12], rows[12:])], 300, 300, "coupons_vs_past.jpg")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("plan", "sheets", "review", "publish") or (a[0] != "publish" and len(a) != 2):
        sys.exit(__doc__)
    if a[0] == "sheets":
        return sheets(ROOT, a[1])
    err = (publish(ROOT) if a[0] == "publish" else check_plan(ROOT, a[1]) if a[0] == "plan"
           else check_review(ROOT, a[1], already_public(ROOT)))
    for e in err:
        print("❌", e)
    print("FAIL：直してからやり直す" if err else "PASS")
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
