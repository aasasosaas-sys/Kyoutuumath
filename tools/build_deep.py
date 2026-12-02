"""Claude への依頼に添える「過去問の分析の抜粋」をスキルごとに作る。
出力: app/deep.json  {スキルID: [{src, title, thought, trig, wrong, causes, diag}, ...]}(1スキル3問まで、新課程を優先)"""
import json, glob, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cut = lambda s, n=320: (s if len(s) <= n else s[:n] + '…')
qi = {}
for l in open(os.path.join(R, 'data/index/questions.jsonl')):
    r = json.loads(l); qi[r['id']] = r
cand = {}
for f in sorted(glob.glob(os.path.join(R, 'data/exams/*.json'))):
    d = json.load(open(f))
    for dm in d['daimon']:
        for q in dm['questions']:
            a, ix = q.get('a') or {}, qi.get(q['id'], {})
            if not a or q.get('old_curriculum_only'): continue
            ex = {
                'src': q['id'], 'title': dm.get('title', ''),
                'thought': cut(str(a.get('thought_process', ''))),
                'trig': [cut(str(t), 120) for t in (a.get('formula_triggers') or [])[:3]],
                'wrong': [cut(f"{w.get('mark','')}={w.get('wrong','')}: {w.get('thinking','')}", 160) for w in (a.get('expected_wrong_answers') or [])[:3] if isinstance(w, dict)],
                'causes': [cut(f"{c.get('cause','')}({c.get('category','')})", 120) for c in (a.get('wrong_causes') or [])[:3] if isinstance(c, dict)],
                'diag': cut(str(a.get('diagnosis_method', '')), 400),
            }
            rank = (0 if ix.get('new_curriculum') else 1, 1 if q.get('ocr_uncertain') else 0, -ix.get('year', 0))
            for sid in ix.get('skill_ids') or []:
                cand.setdefault(sid, []).append((rank, ex))
deep = {sid: [e for _, e in sorted(v, key=lambda x: x[0])[:3]] for sid, v in cand.items()}
json.dump(deep, open(os.path.join(R, 'app/deep.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('スキル', len(deep), 'サイズ', os.path.getsize(os.path.join(R, 'app/deep.json')) // 1024, 'KB')
