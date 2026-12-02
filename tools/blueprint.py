"""新課程の本試・追試(2025〜)から、科目ごと・大問ごとの単元別配点の平均を集計し data/index/blueprint.json に書く。
推定点数(SCORE_ESTIMATE.md)の配点の型として使う。"""
import os, json, collections
EX = [f for f in os.listdir("data/exams") if not f.startswith("黒本") and any(y in f for y in ("2025","2026"))]
bp = {}
for subj in ("IA","IIBC"):
    exams = sorted(f for f in EX if f.startswith(subj+"_"))
    per_no = collections.defaultdict(lambda: collections.Counter())  # 大問番号 -> 単元 -> 点
    no_points = collections.defaultdict(list)
    for f in exams:
        d = json.load(open("data/exams/"+f))
        tot = collections.Counter()
        for dm in d["daimon"]:
            tot[dm["no"]] += dm["points"]
            for q in dm["questions"]:
                u = (q.get("a") or {}).get("unit") or "不明"
                per_no[dm["no"]][u] += q["points"]
        for n,p in tot.items(): no_points[n].append(p)
    n_ex = len(exams)
    bp[subj] = {"source_exams": [f[:-5] for f in exams], "daimon": {}}
    for n in sorted(per_no):
        bp[subj]["daimon"][str(n)] = {
            "points": round(sum(no_points[n])/len(no_points[n]), 1),
            "unit_points": {u: round(p/n_ex, 2) for u,p in per_no[n].most_common()},
        }
bp["IIBC"]["selection"] = {"required": ["1","2","3"], "choose": 3, "from": ["4","5","6","7"]}
bp["IA"]["selection"] = {"required": [str(n) for n in sorted(map(int, bp["IA"]["daimon"]))], "choose": 0, "from": []}
json.dump(bp, open("data/index/blueprint.json","w"), ensure_ascii=False, indent=1)
for s in bp:
    print(s, bp[s]["source_exams"])
    for n,v in bp[s]["daimon"].items(): print("  第",n,"問",v["points"],"点",v["unit_points"])
