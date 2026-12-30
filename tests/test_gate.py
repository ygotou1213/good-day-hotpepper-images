"""tools/gate.py の試験。過去に指摘された月（2026-12・2027-01）が企画の段階で止まり、条件を満たす月は通ることを固定する。"""
import copy, json, os, shutil, subprocess, sys, tempfile, unittest
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import gate  # noqa: E402

NEW = "2027-02"


def good_plan(root, month=NEW):
    """直近の月と重ならない企画を機械的に作る（試験用。実際の企画ではない）。"""
    past = [gate.load(os.path.join(root, gate.prev_month(month, b), "plan.json")) for b in (1, 2)]
    hs, ss = [p["hero"] for p in past], [p["sub"] for p in past]
    first = lambda opts, bad: next(x for x in opts if x not in bad)
    H, C = gate.HERO, gate.COUPON
    hero = {
        "side": first(H["side"], [hs[0]["side"]]), "distance": first(H["distance"], [hs[0]["distance"]]),
        "face": first(H["face"], [hs[0]["face"]]), "gaze": first(H["gaze"], [hs[0]["gaze"]]),
        "place": first(H["place"], [h["place"] for h in hs]), "light": first(H["light"], [hs[0]["light"]]),
        "garment": first(H["garment"], [hs[0]["garment"]]), "action_kind": first(H["action_kind"], [h["action_kind"] for h in hs]),
        "action": f"{month}の動作", "color": f"{month}の色"}
    S = gate.SUB
    sub = {"side": first(S["side"], [ss[0]["side"]]), "place": first(S["place"], [ss[0]["place"]]),
           "action_kind": first(S["action_kind"], [s["action_kind"] for s in ss]),
           "motif": "月の行事", "hero_object": "主役", "strong_color": "赤", "action": "動作"}
    cs, used, c = [p.get("coupons", {}) for p in past], {}, {}
    frames = [x for x in C["framing"] if x != "中央"]
    for n, k in enumerate(gate.MENUS):
        o = cs[0].get(k, {})
        a = C["angle"][n % 3]
        if k in gate.PLAIN:
            s = "無地"
        else:
            s = min((x for x in C["surface"] if x != "無地" and x not in [q.get(k, {}).get("surface") for q in cs]), key=lambda x: used.get(x, 0))
            used[s] = used.get(s, 0) + 1
        twins = [(x["surface"], x["angle"], x["framing"]) for x in c.values()]
        f = next(x for x in frames[n % 5:] + frames[:n % 5] if (a, x) != (o.get("angle"), o.get("framing")) and (k in gate.PLAIN or (s, a, x) not in twins))
        c[k] = dict(surface=s, angle=a, framing=f, light="光", props="なし")
    return {"hero": hero, "sub": sub, "coupons": c}


class Gate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.r = self.tmp.name
        for m in ("2026-08", "2026-09", "2026-10", "2026-11", "2026-12", "2027-01"):
            os.makedirs(os.path.join(self.r, m))
            shutil.copy(os.path.join(ROOT, m, "plan.json"), os.path.join(self.r, m))
        self.plan = good_plan(self.r)

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, name, data):
        os.makedirs(os.path.join(self.r, NEW), exist_ok=True)
        with open(os.path.join(self.r, NEW, name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)

    def plan_errors(self, change=None):
        p = copy.deepcopy(self.plan)
        if change:
            change(p)
        self.put("plan.json", p)
        return "\n".join(gate.check_plan(self.r, NEW))

    # 過去に「代わり映えしない」と指摘された月は止まる
    def test_past_complaints_are_stopped(self):
        for m in ("2026-12", "2027-01"):
            e = "\n".join(gate.check_plan(self.r, m))
            self.assertIn("メイン：服の種類が前月と同じ", e, m)
            self.assertIn("3か月続けて 右", e, m)
            self.assertIn("チップが中央の構図が 22 枚", e, m)

    def test_good_plan_passes(self):
        self.assertEqual(self.plan_errors(), "")

    def test_two_years_never_get_stuck(self):
        m = NEW
        for _ in range(24):
            os.makedirs(os.path.join(self.r, m), exist_ok=True)
            with open(os.path.join(self.r, m, "plan.json"), "w", encoding="utf-8") as f:
                json.dump(good_plan(self.r, m), f, ensure_ascii=False)
            self.assertEqual(gate.check_plan(self.r, m), [], m)
            m = gate.prev_month(m, -1)

    def test_no_plan_is_stopped(self):
        self.assertIn("plan.json が無い", gate.check_plan(self.r, NEW)[0])

    def test_downcast_gaze_is_stopped(self):
        self.assertIn("使えない", self.plan_errors(lambda p: p["hero"].update(gaze="手元")))

    # 言葉だけ変えて同じ絵になる企画は止まる（2026-12-30 のチェックで見つかった抜け道）
    def test_coupon_words_only_change_is_stopped(self):
        jan = gate.load(os.path.join(self.r, "2027-01", "plan.json"))["coupons"]

        def same_picture(p):
            for k in gate.MENUS:
                p["coupons"][k].update(angle=jan[k]["angle"], framing="中央", light=jan[k]["light"] + "。", props=jan[k]["props"] + "。")
        e = self.plan_errors(same_picture)
        self.assertIn("#01：カメラの角度も構図も前月と同じ", e)
        self.assertIn("チップが中央の構図が 22 枚", e)

    def test_twin_coupons_are_stopped(self):
        self.assertIn("すべて同じ組がある", self.plan_errors(lambda p: p["coupons"].update({"14": dict(p["coupons"]["13"])})))

    def test_hero_third_month_on_the_right_is_stopped(self):
        self.assertIn("3か月続けて 右", self.plan_errors(lambda p: p["hero"].update(side="右", distance="胸上")))

    def test_hero_reworded_action_is_stopped(self):
        self.assertIn("手の動作の種類が前月と同じ", self.plan_errors(lambda p: p["hero"].update(action_kind="留める", action="ボタンをとめている")))

    def test_sub_copy_of_last_month_is_stopped(self):
        jan = gate.load(os.path.join(self.r, "2027-01", "plan.json"))["sub"]
        e = self.plan_errors(lambda p: p["sub"].update(jan, action="枝を花瓶に挿している"))
        self.assertIn("サブ：手の動作の種類が前月と同じ", e)

    def test_same_surface_two_months_ago_is_stopped(self):
        self.assertIn("前々月と同じ（ガラス・鏡）", self.plan_errors(lambda p: p["coupons"]["01"].update(surface="ガラス・鏡")))

    # 確認していない・確認後に変わった・顔を加工した画像は載せられない
    def review_setup(self):
        self.plan_errors()
        rel = f"{NEW}/01_hero/hero.png"
        os.makedirs(os.path.join(self.r, NEW, "01_hero"))
        im = Image.new("RGB", (100, 100), (150,) * 3)
        ImageDraw.Draw(im).rectangle((40, 40, 60, 60), fill=(120,) * 3)
        im.save(os.path.join(self.r, rel))
        with open(os.path.join(self.r, "index.html"), "w", encoding="utf-8") as f:
            f.write(f'<img src="{rel}">')
        ans = {q["id"]: "ok" for q in gate.load(os.path.join(ROOT, "tools", "checks.json"))["hero"]}
        ans["first_impression"] = "基準の写真と同じ人に見え、場面になじんでいる"
        other = dict(ans, first_impression="前の月と違う場面で、顔も手も自然に見える")
        return rel, {"images": {rel: {"sha256": gate.sha(os.path.join(self.r, rel)), "author": dict(ans), "independent": other,
                                      "face_edits": 0, "rounds": 1, "composite": {"subject": "42,42,58,58", "bg": ["0,0,30,30", "70,70,99,99"]}}}}

    def test_publish(self):
        rel, ok = self.review_setup()
        self.assertIn("review.json が無い", "\n".join(gate.publish(self.r)))
        self.put("review.json", ok)
        self.assertEqual(gate.publish(self.r), [])
        for change, want in ((lambda x: x.update(face_edits=1), "顔に加工"),
                             (lambda x: x["independent"].update({"face-same": "ng"}), "independent の face-same が ng"),
                             (lambda x: x["author"].pop("blend"), "author の blend が 未回答"),
                             (lambda x: x["composite"].update(subject="5000,5000,5010,5010"), "枠が画像の外"),
                             (lambda x: x["composite"].update(bg=["42,42,58,58", "0,0,30,30"]), "重なっている"),
                             (lambda x: x["independent"].update(first_impression=x["author"]["first_impression"]), "同じ文"),
                             (lambda x: x.update(rounds=4), "3回を超えている")):
            bad = copy.deepcopy(ok)
            change(bad["images"][rel])
            self.put("review.json", bad)
            self.assertIn(want, "\n".join(gate.publish(self.r)))
        self.put("review.json", ok)
        Image.new("RGB", (100, 100), (10,) * 3).save(os.path.join(self.r, rel))
        self.assertIn("画像が変わっている", "\n".join(gate.publish(self.r)))

    def test_any_way_of_writing_html_is_checked(self):
        rel, _ = self.review_setup()
        for html in (f"<img src='{rel}'>", f'<img src="./{rel}?v=2">', f'<IMG SRC = "https://example.com/{rel}">', f"<div style='background-image:url({rel})'>", f'<a href="{rel}">'):
            with open(os.path.join(self.r, "index.html"), "w", encoding="utf-8") as f:
                f.write(html)
            self.assertIn("review.json が無い", "\n".join(gate.publish(self.r)), html)
        with open(os.path.join(self.r, "index.html"), "w", encoding="utf-8") as f:
            f.write(f'<!-- <img src="{rel}"> -->')
        self.assertEqual(gate.publish(self.r), [])

    def test_moved_file_keeps_its_review(self):
        rel, ok = self.review_setup()
        self.put("review.json", ok)
        new = f"{NEW}/01_hero/old_unselected_sets/hero_A.png"
        os.makedirs(os.path.join(self.r, os.path.dirname(new)))
        shutil.move(os.path.join(self.r, rel), os.path.join(self.r, new))
        with open(os.path.join(self.r, "index.html"), "w", encoding="utf-8") as f:
            f.write(f'<img src="{new}">')
        self.assertEqual(gate.publish(self.r), [])

    def commit_as_public(self, *files):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}  # 本物の保存場所に触れない
        for a in (["init", "-q"], ["add", *files], ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "x"],
                  ["update-ref", "refs/remotes/origin/main", "HEAD"]):
            subprocess.run(["git", *a], cwd=self.r, env=env, check=True, capture_output=True)

    def test_already_public_images_are_not_asked_again(self):
        rel, _ = self.review_setup()
        self.commit_as_public(rel, "index.html")
        self.assertEqual(gate.publish(self.r), [])
        self.assertEqual(gate.check_review(self.r, NEW, gate.already_public(self.r)), [])
        Image.new("RGB", (100, 100), (10,) * 3).save(os.path.join(self.r, rel))
        self.assertIn("review.json が無い", "\n".join(gate.publish(self.r)))

    def test_file_pushed_but_not_shown_is_still_checked(self):
        rel, _ = self.review_setup()
        with open(os.path.join(self.r, "index.html")) as f:
            page = f.read()
        with open(os.path.join(self.r, "index.html"), "w") as f:
            f.write("")
        self.commit_as_public(rel, "index.html")
        with open(os.path.join(self.r, "index.html"), "w") as f:
            f.write(page)
        self.assertIn("review.json が無い", "\n".join(gate.publish(self.r)))

    def test_months_before_start_are_not_checked(self):
        with open(os.path.join(self.r, "index.html"), "w", encoding="utf-8") as f:
            f.write('<img src="2027-01/01_hero/hero.png">')
        self.assertEqual(gate.publish(self.r), [])


if __name__ == "__main__":
    unittest.main()
