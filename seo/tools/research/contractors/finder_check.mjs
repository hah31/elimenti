/* Asks every city file in assets/js/job-finder.js for a common word that's in plenty of company names, and prints
 * what a visitor would get. No contractor is named here: the repo is public.
 * Run it before changing PLACES and whenever a lookup is reported broken:
 *   NODE_USE_ENV_PROXY=1 node seo/tools/research/contractors/finder_check.mjs [place ...]
 */
import fs from 'node:fs';
import vm from 'node:vm';
vm.runInThisContext(fs.readFileSync(new URL('../../../../assets/js/job-finder.js', import.meta.url), 'utf8'));
const F = globalThis.jobFinder;
const WORD = { default: 'American' };
const want = process.argv.slice(2);
let bad = 0;
for (const k of Object.keys(F.PLACES).filter(k => !want.length || want.includes(k))) {
    const p = F.PLACES[k], name = WORD[k] || WORD.default, t = Date.now(); let R = [], err = '';
    const U = F.urls(p, name);
    for (let i = 0; i < U.length; i++) {
        try { const r = await fetch(U[i]); const j = await r.json(); if (!r.ok || j.error) err += JSON.stringify(j).slice(0, 160); R = R.concat(F.rows(p, j, name, i)); }
        catch (e) { err += String(e).slice(0, 120); }
    }
    const J = F.byAddress(R), x = J[0]; if (!J.length || err) bad++;
    console.log(`${J.length ? 'ok ' : 'NO '} ${p.t} | ${name} | ${((Date.now() - t) / 1000).toFixed(1)}s | ${R.length} permits, ${J.length} addresses, ${J.filter(j => j.home).length} homes ${err}`);
    if (x) console.log(`     ${x.date} | ${F.where(x)} | ${x.kinds.slice(0, 2).join(' / ')} | ${x.note.slice(0, 80)} | $${x.value}`);
}
process.exit(bad ? 1 : 0);
