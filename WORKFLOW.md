# Workflow — good-day-hotpepper-images

- 扱う情報の区分とコマンドは `AGENTS.md` による（agent-ops law/LAW.md 11）
- 作業は `main` で行う。始める時に `git status -sb` を見る
- 毎月の作業は、agent-ops の `context/businesses/salon/good-day-acquisition/hotpepper-monthly-runbook.md`（手順の正本）を上から順に行う。読まずに生成を始めない。仕様は同じ所の `hotpepper-image-cycle-design.md`
- 関所：`python3 tools/gate.py plan <月>` が PASS するまで生成しない。`gate.py publish`（push の前に自動で動く）が止めた時は、値や START を変えて通さず、企画か画像を直す
- push：一覧比較ページ（`index.html`）、そこに表示する当月の画像、毎月の企画と確認の記録、道具と作業の決まりは、AI が確認せずに push し、載せた後に報告する（2026-12-30 ユーザー決定）。載せてよい物・確かめ方の正本は、上の仕様の「一覧比較ページ」。それ以外の push は agent-ops law/LAW.md 4 による
