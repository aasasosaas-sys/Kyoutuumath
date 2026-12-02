"""data/taxonomy/units/*.json を統合し、
- data/taxonomy/skills.json   全スキル(単元スキル+横断スキル)、出題頻度つき
- data/taxonomy/patterns.json 全出題パターン、出題頻度つき
- data/index/questions.jsonl  に patterns / skill_ids を付け直す
を作る。参照切れがあれば止まる。"""
import os, json, glob, collections
CROSS = {
 "X.case_split":"場合分け","X.reuse_previous":"前問の結果の利用","X.choice_elimination":"選択肢の消去・代入",
 "X.symmetry":"対称性","X.graph_thinking":"グラフ・図で考える","X.back_solve":"求めるものから逆算",
 "X.estimation":"概算・桁の見積もり","X.reading_dialogue":"会話文・設定の読解","X.modeling":"文章から立式",
 "X.check_conditions":"条件・範囲の確認","X.calc_accuracy":"計算の正確さ","X.calc_speed":"計算の速さ",
 "X.skip_judgment":"見切り・解く順序",
 # 分類担当の提案で追加(2026-12-02)
 "X.read_definitions":"定義・記号・用語の意味の読み取り(例: S(x)=∫ₐˣf なら S′=f、相関係数の定義に戻る)",
 "X.time_allocation":"大問・小問ごとの時間配分",
 "X.self_check":"検算(確率の和=1、小さい例、代入で確かめる)",
 "X.number_conversion":"分数・小数・根号の形の変換",
}
units = {}
for p in sorted(glob.glob("data/taxonomy/units/*.json")):
    d = json.load(open(p)); units[d["unit"]] = d
skills, patterns, qmap = {}, {}, {}
for u, d in units.items():
    for s in d["skills"]:
        assert s["id"] not in skills, s["id"]; skills[s["id"]] = dict(s, unit=u, subject=u.split(".")[0])
    for p in d["patterns"]:
        assert p["id"] not in patterns, p["id"]; patterns[p["id"]] = dict(p, unit=u, subject=u.split(".")[0])
    for qid, m in d["question_map"].items():
        qmap.setdefault(qid, {"patterns": [], "skills": []})
        qmap[qid]["patterns"] += m.get("patterns", []); qmap[qid]["skills"] += m.get("skills", [])
for cid, name in CROSS.items():
    skills[cid] = {"id": cid, "name": name, "unit": "X", "subject": "X", "kind": "横断", "importance": "A",
                   "description": name, "depends_on": [], "cross_skills": [], "aliases": []}
# 参照チェック
bad = []
for s in skills.values():
    for r in s.get("depends_on", []) + s.get("cross_skills", []):
        if r not in skills: bad.append((s["id"], r))
for p in patterns.values():
    for r in p.get("key_skills", []):
        if r not in skills: bad.append((p["id"], r))
for q, m in qmap.items():
    for r in m["skills"]:
        if r not in skills: bad.append((q, r))
    for r in m["patterns"]:
        if r not in patterns: bad.append((q, r))
if bad: print("参照切れ", len(bad), bad[:20]); raise SystemExit(1)
# 索引の更新と頻度
rows = [json.loads(l) for l in open("data/index/questions.jsonl")]
sk_n = collections.Counter(); sk_new = collections.Counter(); pt_n = collections.Counter(); pt_new = collections.Counter()
for r in rows:
    m = qmap.get(r["id"])
    r["patterns"] = sorted(set(m["patterns"])) if m else []
    r["skill_ids"] = sorted(set(m["skills"])) if m else []
    for s in r["skill_ids"]: sk_n[s] += 1; sk_new[s] += r["new_curriculum"]
    for p in r["patterns"]:
        pt_n[p] += 1; pt_new[p] += r["new_curriculum"]
for s in skills.values(): s["count_all"], s["count_new"] = sk_n[s["id"]], sk_new[s["id"]]
for p in patterns.values():
    p["question_ids"] = sorted(r["id"] for r in rows if p["id"] in r["patterns"])
    p["count_all"], p["count_new"] = pt_n[p["id"]], pt_new[p["id"]]
with open("data/index/questions.jsonl", "w") as w:
    for r in rows: w.write(json.dumps(r, ensure_ascii=False) + "\n")
json.dump(sorted(skills.values(), key=lambda s: s["id"]), open("data/taxonomy/skills.json", "w"), ensure_ascii=False, indent=1)
json.dump(sorted(patterns.values(), key=lambda p: p["id"]), open("data/taxonomy/patterns.json", "w"), ensure_ascii=False, indent=1)
unmapped = [r["id"] for r in rows if not r["patterns"] and not r["old_curriculum_only"]]
print(f"単元{len(units)} スキル{len(skills)}(横断{len(CROSS)}) パターン{len(patterns)} 小問{len(rows)} パターン未割当{len(unmapped)}", unmapped[:10])
print("横断スキルの使用数:", {c: sk_n[c] for c in CROSS})
