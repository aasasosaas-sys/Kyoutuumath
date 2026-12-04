# CLAUDE.md — 共通テスト数学完全攻略アプリ

## まず読む
1. `docs/REQUIREMENTS.md` — ユーザーの開発指示書(原文)と、Claude Code 側の補足・制約
2. `docs/ANALYSIS_PROGRESS.md` — 資料ごとの分析状況(一次分析 / 12項目化 / 30項目化 / 検証 / DB化)
3. `docs/DATA_SCHEMA.md` — 攻略データベースの形式
4. `docs/DRIVE_IDS.json` — Google Drive「共通テスト数学完全攻略/」の各フォルダID

## ユーザーについて
- 日本語で、平易に書く。英語の返信は読めない。
- 個人利用の学習アプリ。Anthropic API の追加課金はしない。

## 決まっていること
- コード・ドキュメント・分析データは非公開 GitHub リポジトリ `aasasosaas-sys/kyoutuumath` で管理する(2026-12-02 ユーザー決定)。念のため区切りごとに Google Drive の 08_バックアップ にも tar.gz を保存する。
- 公開は Cloudflare Pages(無料)を予定。過去問・黒本由来のデータを含むのでリポジトリは非公開のまま。
- 原本PDF・ページ画像はリポジトリに入れない(.gitignore)。
- 学習記録・問題バンク・分析データの保存先は Google Drive。
- キャラクターは Claude Code がコード(SVG/Canvas のパーツ構成)で制作する(2026-12-02 ユーザー決定。ChatGPT画像はやめた)。質感・内部構造・可動機能・5段階の進化は docs/CHARACTER_ASSETS.md と IMAGE_GENERATION_PROMPTS.md のダンプカー仕様に従う。
- 10MB超の黒本4回分は、ユーザーがネットワーク設定で `*.dl.dropboxusercontent.com` を許可したあと Dropbox から取得して画像で読み直す。

## 作業場所
- `analysis/` 一次分析(試験ごとの md、解答照合表つき)、`analysis/kuro/` 黒本
- `analysis/v2/` 12項目+攻略スキル9分類の形式
- `data/exams/` 30項目+大問構造の JSON(DATA_SCHEMA.md)
- `analysis/skills_IA.json`, `analysis/skills_IIBC.json` 単元別スキル・誤答・例題
- 指示ファイル: `analysis/_分析指示.md`, `_黒本分析指示.md`, `_12項目指示.md`, `_30項目指示.md`

## 環境の制約
- このコンテナは使い捨て。区切りごとに Drive の 08_バックアップ へ tar.gz を保存する(Drive コネクタの create_file で file reference を使う)。
- Drive コネクタで取得できる PDF は 10MB まで。
- 同時に動かせるサブエージェントは20人まで。一度に大量に起動すると失敗するので、4人ずつ起動する。
- サブエージェント同士で scratchpad を共有しているので、作業用ファイルは専用のサブフォルダに置かせる。

## アプリ(2026-12-02 Artifact 方式に決定)
- 本体 `app/index.html`、問題データ `app/bank.json`・`app/meta.json`(`python3 tools/build_bank.py` で生成)。
- 公開先: claude.ai の非公開 Artifact https://claude.ai/artifact/XGgbhXKvPpcTTLXcF4WTHh (更新は同じファイルパスで Artifact publish、files に bank.json・meta.json・prompts.json・deep.json・models.json。models.json は `python3 tools/build_models.py` で生成)。
- 機能: db(学習記録・本人専用)、user、sample(AI面談・類題。ユーザーのプラン内)、downloads(JSON書き出し)。見た目は「共テ記録」を再現しなくてよい(ユーザー指示)。
- 問題は PDF で印刷して紙で解き、マークだけアプリでつける(2026-12-02 ユーザー決定)。印刷物は本番の問題冊子・マークシートとそっくりにする。2025追試 数学ⅠA の実測(2026-12-03): B5、本文 DF平成明朝W3 10pt・行送り約20pt、左右余白64pt・本文は108pt から、空欄 34×16pt 線1.1pt DF平成角ゴシックW5 10pt、柱ゴシック12pt(奇数ページ右・偶数左)、「(…は次ページに続く。)」ゴシック8pt、数式の文字は斜体(EdMath)。代わりのフォントは Noto Serif JP / Noto Sans JP / STIX Two Text。診断の各問は小問ごとに parts(原因)を持ち、最初に間違えた小問から原因を自動で選ぶ。
- 問題づくりはボタン → db に依頼文書 req_<id>(kind:'q', status pending→working→done, prompts[], result)を保存 → ページが mcp 機能(Claude Code Remote コネクタの fire_trigger)で手動専用タスク「数学問題作成」(trig_0171pGH2WDrQ9Fw6Y5myJhsV、定期実行なし)をすぐ起動 → タスクが作って result を書く → ページが取り込む(pollReqs)。起動できないときはユーザーが「今すぐ実行」を押す(2026-12-03 ユーザー決定)。指示文の原本は docs/AI_PROMPTS.md(`python3 tools/build_prompts.py` で app/prompts.json)。
- 苦手の原因の診断は最大5回(index.html の conclude)。苦手克服タブ: 単元ボタン → 苦手の確認→例題→知っておくべきスキル→本番レベル演習のプリント。
- AIなしで作れる問題は index.html の GENS(数値を毎回変える型)。
