# SKILL_TAXONOMY — スキルと出題パターンの体系

生成: `python3 tools/build_taxonomy.py`(元データは `data/taxonomy/units/<単元ID>.json`。分類担当が単元ごとに作成)

## ファイル
- `data/taxonomy/skills.json` — 全スキル。`id`(例 `IA.quadratic.S01`)、`name`、`description`、`kind`(知識/手順/発想/読解/速度/横断)、`importance`(A/B/C)、`depends_on`、`cross_skills`、`aliases`(統合元の旧ID・`NEW:`名)、`diagnostic_idea`(このスキルだけを測る問題の作り方)、`count_all` / `count_new`(全資料/新課程での出現小問数)
- `data/taxonomy/patterns.json` — 全出題パターン。`id`(例 `IA.quadratic.P01`)、`name`、`description`、`typical_flow`、`key_skills`、`question_ids`、`count_all` / `count_new`
- `data/index/questions.jsonl` — 全小問の索引。`patterns`・`skill_ids`・`usable_for_diagnosis`(図が読めない・旧課程のみ・問題文なしを除外)など

## 規模(2026-12-02)
- 単元 20(IA 8、IIBC 12)※ IA.integers(旧課程のみ)は分類対象外
- スキル 423(うち横断スキル 17)、出題パターン 315、小問 2,064(診断の出題元に使えるもの 1,610)

## 横断スキル(単元をまたぐもの)
X.case_split 場合分け / X.reuse_previous 前問の結果の利用 / X.choice_elimination 選択肢の消去・代入 / X.symmetry 対称性 / X.graph_thinking グラフ・図で考える / X.back_solve 求めるものから逆算 / X.estimation 概算 / X.reading_dialogue 会話文・設定の読解 / X.modeling 文章から立式 / X.check_conditions 条件・範囲の確認 / X.calc_accuracy 計算の正確さ / X.calc_speed 計算の速さ / X.skip_judgment 見切り・解く順序 / X.read_definitions 定義・記号の意味の読み取り / X.time_allocation 時間配分 / X.self_check 検算 / X.number_conversion 数の形の変換

単元スキルは `cross_skills` で横断スキルにつながる。後から追加した4つ(read_definitions, time_allocation, self_check, number_conversion)は、まだ小問に直接は割り当てていない(問題生成・診断の段階で使う)。

## 攻略スキル9分類との関係
各小問の `strategy_tags`(公式選択・誘導利用・計算省略・選択肢活用・対称性・図形的処理・条件整理・逆算・見切り)は、時間短縮スキルタブの分類に使う。スキル(診断の単位)とは別の軸。
