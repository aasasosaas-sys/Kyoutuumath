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
- GitHub は使わない(2026-12-02 ユーザー決定)。コード・ドキュメント・分析データはすべて Google Drive「共通テスト数学完全攻略/」に保存する(区切りごとに tar.gz を 08_バックアップ へ、主要ファイルは各フォルダへ)。
- アプリの公開方法はアプリ開発の段階で決める。候補: claude.ai の Artifact(非公開ページ。追加設定なし)/ Cloudflare Pages への直接アップロード。
- 学習記録・問題バンク・分析データの保存先は Google Drive。
- キャラクター画像はユーザーが ChatGPT で生成して提供する。こちらは仕様書と仮素材のみ。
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
