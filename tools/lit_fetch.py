"""Run the literature-guidance checks against PubMed E-utilities and save raw results."""
import json, sys, time
from wb_defs import build_query
from eu import esearch, count, esummary, REV, SR, PRIM, RCT
from lit_defs import ITEMS

YN = 2026
Y3, Y5, P0, P1 = str(YN - 2), str(YN - 4), str(YN - 9), str(YN - 5)
YEARS = list(range(2016, 2026))
OUT = 'cache/lit_raw.json'
only = set(sys.argv[1:])

def metrics(q, full=True):
    r = {'q': q}
    r['srAll'] = count(q + SR)
    r['sr3'] = count(q + SR, mindate=Y3)
    r['p5'] = count(q + PRIM, mindate=Y5)
    r['rct'] = count(q + RCT)
    if full:
        r['pp'] = count(q + PRIM, mindate=P0, maxdate=P1)
        r['revAll'] = count(q + REV)
    # newest systematic reviews / meta-analyses (all years) to read and to date the latest one
    n, ids, _ = esearch(q + SR, retmax=12, sort='pub_date')
    r['srList'] = esummary(ids) if ids else []
    r['lastSR'] = r['srList'][0]['dt'] if r['srList'] else None
    if r['lastSR']:
        r['since'] = count(q + PRIM, mindate=r['lastSR'].replace('-', '/'))
    return r

res = {}
try:
    res = json.load(open(OUT))
except Exception:
    pass
t0 = time.time()
for it in ITEMS:
    if only and it['id'] not in only:
        continue
    q, anc, use = build_query(it['base'])
    if not q:
        print('TOO MANY OPS', it['id']); continue
    r = metrics(q)
    r['spb'] = use
    r['trend'] = [count(q + REV, mindate=str(y), maxdate=str(y)) for y in YEARS]
    # journals of recent reviews (2022+), up to 200
    n, ids, _ = esearch(q + REV, retmax=200, mindate=Y5, sort='pub_date')
    r['rev5'] = n
    summ = esummary(ids) if ids else []
    jc = {}
    for s in summ:
        jc[s['nlm']] = jc.get(s['nlm'], 0) + 1
    r['jc'] = jc
    r['recent'] = summ[:15]
    r['angles'] = {}
    for a in it['angles']:
        qa, anca, usea = build_query(a[3])
        if not qa:
            print('TOO MANY OPS', it['id'], a[0]); continue
        ra = metrics(qa, full=False)
        ra['spb'] = usea
        r['angles'][a[0]] = ra
    res[it['id']] = r
    json.dump(res, open(OUT, 'w'), ensure_ascii=False)
    print(it['id'], 'done', round(time.time() - t0), 's', 'srAll', r['srAll'], 'sr3', r['sr3'], 'p5', r['p5'], flush=True)
print('ALL DONE', round(time.time() - t0))
