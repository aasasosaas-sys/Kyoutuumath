"""data/exams の大問構造から、単元ごとの「本番の大問の設計図」を app/models.json に作る。
新課程(2025年度以降)の本試・追試・黒本だけを使う。問題文や図は入れず、構造(小問の流れ・誘導・難易度・連鎖)だけを入れる。
使い方: python3 tools/build_models.py
"""
import json, glob, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = {}
def rank(path):
    n = os.path.basename(path)
    y = int(re.search(r'20(\d\d)', n).group(0))
    return (0 if '黒本' not in n else 1, -y, 0 if '本試' in n else 1)
files = [f for f in glob.glob(os.path.join(R, 'data/exams/*.json')) if re.search(r'202[5-9]', os.path.basename(f))]
for f in sorted(files, key=rank):
    d = json.load(open(f, encoding='utf-8'))
    src = os.path.basename(f)[:-5].replace('_', ' ')
    for dm in d.get('daimon', []):
        qs = dm.get('questions', [])
        if len(qs) < 3:
            continue
        st = dm.get('structure', {}) or {}
        lines = [f"【{src} 第{dm.get('no')}問{dm.get('sub') or ''}】{dm.get('title','')}(配点{dm.get('points','?')}、目安{round((dm.get('recommended_time_sec') or 0)/60)}分、小問{len(qs)}個、マーク{sum(len(q.get('marks',[])) for q in qs)}個)"]
        for i, q in enumerate(qs, 1):
            a = q.get('a', {})
            lines.append(f"  Q{i}[{a.get('difficulty','?')}・マーク{len(q.get('marks',[]))}] 誘導の意図: {str(a.get('guidance_intent',''))[:140]} / 前の利用: {str(a.get('use_previous',''))[:100]}")
        deps = st.get('dependencies', [])
        if deps:
            lines.append('  依存: ' + ' / '.join(f"{x.get('from')}→{x.get('to')}({x.get('kind')}) {str(x.get('note',''))[:70]}" for x in deps[:8]))
        if st.get('chain_risk'):
            lines.append('  連鎖: ' + str(st['chain_risk'])[:200])
        text = '\n'.join(lines)
        for u in dm.get('units', [])[:2]:
            L = out.setdefault(u, [])
            if len(L) < 4:
                L.append(text)
json.dump(out, open(os.path.join(R, 'app/models.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print({k: len(v) for k, v in sorted(out.items())})
