"""Print the vote so far: python3 results.py   (reads slowly; the counter allows 30 requests in 10 seconds)"""
import json, re, time, urllib.request, urllib.error
NS = 'patrick-hanley-stories-ranked'
items = json.loads(re.search(r'const items=(\[\[.*?\]\])', open('index.html').read().replace('/*NEW*/', '')).group(1))
def get(key):
    for n in range(8):
        try:
            req = urllib.request.Request(f'https://abacus.jasoncameron.dev/get/{NS}/{key}', headers={'User-Agent': 'curl/8'})
            return json.load(urllib.request.urlopen(req, timeout=15)).get('value', 0)
        except urllib.error.HTTPError as e:
            if e.code == 404: return 0
            time.sleep(3 * (n + 1))
    return None
rows = []
for i, name in items:
    rows.append((get(i + '-pts'), get(i + '-first'), name)); time.sleep(0.8)
for pts, first, name in sorted(rows, key=lambda r: (-(r[0] or 0), -(r[1] or 0))):
    print(f'{pts!s:>5} points  {first!s:>3} first places  {name}')
print('ballots:', sum(r[1] or 0 for r in rows))
