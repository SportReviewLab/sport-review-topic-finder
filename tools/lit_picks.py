"""Workbench-equivalent PubMed metrics for each pick/angle/avoid item (same filters and windows as the page)."""
import json, time
from wb_defs import build_query
from eu import esearch, count, esummary, REV, SR, PRIM, RCT
from lit_picks_defs import PICKS
YN = 2026
Y3, Y5, P0, P1 = str(YN - 2), str(YN - 4), str(YN - 9), str(YN - 5)
out = {}
t0 = time.time()
for k, d in PICKS.items():
    b = d['blocks']
    q, anc, use = build_query([b['A'], b['B'], b['C'], b['D']])
    if not q:
        print('TOO MANY', k); continue
    r = {'q': q, 'spb': use}
    r['srAll'] = count(q + SR); r['sr3'] = count(q + SR, mindate=Y3)
    r['p5'] = count(q + PRIM, mindate=Y5); r['pp'] = count(q + PRIM, mindate=P0, maxdate=P1); r['rct'] = count(q + RCT)
    n, ids, _ = esearch(q + SR, retmax=6, sort='pub_date')
    s = esummary(ids) if ids else []
    r['lastSR'] = s[0]['dt'][:7] if s else None
    r['since'] = count(q + PRIM, mindate=s[0]['dt'].replace('-', '/')) if s else None
    n, ids, _ = esearch(q + REV, retmax=120, mindate=Y5, sort='pub_date')
    r['rev5'] = n
    jc = {}
    for x in (esummary(ids) if ids else []):
        jc[x['nlm']] = jc.get(x['nlm'], 0) + 1
    r['jc'] = jc
    out[k] = r
    print(k, round(time.time() - t0), 's', {x: r[x] for x in ('srAll', 'sr3', 'p5', 'pp', 'rct', 'lastSR', 'since', 'rev5')}, flush=True)
json.dump(out, open('cache/lit_picks_raw.json', 'w'))
