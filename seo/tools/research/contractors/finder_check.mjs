/* Asks every city file in assets/js/job-finder.js for a contractor known to be in it, and prints what a visitor would get.
 * Run it before changing PLACES and whenever a lookup is reported broken:
 *   NODE_USE_ENV_PROXY=1 node seo/tools/research/contractors/finder_check.mjs [place ...]
 */
import fs from 'node:fs';
import vm from 'node:vm';
vm.runInThisContext(fs.readFileSync(new URL('../../../../assets/js/job-finder.js', import.meta.url), 'utf8'));
const F = globalThis.jobFinder;
const KNOWN = { chicago: 'Walsh Construction', nyc: 'Structure Tone', philadelphia: 'Hunter Roberts Construction', dallas: 'Baker Brothers Plumbing', austin: 'Harvey Cleary Builders', miami: 'Coastal Construction', orlando: 'Frank Gay Services', seattle: 'Lease Crutcher Lewis', denver: 'Interlock Construction', minneapolis: 'Knutson Construction', nashville: 'CIP Construction', raleigh: 'Clancy & Theys Construction', sandiego: 'Sun Coast Construction', cincinnati: 'Messer Construction', kansascity: 'JE Dunn Construction', neworleans: 'Broadmoor LLC', batonrouge: 'Buquet & LeBlanc', mesa: 'Goettl', honolulu: 'Hawaiian Dredging Construction', detroit: 'WM Electrical' };
const want = process.argv.slice(2);
let bad = 0;
for (const k of Object.keys(F.PLACES).filter(k => !want.length || want.includes(k))) {
    const p = F.PLACES[k], t = Date.now(); let R = [], err = '';
    const U = F.urls(p, KNOWN[k]);
    for (let i = 0; i < U.length; i++) {
        try { const r = await fetch(U[i]); const j = await r.json(); if (!r.ok || j.error) err += JSON.stringify(j).slice(0, 160); R = R.concat(F.rows(p, j, KNOWN[k], i)); }
        catch (e) { err += String(e).slice(0, 120); }
    }
    const J = F.byAddress(R), x = J[0]; if (!J.length || err) bad++;
    console.log(`${J.length ? 'ok ' : 'NO '} ${p.t} | ${KNOWN[k]} | ${((Date.now() - t) / 1000).toFixed(1)}s | ${R.length} permits, ${J.length} addresses, ${J.filter(j => j.home).length} homes ${err}`);
    if (x) console.log(`     ${x.date} | ${F.where(x)} | ${x.kinds.slice(0, 2).join(' / ')} | ${x.note.slice(0, 80)} | $${x.value} | ${[...new Set(R.map(r => r.who))].slice(0, 3).join('; ')}`);
}
process.exit(bad ? 1 : 0);
