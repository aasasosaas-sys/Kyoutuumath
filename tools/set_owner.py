"""このアプリを自分用にするとき、問題作成タスクの ID とアプリの URL を書きかえる。
使い方: python3 tools/set_owner.py --trigger trig_xxx --artifact https://claude.ai/artifact/xxx
"""
import argparse, re, pathlib

ap = argparse.ArgumentParser()
ap.add_argument('--trigger', required=True)
ap.add_argument('--artifact', required=True)
a = ap.parse_args()
assert re.fullmatch(r'trig_[A-Za-z0-9]+', a.trigger), 'trigger は trig_ で始まる ID'
assert re.fullmatch(r'https://claude\.ai/(code/)?artifact/[A-Za-z0-9-]+', a.artifact), 'artifact は claude.ai の URL'

root = pathlib.Path(__file__).resolve().parent.parent
p = root / 'app' / 'index.html'
s = p.read_text()
s, n = re.subn(r"const TRIG='trig_[A-Za-z0-9]+';", f"const TRIG='{a.trigger}';", s)
assert n == 1, 'index.html の TRIG が見つかりません'
p.write_text(s)

c = root / 'CLAUDE.md'
t = c.read_text()
t = re.sub(r'https://claude\.ai/(code/)?artifact/[A-Za-z0-9-]+', a.artifact, t)
t = re.sub(r'trig_[A-Za-z0-9]+', a.trigger, t)
c.write_text(t)
print('書きかえました:', a.trigger, a.artifact)
