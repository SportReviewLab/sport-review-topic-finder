"""Minimal NCBI E-utilities client (stdlib only) with pacing and retries.
Used to pre-compute the literature-guidance checks. Same filters as the page's workbench."""
import json, time, urllib.parse, urllib.request, urllib.error

BASE = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
TOOL = 'sport-review-topic-finder'
_last = [0.0]

REV = ' AND (review[pt] OR "systematic review"[pt] OR "meta-analysis"[pt])'
SR = ' AND ("systematic review"[pt] OR "meta-analysis"[pt])'
PRIM = ' NOT (review[pt] OR "systematic review"[pt] OR "meta-analysis"[pt])'
RCT = ' AND "randomized controlled trial"[pt]'


def _get(ep, params, tries=6):
    params = dict(params, tool=TOOL)
    url = BASE + ep + '?' + urllib.parse.urlencode(params)
    for k in range(tries):
        wait = 0.36 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(url, timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (k + 1))
                continue
            raise
        except Exception:
            time.sleep(1.5 * (k + 1))
    raise RuntimeError('E-utilities failed: ' + url[:200])


def esearch(term, retmax=0, mindate=None, maxdate=None, datetype='pdat', sort=None, retstart=0):
    p = {'db': 'pubmed', 'term': term, 'retmode': 'json', 'retmax': retmax, 'retstart': retstart}
    if mindate or maxdate:
        p.update(datetype=datetype, mindate=mindate or '1800', maxdate=maxdate or '3000')
    if sort:
        p['sort'] = sort
    j = json.loads(_get('esearch.fcgi', p))
    r = j.get('esearchresult', {})
    if 'ERROR' in r:
        raise RuntimeError(r['ERROR'])
    return int(r.get('count', 0)), r.get('idlist', []), r.get('querytranslation', '')


def count(term, **kw):
    return esearch(term, 0, **kw)[0]


def esummary(ids):
    out = []
    for i in range(0, len(ids), 150):
        chunk = ids[i:i + 150]
        j = json.loads(_get('esummary.fcgi', {'db': 'pubmed', 'id': ','.join(chunk), 'retmode': 'json'}))
        res = j.get('result', {})
        for pid in res.get('uids', []):
            d = res[pid]
            doi = next((a['value'] for a in d.get('articleids', []) if a.get('idtype') == 'doi'), '')
            out.append({'p': pid, 't': d.get('title', ''), 'ja': d.get('source', ''), 'jn': d.get('fulljournalname', ''),
                        'nlm': d.get('nlmuniqueid', ''), 'dt': (d.get('sortpubdate', '') or '')[:10].replace('/', '-'),
                        'pt': d.get('pubtype', []), 'doi': doi})
    return out
