// Quality gate: the deploy only runs if every check here passes.
import { readFileSync, statSync, existsSync } from 'node:fs';

const html = readFileSync('site/index.html', 'utf8');
const failures = [];
const check = (name, ok, detail = '') => {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${ok || !detail ? '' : `: ${detail}`}`);
  if (!ok) failures.push(name);
};

// every internal link must point to an element that exists
const ids = [...html.matchAll(/\sid="([^"$]+)"/g)].map(m => m[1]);
const targets = [...html.matchAll(/href="#([^"$]+)"/g)].map(m => m[1]);
const broken = targets.filter(t => !ids.includes(t));
check('Internal links work', !broken.length, broken.join(', '));

// no repeated ids
const repeated = ids.filter((id, i) => ids.indexOf(id) !== i);
check('Ids are unique', !repeated.length, repeated.join(', '));

// English and Portuguese must come in equal numbers
const count = lang => (html.match(new RegExp(`<span lang="${lang}">`, 'g')) || []).length;
check('Every text has both languages', count('en') === count('pt'), `${count('en')} en, ${count('pt')} pt`);

// external links must use https
const insecure = html.match(/href="http:\/\/[^"]+/g) || [];
check('External links use https', !insecure.length, insecure.join(', '));

// structured data must be valid JSON
const ld = html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s);
let valid = false;
try { valid = JSON.parse(ld[1])['@type'] === 'Person'; } catch {}
check('Structured data is valid', valid);

// the files the page needs are there, within a size budget
const budget = { 'site/index.html': 80, 'site/create-quest.js': 900, 'site/_headers': 5, 'site/share.png': 300, 'site/Pedro-Oliveira-CV.pdf': 300, 'site/Pedro-Oliveira-CV-EN.pdf': 300 };
for (const [file, kb] of Object.entries(budget)) {
  const size = existsSync(file) ? Math.ceil(statSync(file).size / 1024) : -1;
  check(`${file} within ${kb} KB`, size >= 0 && size <= kb, size < 0 ? 'missing' : `${size} KB`);
}

if (failures.length) {
  console.error(`\n${failures.length} check(s) failed. Nothing was deployed.`);
  process.exit(1);
}
console.log('\nAll checks passed.');
