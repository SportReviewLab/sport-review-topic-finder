// Daily updater for the open-source site (run by .github/workflows/deploy.yml, or by hand: node scripts/update_live.mjs).
// Fetches sport-related reviews newly indexed in PubMed since the last run, classifies them with the same rules as the page
// (scripts/core.cjs is generated from src/core.js), and writes data/live.json. No dependencies; Node 18+.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const { compileQ, recFrom, parsePubmedXml } = require('./core.cjs');
const BASE = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/';
const KEY = process.env.NCBI_API_KEY || '';
const GAP = KEY ? 120 : 360; // NCBI: 3 requests/s without a key, 10 with one
let last = 0;
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function get(ep, params, text) {
  for (let k = 0; k < 6; k++) {
    const w = GAP - (Date.now() - last); if (w > 0) await sleep(w); last = Date.now();
    const q = new URLSearchParams({ ...params, tool: 'sport-review-topic-finder', ...(KEY ? { api_key: KEY } : {}) });
    try {
      const r = await fetch(BASE + ep + '?' + q.toString());
      if (r.status === 429 || r.status >= 500) { await sleep(1500 * (k + 1)); continue; }
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return text ? await r.text() : await r.json();
    } catch (e) { if (k === 5) throw e; await sleep(1500 * (k + 1)); }
  }
}

const ds = d => `${d.getUTCFullYear()}/${String(d.getUTCMonth() + 1).padStart(2, '0')}/${String(d.getUTCDate()).padStart(2, '0')}`;
const A = JSON.parse(readFileSync(join(ROOT, 'data/topics.json'), 'utf8'));
const FTR = A.topics.map(t => compileQ(t.query));
const BTR = (A.broadQ || []).map(compileQ);
const livePath = join(ROOT, 'data/live.json');
const L = existsSync(livePath) ? JSON.parse(readFileSync(livePath, 'utf8')) : { recs: [] };
if (L.snapshot && L.snapshot !== A.snapshot) { L.recs = []; L.last = null; } // a new snapshot already contains them
const have = new Map((L.recs || []).map(r => [r.p, r]));
const from = L.last || A.liveStart, to = ds(new Date());
console.log(`Fetching PubMed entries ${from} → ${to}`);

const ids = new Set();
for (const q of A.liveQ) {
  for (let start = 0; start < 50000; start += 5000) {
    const j = await get('esearch.fcgi', { db: 'pubmed', term: q, retmode: 'json', retmax: '5000', retstart: String(start), datetype: 'edat', mindate: from, maxdate: to });
    const r = j.esearchresult || {}; if (r.ERROR) throw new Error(r.ERROR);
    (r.idlist || []).forEach(x => ids.add(String(x)));
    if (start + 5000 >= (+r.count || 0)) break;
  }
}
const fresh = [...ids].filter(p => !have.has(p) && +p > (A.snapMax || 0));
console.log(`${ids.size} hits, ${fresh.length} new`);
for (let i = 0; i < fresh.length; i += 200) {
  const xml = await get('efetch.fcgi', { db: 'pubmed', id: fresh.slice(i, i + 200).join(','), retmode: 'xml' }, true);
  for (const a of parsePubmedXml(xml)) { const r = recFrom(a, FTR, BTR); if (r.p) { if (!r.d) r.d = to; have.set(r.p, r); } }
}
const recs = [...have.values()].sort((a, b) => (b.d || '').localeCompare(a.d || '') || (+b.p) - (+a.p));
writeFileSync(livePath, JSON.stringify({ snapshot: A.snapshot, last: to, at: new Date().toISOString(), n: recs.filter(r => !r.x).length, recs }));
console.log(`data/live.json: ${recs.length} records (${recs.filter(r => !r.x).length} sport-related)`);
