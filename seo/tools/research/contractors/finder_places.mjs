/* Writes the place list and the source links on /construction-company-websites/ from PLACES in assets/js/job-finder.js,
 * so the page, its links and the lookup can't disagree.
 *   node seo/tools/research/contractors/finder_places.mjs
 */
import fs from 'node:fs';
import vm from 'node:vm';
const root = new URL('../../../../', import.meta.url);
vm.runInThisContext(fs.readFileSync(new URL('assets/js/job-finder.js', root), 'utf8'));
const P = globalThis.jobFinder.PLACES;
const keys = Object.keys(P).sort((a, b) => P[a].t.localeCompare(P[b].t));
const file = new URL('construction-company-websites/index.html', root);
let s = fs.readFileSync(file, 'utf8');
const put = (name, html) => { const re = new RegExp(`(<!-- ${name}: written by finder_places\\.mjs -->)[\\s\\S]*?(<!-- /${name} -->)`); if (!re.test(s)) throw new Error('no ' + name + ' comments'); s = s.replace(re, (m, a, b) => a + html + b); };
const pad = ' '.repeat(28);
put('places', `\n${pad}<select id="finder-place" name="place">\n${pad}    <option value="">Pick one</option>\n` + keys.map((k) => `${pad}    <option value="${k}">${P[k].t}</option>`).join('\n') + `\n${pad}    <option value="other">Somewhere else</option>\n${pad}</select>\n${pad}`);
put('files', `\n                <p class="table-note">The permits come from public files kept by ` + keys.map((k, i) => `${i === keys.length - 1 ? 'and ' : ''}<a class="text-link" href="${P[k].page}">${P[k].t}</a> (${P[k].until ? P[k].since + ' to ' + P[k].until : 'since ' + P[k].since})`).join(', ') + `. Detroit's has electrical, mechanical and plumbing permits only. Checked December 31, 2026.</p>\n                `);
fs.writeFileSync(file, s);
console.log(keys.length + ' places');
