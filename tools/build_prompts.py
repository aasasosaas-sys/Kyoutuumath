"""docs/AI_PROMPTS.md の ```text ブロックを app/prompts.json にする。"""
import json, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = open(os.path.join(R, 'docs/AI_PROMPTS.md'), encoding='utf-8').read()
out = {k: v.strip('\n') for k, v in re.findall(r'^## (\w+)\s*\n+```text\n(.*?)\n```', t, flags=re.S | re.M)}
json.dump(out, open(os.path.join(R, 'app/prompts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(sorted(out))
