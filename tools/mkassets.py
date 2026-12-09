# 產生 assets.json：遊戲開機要下載到手機的資源清單（每次推送前執行）
import json, hashlib, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
files = set()
for x in json.load(open('art/manifest.json', encoding='utf-8')):
    if x.get('top') and x.get('kind') != 'lord':
        files.add('art/' + x['file'])
src = open('index.html', encoding='utf-8').read()
m = re.search(r"const OFFART=\{([^}]*)\}", src)
if m:
    files |= set(re.findall(r"'(art/[^']+)'", m.group(1)))
for d in ('bea', 'city', 'fx'):
    for f in os.listdir(d):
        if re.search(r'\.(jpg|jpeg|png|webp|mp4|m4a)$', f, re.I):
            files.add(d + '/' + f)
out = []
for p in sorted(files):
    if not os.path.exists(p):
        continue
    b = open(p, 'rb').read()
    out.append({'p': p, 'h': hashlib.md5(b).hexdigest()[:10], 's': len(b)})
json.dump({'f': out}, open('assets.json', 'w'), separators=(',', ':'))
print(len(out), 'files', round(sum(x['s'] for x in out) / 1e6, 1), 'MB')
