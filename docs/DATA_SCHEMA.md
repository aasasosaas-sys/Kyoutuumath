# DATA_SCHEMA — 攻略データベースのデータ形式

すべて UTF-8 の JSON / JSONL。Google Drive「共通テスト数学完全攻略/」とリポジトリの `data/` に同じ構造で置く。ID はファイルをまたいで一意。

## 1. 試験分析レコード `data/exams/<exam_id>.json`(1試験=1ファイル)

```json
{
  "schema_version": 1,
  "exam_id": "IA_2024_本試",
  "source": {
    "type": "past | kuro",
    "year": 2024,
    "subject": "IA | IIB | IIBC",
    "session": "本試 | 追試 | 第3回",
    "curriculum": "旧 | 新",
    "duplicate_of": null,
    "drive_file_ids": ["..."],
    "average_score": null,
    "average_score_note": "公表値 / 記憶による参考値 / 不明"
  },
  "daimon": [
    {
      "id": "IA_2024_本試_D1",
      "no": 1,
      "sub": "〔1〕 (なければ null)",
      "title": "図形と計量:三角比の表と測量",
      "units": ["IA.geometry_metric"],
      "points": 30,
      "recommended_time_sec": 1080,
      "structure": {
        "dependencies": [{"from": "Q1", "to": "Q2", "kind": "値 | 式 | 発想", "note": "Q1のcosをQ2の余弦定理で使う"}],
        "independent": ["Q4"],
        "solvable_without_prev": ["Q3"],
        "recovery": [{"at": "Q2", "how": "Q1を飛ばしても条件から直接…"}],
        "high_value": ["Q2"],
        "low_efficiency": ["Q5"],
        "solve_order": ["Q1", "Q2", "Q4", "Q3", "Q5"],
        "chain_risk": "前問ミスが後続に連鎖する箇所の説明"
      },
      "questions": [ "…下の質問レコード…" ]
    }
  ]
}
```

### 質問レコード(マーク範囲のまとまり=小問)

```json
{
  "id": "IA_2024_本試_D1_Q1",
  "marks": ["ア", "イ", "ウ"],
  "answers": {"ア": "3", "イ": "2", "ウ": "5"},
  "points": 6,
  "accuracy_rate": null,
  "ocr_uncertain": false,
  "old_curriculum_only": false,
  "a": {
    "source": "1 出典・年度・試験区分",
    "unit": "2 出題単元(unit_id)",
    "related_units": ["3 関連単元"],
    "prerequisites": ["4 必要な前提知識"],
    "formulas": ["5 使用する公式"],
    "theorems": ["6 使用する定理"],
    "difficulty": "7 A基本 | B標準 | C難",
    "standard_solution": "8 標準的な解法(途中式つき)",
    "efficient_solution": "9 最も効率的な解法",
    "alt_solutions": ["10 別解"],
    "focus_points": ["11 問題文の着目すべき部分"],
    "thought_process": "12 解法を思いつくための思考過程(条件→着目→疑う公式→選ぶ理由→計算→解答)",
    "why_formula": "13 なぜその公式を使うのか(他の解法と比べて)",
    "formula_triggers": ["14 どの条件からその公式を疑うべきか"],
    "guidance_intent": "15 出題者の誘導の意図",
    "use_previous": "16 前問の結果を利用する方法",
    "skippable_calc": ["17 計算を省略できる部分"],
    "unnecessary_values": ["18 求める必要がない数値や式"],
    "choice_methods": ["19 選択肢を利用した解法"],
    "time_tips": [{"tip": "20 時間短縮の工夫", "conditions": "成立条件", "exceptions": "例外", "risk": "誤用した場合の危険"}],
    "expected_wrong_answers": [{"mark": "イ", "wrong": "3", "thinking": "21 どう考えて間違えるか"}],
    "wrong_causes": [{"cause": "22 誤答の原因", "category": "下の原因分類のどれか"}],
    "inefficient_correct": ["23 正解していても非効率な解法"],
    "skills_needed": ["24 必要な数学的スキル(skill_id)"],
    "recommended_time": {"sec": 120, "reason": "25 推奨時間とその根拠"},
    "skip_criteria": "26 問題を飛ばす判断基準",
    "application": "27 他の問題への応用方法",
    "similar_patterns": ["28 類似する出題パターン(pattern_id または 試験ID_小問ID)"],
    "diagnosis_method": "29 苦手原因を切り分けるための診断方法",
    "mastery_check_ideas": ["30 克服を確認するための問題案"]
  },
  "strategy_tags": ["公式選択", "誘導利用", "計算省略", "選択肢活用", "対称性", "図形的処理", "条件整理", "逆算", "見切り"],
  "verification": {"status": "unverified | verified | disputed", "by": "", "date": "", "notes": ""}
}
```

### 原因分類(`wrong_causes[].category`)— 指示書 8-1
基礎知識不足 / 公式の暗記不足 / 公式の意味の理解不足 / 公式選択能力の不足 / 発想力不足 / 問題文の読解不足 / 条件整理能力の不足 / 立式能力の不足 / 計算能力の不足 / 計算速度の不足 / 場合分け能力の不足 / 図形的思考力の不足 / 誘導への対応力不足 / 前問の利用不足 / 時間配分の失敗 / 飛ばす判断の失敗 / 非効率な解法の選択

### 単元ID(暫定。SKILL_TAXONOMY.md で確定)
IA.numbers_expr 数と式 / IA.sets_logic 集合と命題 / IA.quadratic 二次関数 / IA.geometry_metric 図形と計量 / IA.data データの分析 / IA.counting 場合の数 / IA.probability 確率 / IA.plane_geometry 図形の性質 / IA.integers 整数(旧課程・数学と人間の活動)
IIBC.expr_proof 式と証明 / IIBC.complex_eq 複素数と方程式 / IIBC.coord_geometry 図形と方程式 / IIBC.trig 三角関数 / IIBC.exp_log 指数・対数 / IIBC.differential 微分法 / IIBC.integral 積分法 / IIBC.sequence 数列 / IIBC.statistics 統計的な推測 / IIBC.vector ベクトル / IIBC.curves 平面上の曲線 / IIBC.complex_plane 複素数平面

## 2. スキル・誤答・時間短縮技法(既存)
`analysis/skills_IA.json` と `analysis/skills_IIBC.json`。今後 `data/taxonomy/` に統合する(SKILL_TAXONOMY.md 参照)。

## 3. 個人学習記録・問題バンク・Claude連携依頼
アプリ開発フェーズで追記する。
