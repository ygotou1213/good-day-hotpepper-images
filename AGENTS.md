# AGENTS.md — good-day-hotpepper-images

AI 向けの設定の正本。各AIのファイルからはこれを読み込む。プロジェクト固有の決まりは `WORKFLOW.md` を読む。共通の決まりは `/Users/yug/agent-ops/AGENTS.md`・`/Users/yug/agent-ops/law/LAW.md`。

## 概要
- 目的：Good day（HotPepper 掲載）の月ごとの画像を作るパイプラインと、その確かめの道具（`tools/`）。画像は `{年月}/` に置く
- 扱う情報の区分：お客様・スタッフの個人情報は扱わない。参考画像（他人の作品・実在の人物の写真を含みうる）は `_reference/` に置き、Git に入れない（2026-12-25 Yuさん決定）
- 本番の仕組み：手元で動かすだけ（台帳では「ローカルのみ」）。GitHub のリポジトリに push する

## コマンド
- 文法の確かめ：`python3 -m py_compile tools/*.py`
- 試験：`python3 -m unittest discover -s tests`（作った画像だけを使う。Pillow が要る）
- push の前の確かめ：`.githooks/pre-push`（`git config core.hooksPath .githooks` で有効。文法・試験・`_reference/` が入っていないか・鍵らしい文字の検査）。`--no-verify` で飛ばさない

## 試験・品質・してはならないこと
- `/Users/yug/agent-ops/library/reference/ai-coding-rules.md` による
- `tools/gate.py`・`tools/checks.json` の判定（前月との違い・確認の項目）を、AI が緩めない。指摘が増えた時に足すのはよい（変え方は `tools/gate.py` の冒頭）
- `tools/composite_check.py` の合格の基準（明るさ・くっきり）は、ユーザーの目視の判断から決めた値。AI が変えない（変える時は理由を書いてユーザーに聞く）
- `.env*`・認証情報（Codex の認証のファイルを含む）を読まない・commit しない
