# モデル本人の手の参考画像

確定リファレンスセット（`_reference/ref-A〜D`）から、モデル本人の手の部分だけを切り出したもの。
手・指・爪は識別スペックの［最重要］項目（設計書「人物（AIキャラクター）の一貫性方針」）。
手が写る画像（①③）を生成する時は、ポーズや構図の参考とは別に、必ずこのフォルダの画像を
「手の形の正本」として添付する。外部の写真の手を手の形の手本にしない（2026-10-31、外部写真の手は
モデルの手と形が違い美しくないとユーザー指摘）。

| ファイル | 元画像 | 見える特徴 |
|---|---|---|
| `model-hand-B.png` | `ref-B-green-blouse.png` | 細く長い指、指先へ向かう細り、縦長の卵型の爪、関節の控えめなしわ |
| `model-hand-C.png` | `ref-C-white-flower.png` | 同上。指をそろえて添えた時の指の比率・小指の細さ |

## 手の正本セット（2026-11-01ユーザー承認）

`model-hand-B`・`C`は顔に添えた手しかないため、よく使う手の形をモデル本人の手（B・C）を元に生成し、
ユーザーが1枚ずつ確認して正式に登録した。生成する場面の手の形に近いものを選んで添付する
（Codexは添付5枚までなので、顔の正本と合わせて枚数を調整する。手は最低1枚、`model-hand-B`か`C`のどちらかを必ず含める）。

| ファイル | 手の形 | 使う場面 |
|---|---|---|
| `hand-set-01_wrap_mug.png` | 両手でマグの胴体を包む | ③サブビジュアル（マグ・カップを持つ） |
| `hand-set-02_pinch_fabric.png` | 指先でニットをつまむ | 服・ストールに触れるポーズ |
| `hand-set-03_rest_on_table.png` | 両手を重ねてテーブルに置く | 手元を見せる構図・座りのポーズ |
| `hand-set-04_back_of_hand.png` | 手の甲を見せて指を自然に下ろす | 立ちポーズで手が下がる時・ネイルを見せる時 |

`old/hand-set-05_cup_handle-unselected.png`は不採用（右手の指がすべて持ち手に巻き付き、以前「作り物感」の
原因になった持ち方に近いため）。手本として添付しない。

## 動作の実写参考（2026-11-29新設）

手の**形**の正本（上の表）とは別に、手が**何をしているか**の手本として、同じ動作・近い画角の実写写真を必ず添付する
（設計書「①③の手のポーズを自然にする」）。顔が写るものはモザイク処理済み。新しく見つけたら1行足す。

| 動作 | ファイル | 画角 |
|---|---|---|
| テイクアウトのカップを胸の高さで持って歩く | `../pose-references/pose-14-walking-hot-drink-scarf-unsplash.jpg` | 横から・腰上 |
| テーブルのリースに両手を添える | `../subvisual-references/subvisual-05-cream-knit-hands-on-wreath-unsplash.jpg` | 正面・胸元から下 |
| リースに小枝・実を指先で差し込む | `../subvisual-references/subvisual-06-hands-tucking-into-wreath-unsplash.jpg` | 斜め前・胸元から下 |
| 両手でマグの胴体を包む | `../subvisual-references/subvisual-02-knit-mug-torso-orange-unsplash.jpg`・`subvisual-03` | 正面・首元〜腰 |
| 胸の前でコートのボタンを留める | `../pose-references/pose-07-buttoning-coat-looking-down-unsplash.jpg` | 正面・上半身 |
