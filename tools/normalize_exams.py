"""data/exams/*.json の表記ゆれを機械的にそろえ、横断索引 data/index/questions.jsonl を作る。
何度実行しても同じ結果になる(冪等)。"""
import os, json, collections
TAGS = ["公式選択","誘導利用","計算省略","選択肢活用","対称性","図形的処理","条件整理","逆算","見切り"]
TAG_MAP = {"場合分け":"条件整理","前問利用":"誘導利用","立式":None,"モデル化":None,"因数分解":None}
CATS = ["基礎知識不足","公式の暗記不足","公式の意味の理解不足","公式選択能力の不足","発想力不足","問題文の読解不足","条件整理能力の不足","立式能力の不足","計算能力の不足","計算速度の不足","場合分け能力の不足","図形的思考力の不足","誘導への対応力不足","前問の利用不足","時間配分の失敗","飛ばす判断の失敗","非効率な解法の選択"]
CAT_MAP = {"条件の見落とし":"条件整理能力の不足","誘導の読み違い":"誘導への対応力不足"}
UNIT_MAP = {"IIBC.calc":"IIBC.differential"}
NEW_CURRICULUM_SOURCES = lambda s: s["source"]["curriculum"] == "新" or str(s["source"].get("year","")) in ("2025","2026")
D = "data/exams"
rows = []; stats = collections.Counter()
for f in sorted(os.listdir(D)):
    p = os.path.join(D, f); d = json.load(open(p))
    ex = d["exam_id"]
    for dm in d["daimon"]:
        for q in dm["questions"]:
            # 攻略スキルタグ
            tags, extra = [], []
            for t in q.get("strategy_tags", []) or []:
                if t in TAGS: tags.append(t)
                elif t in TAG_MAP:
                    if TAG_MAP[t]: tags.append(TAG_MAP[t])
                    stats["tag_mapped"] += 1
                else: extra.append(t); stats["tag_moved"] += 1
            q["strategy_tags"] = sorted(set(tags), key=TAGS.index)
            if extra:
                v = q.setdefault("verification", {})
                v["notes"] = (v.get("notes","") + " 【タグ欄から移した記述】" + " / ".join(extra)).strip()
            a = q.get("a") or {}
            # 原因分類
            wc = []
            for w in a.get("wrong_causes", []) or []:
                if isinstance(w, dict):
                    c = CAT_MAP.get(w.get("category"), w.get("category"))
                    if c not in CATS: stats["cat_dropped"] += 1; continue
                    w["category"] = c
                wc.append(w)
            if a: a["wrong_causes"] = wc
            # 単元
            if a and a.get("unit") in UNIT_MAP: a["unit"] = UNIT_MAP[a["unit"]]; stats["unit_mapped"] += 1
            # マーク別正答率は notes へ
            if "accuracy_by_mark" in q:
                v = q.setdefault("verification", {})
                v["accuracy_by_mark"] = q.pop("accuracy_by_mark")
            rows.append({
                "id": q["id"], "exam": ex, "type": d["source"]["type"], "subject": d["source"]["subject"],
                "year": d["source"].get("year"), "session": d["source"].get("session"),
                "new_curriculum": NEW_CURRICULUM_SOURCES(d), "daimon": dm["id"], "daimon_title": dm.get("title"),
                "marks": q["marks"], "points": q["points"], "unit": a.get("unit"),
                "related_units": a.get("related_units", []), "difficulty": a.get("difficulty"),
                "skills": a.get("skills_needed", []), "strategy_tags": q["strategy_tags"],
                "causes": sorted({w["category"] for w in a.get("wrong_causes", []) if isinstance(w, dict)}),
                "recommended_sec": (a.get("recommended_time") or {}).get("sec") if isinstance(a.get("recommended_time"), dict) else None,
                "accuracy_rate": q.get("accuracy_rate"), "ocr_uncertain": q.get("ocr_uncertain", False),
                "old_curriculum_only": q.get("old_curriculum_only", False),
                "usable_for_diagnosis": bool(a) and not q.get("ocr_uncertain") and not q.get("old_curriculum_only"),
            })
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
os.makedirs("data/index", exist_ok=True)
with open("data/index/questions.jsonl", "w") as w:
    for r in rows: w.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows), "小問", dict(stats), "診断に使える:", sum(r["usable_for_diagnosis"] for r in rows))
