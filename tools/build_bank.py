"""アプリ用の問題バンクと要約データを作る(トークン0、スクリプトのみ)。
出力: app/bank.json(確認問題)、app/meta.json(スキル・単元・時短スキル)"""
import json, glob, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda p: json.load(open(os.path.join(R, p)))
qi = {}
for l in open(os.path.join(R, 'data/index/questions.jsonl')):
    r = json.loads(l); qi[r['id']] = r
skills = J('data/taxonomy/skills.json')
alias = {}
for s in skills:
    alias[s['id']] = s['id']
    for a in s.get('aliases', []):
        alias[a] = s['id']

def split(t):
    t = re.sub(r'^【[^】]*】\s*', '', t.strip())
    t = re.sub(r'[((](python|numpy|sympy)?[^))]*検算[^))]*[))]', '', t)
    for k in ('答え:', '答え:', '答:', '→答', ' → ', '→'):
        if k in t:
            q, a = t.split(k, 1); return q.strip(' 。'), a.strip(' 。')
    return None

bank, seen = [], set()
for f in sorted(glob.glob(os.path.join(R, 'data/exams/*.json'))):
    d = json.load(open(f))
    for dm in d['daimon']:
        for q in dm['questions']:
            a = q.get('a') or {}
            if q.get('old_curriculum_only') or not a: continue
            ix = qi.get(q['id'], {})
            sk = [s for s in ix.get('skill_ids', []) if s in alias]
            m = a.get('mastery_check_ideas') or []
            if isinstance(m, str): m = [m]
            for t in m:
                p = split(t)
                if not p or len(p[0]) < 8 or p[0] in seen: continue
                seen.add(p[0])
                bank.append({'id': f"m{len(bank)}", 'u': ix.get('unit'), 'sk': sk[:4],
                             'q': p[0], 'a': p[1], 'src': q['id'], 'sec': 180,
                             'tg': q.get('strategy_tags') or [], 'ttl': dm.get('title', '')})
for subj in ('IA', 'IIBC'):
    for u in J(f'analysis/skills_{subj}.json')['units']:
        for s in u['skills']:
            if s.get('example_problem') and s.get('answer') and s['id'] in alias:
                bank.append({'id': f"e{len(bank)}", 'u': skills[[x['id'] for x in skills].index(alias[s['id']])]['unit'],
                             'sk': [alias[s['id']]], 'q': s['example_problem'], 'a': s['answer'],
                             'sol': s.get('solution_short', ''), 'src': 'example', 'sec': 240})
# 時短スキル(新課程の小問の time_tips を攻略スキル9分類ごとに)
tips = {}
for f in sorted(glob.glob(os.path.join(R, 'data/exams/*.json'))):
    d = json.load(open(f))
    for dm in d['daimon']:
        for q in dm['questions']:
            a = q.get('a') or {}
            if not a or q.get('old_curriculum_only'): continue
            ix = qi.get(q['id'], {})
            for t in a.get('time_tips') or []:
                if not isinstance(t, dict) or not t.get('tip') or str(t['tip']).startswith('なし'): continue
                for tag in (q.get('strategy_tags') or ['その他'])[:1]:
                    tips.setdefault(tag, []).append({'tip': t['tip'], 'when': t.get('conditions', ''),
                        'risk': t.get('risk', ''), 'src': q['id'], 'new': ix.get('new_curriculum', False)})
for k in tips:
    tips[k].sort(key=lambda x: not x['new']); tips[k] = tips[k][:60]
units = {}
for s in skills:
    units.setdefault(s['unit'], {'subject': s['subject'], 'skills': []})['skills'].append(s['id'])
names = {}
for subj in ('IA', 'IIBC'):
    for f in glob.glob(os.path.join(R, 'data/taxonomy/units/*.json')):
        u = json.load(open(f)); names[u['unit']] = u['name']
names.update({s['unit']: names.get(s['unit'], s['unit']) for s in skills})
meta = {'skills': {s['id']: {'n': s['name'], 'd': s['description'], 'imp': s['importance'], 'u': s['unit'],
                             'x': s.get('cross_skills', []), 'dep': s.get('depends_on', []), 'c': s.get('count_new', 0), 'di': s.get('diagnostic_idea', '')} for s in skills},
        'units': {k: {'name': names.get(k, k), **v} for k, v in units.items()},
        'tips': tips, 'blueprint': J('data/index/blueprint.json')}
# 旧スキル表の「よくある誤り」「公式」を新しい単元IDに対応づける
from collections import Counter as _C
for subj in ('IA', 'IIBC'):
    for ou in J(f'analysis/skills_{subj}.json')['units']:
        tu = _C(alias[x['id']].rsplit('.', 1)[0] for x in ou['skills'] if x['id'] in alias).most_common(1)
        if not tu or tu[0][0] not in meta['units']: continue
        mu = meta['units'][tu[0][0]]
        mu.setdefault('mis', []).extend({'n': m['name'], 'type': m.get('cause_type', ''), 'sym': m.get('symptom', ''), 'wrong': m.get('typical_wrong_answer', '')} for m in ou.get('mistakes', []))
        mu.setdefault('f', []).extend(ou.get('formulas', [])[:15])
# スキルごとに、よく使う時短スキル(攻略スキル9分類)を数える
_tg = {}
for r in qi.values():
    for sid in r.get('skill_ids') or []:
        for t in r.get('strategy_tags') or []:
            _tg.setdefault(sid, _C()).update([t])
for sid, c in _tg.items():
    if sid in meta['skills']:
        meta['skills'][sid]['tg'] = [t for t, _ in c.most_common(3)]
json.dump(bank, open(os.path.join(R, 'app/bank.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(meta, open(os.path.join(R, 'app/meta.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print('問題', len(bank), '単元別', Counter(b['u'] for b in bank).most_common(30))
print('スキルが付いていない', sum(not b['sk'] for b in bank), '時短', {k: len(v) for k, v in tips.items()})
