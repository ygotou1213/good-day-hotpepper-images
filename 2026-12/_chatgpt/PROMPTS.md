# 2026年12月 ①③ ChatGPT依頼セット

使い方：①と③は**別々の新しい会話**で依頼する（同じ会話で直すと、最初の手の形に引っぱられるため）。
フォルダ内の画像を番号順にすべて添付し、下のプロンプト（英語部分）をそのまま貼り付ける。

---

## ① キービジュアル（A案ベース）

### 添付（`hero_A/` の8枚、番号順）

| # | ファイル | 役割 |
|---|---|---|
| 1 | `01_base_hero_A_hands_blurred.png` | 元画像（背景・コート・光・構図・ロゴを残す。不自然な手はぼかし済み） |
| 2 | `02_pose_walking_hot_drink.jpg` | ポーズ参考：ホットドリンクを持って歩く（Unsplash https://unsplash.com/photos/Tp470j7BXIM 、顔モザイク済み） |
| 3 | `03_scarf_wrap.jpg` | マフラーの巻き方の参考（Unsplash https://unsplash.com/photos/_rF2qw7sUAQ 、顔モザイク済み） |
| 4〜6 | `04_face_ref-A.png`・`05_face_ref-B.png`・`06_face_ref-D.png` | 顔の正本（切り抜きなし） |
| 7〜8 | `07_hand_model-hand-B.png`・`08_hand_set-01_wrap_mug.png` | 手の形の正本 |

### プロンプト

```
Edit image 1 into a new, natural-looking photo. Keep everything in image 1 that is not mentioned below: the same woman, the same location (a European street at dusk with warm Christmas illuminations, garlands and wet cobblestones), the same long ivory wool coat over a light grey turtleneck knit, the same dark green glossy nails, the same camera angle and framing, and the "Good day / nail & eye" logo in exactly the same position, size, font and color. Do not add any other text.

Role of each attached image:
- Image 1 = the base photo to edit. Its hands are blurred on purpose: redraw the hands from scratch, do not copy their old shape.
- Image 2 = POSE reference only (a woman walking while holding a hot drink). Use only the body pose, the arm position and the way the cup is held while walking. Do not copy her face, clothes, hat, gloves, colors or background. She holds only ONE cup.
- Image 3 = SCARF reference only. Use only the way the scarf is wrapped around the neck. Do not copy the face, hat, color or clothes.
- Images 4, 5, 6 = the true identity of the woman. Her face must match these exactly (eye shape, nose bridge, lips, jawline, face outline, skin tone, hair color and texture).
- Images 7 and 8 = the true shape of her hands. Long slender fingers that taper toward the tips, vertical oval nails of natural length, subtle knuckle creases.

Changes:
1. Scarf: the same deep red wool scarf, now wrapped normally around her neck — looped once around the neck, with both fringed ends hanging down in front of the coat, like image 3. It sits close to the neck and lies naturally on the coat. Only the hanging ends move slightly from her walking. It does not fly into the air and she is not touching it.
2. Pose: she is walking along the street at a relaxed pace, like image 2. Her right hand holds one takeaway hot drink cup at chest height in front of her body: plain white paper cup, plain kraft paper sleeve, white lid, no logo, no text, a faint wisp of steam at most. Her four fingers wrap naturally around the side of the cup with the thumb on the other side, fingers slightly curved and relaxed, each finger at a slightly different angle, so that the dark green nails are visible. The cup is a realistic size relative to her hand. Her other arm hangs relaxed beside her body with softly curved fingers, swinging slightly from walking. Her gaze is forward or slightly down toward the street, with a gentle, natural smile.
3. Do not wear gloves or a hat.

Photographic style (very important):
- This must look like a real location photo taken in one shutter, not a composite. The woman is lit by exactly the same light as the background: the warm glow of the shop windows and illuminations mixed with the soft blue dusk sky. Same color temperature, same contrast and same sharpness on her as on the street.
- No studio lighting, no frontal key light, no rim light, no glow or halo around her.
- 50mm lens at about f/4: the background is softly blurred but its shapes are still recognizable.
- Natural skin texture, low saturation, uniform fine film grain over the whole image.
- Hands: exactly five fingers on each hand, natural proportions, no fused or extra fingers, nails not all facing the camera at the same angle.

Output: landscape 3:2.
```

---

## ① 2回目：合成感をなくす（ChatGPT 1回目の結果をベースに撮り直し）

**新しい会話で**依頼する（1回目の会話で直すと元画像の光に引っぱられ、ほぼ変わらないため。2026年11月分で確認済み）。

### 合成感の原因（測定結果）

| 項目 | 人物 | 背景 |
|---|---|---|
| 明るさ（平均） | 顔 約130・コート 約108 | 店側 約58・通り 約100・路面 約73 |
| 色の暖かさ（赤−青） | 39〜61（強いオレンジ） | −17〜15（青みの夕暮れ） |
| 彩度 | 0.18〜0.35 | 0.03〜0.12 |
| 輪郭のシャープさ | 10〜15 | 3〜6（強くボケている） |

人物だけが「正面から明るく暖かい光」で照らされ、くっきりしている。背景は青い夕暮れで暗く、強くボケている。
このため、別々に撮って貼り合わせたように見える。

### 添付（`hero_A_v2/` の5枚、番号順）

| # | ファイル | 役割 |
|---|---|---|
| 1 | `01_base_chatgpt_v1.png` | 1回目の結果（構図・ポーズ・服・マフラー・カップ・ロゴを残す） |
| 2〜4 | `02_face_ref-A.png`・`03_face_ref-B.png`・`04_face_ref-D.png` | 顔の正本 |
| 5 | `05_hand_model-hand-B.png` | 手の形の正本 |

### プロンプト

```
Re-shoot image 1 as ONE real photograph taken on location in a single shutter. Right now the woman looks pasted onto the background: she is much brighter, warmer, more saturated and sharper than the street, and she is lit from the front by a light that does not exist in the scene. Fix only that.

Keep exactly: the composition and framing, her pose (walking, holding the takeaway cup at chest height in her right hand), the ivory wool coat, grey knit, deep red scarf wrapped around the neck with the ends hanging in front, the plain white cup with kraft sleeve, the dark green nails, the street with Christmas garlands and lights, and the "Good day / nail & eye" logo in exactly the same position, size, font and color.
Images 2, 3, 4 = her true face (keep her identity exactly). Image 5 = her true hand shape (long slender tapering fingers, vertical oval nails).

Lighting (most important):
- The only light sources are the ones visible in the scene: the cool blue dusk sky, and the warm shop windows and string lights on the LEFT side of the frame.
- Her overall exposure must match the street: she is NOT brighter than her surroundings. Lower the brightness on her face and coat to the same level as the scene.
- Warm light from the shop windows falls only on the left side of her face, coat and scarf (the side facing the shops). The right side of her body, facing the street, is in cool bluish shadow with soft falloff. The ivory coat looks slightly blue-grey in shadow, not cream everywhere.
- Same color temperature mix on her as on the background. No frontal key light, no beauty light, no rim light, no glow or halo around her hair and outline.
- Her hair edges blend softly into the background, with no cut-out edge.
- Warm reflections of the lights appear on the wet cobblestones around her, and a faint, soft shadow and reflection of her body falls on the ground, so she stands in the scene.

Camera:
- 50mm lens at about f/5.6: she is in focus, but the shop front behind her is only moderately blurred and its details are recognizable. Not extreme bokeh.
- Her sharpness matches a real photo: slight softness, a tiny bit of motion blur on the hanging scarf ends and the swinging left hand from walking.
- Low saturation on her as well as the background (the red scarf is a muted deep red, not vivid), natural skin texture, uniform fine film grain over the entire image including her.

Hands: exactly five fingers on each hand, natural proportions, relaxed slightly curved fingers.

Output: landscape 3:2.
```

---

## ③ サブビジュアル（B案ベース・ネイルの色だけ変更）

### 添付（`sub_B/` の2枚、番号順）

| # | ファイル | 役割 |
|---|---|---|
| 1 | `01_base_sub_visual_B.png` | 元画像（ネイル以外はすべて残す） |
| 2 | `02_hand_model-hand-B.png` | 手の形の正本（爪の形を崩さないため） |

### プロンプト

```
Edit image 1. Change ONLY the nail color. Everything else must stay exactly the same: the hands and finger positions, the rings, the oatmeal cable-knit sweater, the hair, the evergreen wreath, the ivory satin ribbon, the gold berries, the wooden table, the window light, the composition, and the "Good day / nail & eye" logo (same position, size, font and color).

New nail color: a deep Christmas red, hex #B23449 — a slightly bluish, elegant crimson red, glossy gel finish, one solid color on all ten nails, no art, no glitter. Keep the nail shape and length exactly as in image 1 (vertical oval, natural length). Image 2 is only a reference for the nail and finger shape of the same woman.

The red must look like real gel polish photographed in the same soft side window light: natural highlight on each nail, same light and color temperature as the rest of the photo, not oversaturated, no glow.

Output: same framing and aspect ratio as image 1.
```

---

## ③ 2回目：ネイルをゴールドに・手の角度を自然に（ChatGPT 1回目の結果をベース）

**新しい会話で**依頼する。元画像の手はぼかしてあるため、元の手の形には引っぱられない。

### 手が不自然な理由
- 両手が上から覆いかぶさり、手首が下へ強く折れている。指先が爪を立てるようにリースへ向いている。
- 指がそろってまっすぐ下がり、10本の爪が全部カメラ正面を向いている（「ネイルを見せる」指示が強く効いた形）。
- 実際にリースを触る手は、前腕をテーブルの縁近くまで下げて手前から差し入れる。片手は小枝をつまんで差し込み、もう片手はリースを支える。指は1本ずつ角度が違う（参考2・3）。

### 色の決まりについて
ネイルをゴールドにすると、リースのゴールドの実と色がかぶる（「ネイルの色と小物の色は分ける」）。
そのため実はつや消しの白（雪のような小さな実）に変える指示を入れた。細い指輪は金のまま残す（アクセサリーとして自然なため）。

### 添付（`sub_B_v2/` の5枚、番号順）

| # | ファイル | 役割 |
|---|---|---|
| 1 | `01_base_hands_blurred.png` | 1回目の結果（手だけぼかし済み。構図・服・髪・リース・リボン・窓の光・ロゴを残す） |
| 2 | `02_angle_ref_hands_on_wreath.jpg` | 画角と手の位置の参考：正面・胸元から下・テーブルのリースに両手を添える（Unsplash https://unsplash.com/photos/E-3xl8W2Bls 、顔なし） |
| 3 | `03_action_ref_tucking_sprig.jpg` | 手の動きの参考：リースに小枝・実を差し込む指先（Unsplash https://unsplash.com/photos/XkSNq15_gOc 、顔なし） |
| 4 | `04_hand_model-hand-B.png` | 手の形の正本 |
| 5 | `05_hand_set-02_pinch.png` | 手の形の正本（指先でつまむ形） |

### プロンプト

```
Edit image 1 into a natural, real-looking photo. Keep exactly: the framing and camera angle (front view, from the collarbone down to the table), the oatmeal cable-knit sweater, the long brown hair, the evergreen wreath with eucalyptus leaves, the ivory satin ribbon bow, the wooden table, the soft window light from the right, the thin gold rings, and the "Good day / nail & eye" logo in exactly the same position, size, font and color.

Image 1's hands are blurred on purpose: redraw both hands from scratch. Do not reuse their old shape.

Role of each attached image:
- Image 2 = reference for the camera angle and where the hands sit relative to the wreath (front view, hands resting on the wreath on a table). Use only the angle and hand placement. Do not copy the candle, the small tree, the ball, the table or the sweater.
- Image 3 = reference for the hand action: fingertips tucking a small sprig into the wreath. Use only the natural finger movement. Do not copy anything else.
- Images 4 and 5 = the true shape of her hands: long slender fingers that taper toward the tips, vertical oval nails of natural length, subtle knuckle creases. The hands must look exactly like these.

New hand pose:
- Her forearms come in low from the front, almost parallel to the table, with the wrists only gently bent — the hands do not hover over the wreath from above and the wrists do not bend sharply downward.
- Her right hand (left side of the frame) holds a small eucalyptus sprig between the thumb and index finger and is tucking it into the wreath, the other fingers loosely curled and resting on the greenery.
- Her left hand (right side of the frame) rests lightly on the outer edge of the wreath to hold it steady, fingers relaxed and slightly curved, the fingertips partly tucked under the branches.
- Each finger is at a slightly different angle. The nails are naturally visible, but they do NOT all face the camera at the same angle and the fingertips do not point straight down like claws.
- Exactly five fingers on each hand, natural proportions, no fused or extra fingers.

New nail color:
- Champagne gold, around hex #C8A96A: a soft, fine-shimmer metallic gel, one solid color on all nails, glossy. Not mirror chrome, not bright yellow gold, no glitter chunks, no art.
- The nails catch the same soft window light as the rest of the photo, with a gentle natural highlight.

Wreath:
- Replace the small gold berries with small matte white berries (like frosted snowberries), so the gold nails stand out from the wreath. Keep everything else on the wreath the same.

Photographic style (fixed block — do not shorten):
- ONE real photograph taken on location in a single shutter, not a composite.
- The only light sources are the ones visible in the scene: the soft daylight from the window on the right. The light falls on her from the same direction as on the background; the side of her body turned away from the main light is in soft shadow that takes the color of the ambient light.
- Her overall exposure matches the background: she is NOT brighter than her surroundings. Same color temperature mix, same contrast and same sharpness on her as on the scene.
- No studio lighting, no frontal key light, no beauty light, no rim light, no glow or halo around her hair or outline. Hair edges blend softly into the background, no cut-out edge.
- She touches the scene: a soft contact shadow (and reflection on wet or shiny surfaces) where her body meets the ground or the table.
- 50mm lens at about f/5.6: the background is only moderately blurred and its details are recognizable. No extreme bokeh.
- Low saturation on her as well as the background, natural skin texture, uniform fine film grain over the entire image including her.
- Focus on the hands and the wreath; natural fine lines on the knuckles.

Output: same framing and aspect ratio as image 1.
```

---

## 生成前の添付チェック（設計書 6.5）

| 項目 | ① | ③ |
|---|---|---|
| 前月の画像を添付していない | ✅ | ✅ |
| 顔の正本を切り抜かずに添付（③は顔が写らないため対象外） | ✅ ref-A・B・D | 対象外 |
| 手の正本（model-hand-B＋場面に近い hand-set）を添付し役割を明記 | ✅ model-hand-B＋hand-set-01 | ✅ model-hand-B（色替えのみのため1枚） |
| 実在人物のポーズ参考は顔をモザイク処理済み | ✅ 2枚とも | 対象外 |
| ネイルの色と小物の色を分ける | ✅ ネイル緑／マフラー赤／カップ白 | ✅ ネイル赤／リース緑／リボン白 |
