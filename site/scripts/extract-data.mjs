// Pulls the research data out of the published single-file site (the source of truth until editing moves here).
// Usage: node scripts/extract-data.mjs [path/to/index.html]
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
const src = process.argv[2] || process.env.GUIDE_SRC || '../../propertytaxes/index.html';
const out = new URL('../src/data/guide.json', import.meta.url);
if (!existsSync(src)) { if (existsSync(out)) { console.log('extract-data: source not found, keeping committed guide.json'); process.exit(0); } throw new Error('No source at ' + src); }
const h = readFileSync(src, 'utf8');
const i = h.indexOf('>', h.indexOf('<script id="data"')) + 1, j = h.indexOf('</script>', i);
const data = JSON.parse(h.slice(i, j));
writeFileSync(out, JSON.stringify(data));
console.log(`extract-data: ${data.states.length} states, as of ${data.asof}`);
