"""単元ごとに、分類作業用の要約(小問ごとの要点)を data/index/by_unit/<unit>.jsonl に書き出す。"""
import os, json, collections
out = collections.defaultdict(list)
for f in sorted(os.listdir("data/exams")):
    d = json.load(open("data/exams/"+f))
    for dm in d["daimon"]:
        for q in dm["questions"]:
            a = q.get("a") or {}
            if not a: continue
            def cut(x, n=220):
                s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
                return s[:n]
            out[a.get("unit")].append({"id": q["id"], "exam": d["exam_id"], "daimon_title": dm.get("title"),
                "marks": q["marks"], "points": q["points"], "difficulty": a.get("difficulty"),
                "focus": cut(a.get("focus_points", "")), "thought": cut(a.get("thought_process", ""), 300),
                "formulas": cut(a.get("formulas", ""), 150), "skills": a.get("skills_needed", []),
                "similar": cut(a.get("similar_patterns", ""), 150), "ocr_uncertain": q.get("ocr_uncertain")})
os.makedirs("data/index/by_unit", exist_ok=True)
for u, rs in out.items():
    with open(f"data/index/by_unit/{u}.jsonl", "w") as w:
        for r in rs: w.write(json.dumps(r, ensure_ascii=False)+"\n")
    print(u, len(rs), os.path.getsize(f"data/index/by_unit/{u}.jsonl")//1024, "KB")
