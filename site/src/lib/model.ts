// Shared derivations for the three design directions (/a/, /b/, /c/): one data layer, three templates.
import { DATA, STATES, BY, FIELDS, LIMITS, PROTECTIONS, RELIEF, paras, signed, verdictOf, ballotResult } from './guide';
export { DATA, STATES, BY, FIELDS, LIMITS, PROTECTIONS, RELIEF, verdictOf, ballotResult };

const labelled = (t?: string) => paras(t).map((p) => { const m = p.match(/^([A-Z][^:]{2,40}):\s*(.*)$/); return m ? { h: m[1], t: m[2] } : { h: '', t: p }; });

/** Everything a state page needs, computed once. */
export function stateModel(s: any) {
  const worked = labelled(s.worked);
  const loop = labelled(s.loop);
  const reforms = paras(s.reforms).map((p) => { const m = p.match(/^(\d{4}(?:[–-]\d{2,4})?):\s*(.*)$/); return m ? { h: m[1], t: m[2] } : { h: '', t: p }; });
  const us = DATA.usRec, rec = s.rec, cpi = DATA.cpi;
  const xs: number[] = rec?.ser?.y || [];
  const st: number[] = rec?.ser?.pc || [];
  const usBy = Object.fromEntries((us.ser.y as number[]).map((y: number, i: number) => [y, us.ser.pc[i]]));
  const infl = xs.map((y) => (st[0] != null && cpi[y] ? +(st[0] * cpi[y] / cpi[xs[0]]).toFixed(1) : null));
  const growth = (a: (number | null)[]) => { const v = a.filter((x): x is number => x != null); return v.length > 1 ? signed((v[v.length - 1] / v[0] - 1) * 100, 0) : ''; };
  const series = [
    { name: s.name, short: s.ab + ' ' + growth(st), ys: st, tone: 'state' as const },
    { name: `${s.name} FY2002 level grown with inflation`, short: 'Inflation ' + growth(infl), ys: infl, tone: 'cpi' as const },
    { name: 'United States', short: 'U.S. ' + growth(us.ser.pc), ys: xs.map((y) => usBy[y] ?? null), tone: 'us' as const },
  ];
  const years = [...new Set(reforms.map((r) => (r.h.match(/\d{4}/) || [])[0]).filter(Boolean))].sort();
  const resByType: Record<string, any[]> = {};
  (s.res || []).forEach((r: any) => { (resByType[r.ty] ||= []).push(r); });
  const gov = s.gov || {};
  const govRows = ([['Counties', gov.county], ['Cities and towns', (gov.muni || 0) + (gov.town || 0)], ['School districts', gov.school], ['Special districts', gov.special]] as [string, number][]).filter(([, v]) => v);
  const inForce = (ks: string[]) => ks.filter((k) => s.f[k].s === 'Yes').length;
  const partOf = (ks: string[]) => ks.filter((k) => s.f[k].s === 'Partial').length;
  return { s, verdict: verdictOf(s), worked, workedRest: worked.slice(1), loop, reforms, years, xs, series, us, rec, resByType, gov, govRows, tt: s.tt || [], inForce, partOf };
}

/** The full text of a rule, as paragraphs, and its one-liner. */
export const ruleText = (r: any) => ({ syn: r.syn || r.sum || '', full: paras(r.t || [r.sum, r.more].filter(Boolean).join('\n')) });

/** Recurring workarounds found across the 50 state files, with states that show each. */
export const LEAKS: [string, string, string[]][] = [
  ['Overrides by the governing body', 'Some limits can be exceeded by a vote of the same board that wants the money.', ['NY', 'RI', 'NE']],
  ['Overrides by simple-majority vote', 'Voters can lift many caps with a bare majority, often at low-turnout special elections.', ['WA', 'MA', 'WI']],
  ['Exclusions for debt and pensions', 'Debt service and spikes in pension or health costs often sit outside the cap.', ['NJ', 'NY', 'RI']],
  ['Banked capacity', 'Unused room under a cap carries forward and can be spent later without a vote.', ['WA', 'ND', 'TX', 'SC', 'WI']],
  ['New construction on top', 'Revenue from new buildings is added on top of most levy limits.', ['NE', 'WA', 'TX']],
  ['Caps that reset on sale', 'Assessment caps often end when a home sells, so new buyers pay on full value.', ['CA', 'MI', 'NM', 'OK', 'SC']],
  ['Rate caps set far above the rates in use', 'A cap that sits well above what governments levy restrains nothing.', ['NC']],
  ['Shifts to sales taxes and fees', 'Where property taxes are held down, local governments lean on sales taxes and fees.', ['WA', 'LA', 'WY']],
  ['State money in place of limits', 'States pay part of local bills with credits and buy-downs while local levies keep growing.', ['NJ', 'NE', 'TX', 'PA']],
];

/** What each limit grabs, in two sentences. */
export const HOW: Record<string, string> = {
  spending: "Caps how fast a government's budget or general revenue can grow, often by inflation plus population. It is the broadest limit, and the rarest.",
  levy: 'Caps growth in the total property tax a government collects. Rates fall automatically when values rise faster than the cap.',
  assessment: "Caps how fast each property's taxable value can rise. Governments can still raise rates.",
  rate: 'Sets a maximum tax rate. Bills still rise with values unless the rate is rolled back.',
};

/** The $3,000-bill simulator: values rise V%, the government wants R% more. Caps at 3%. */
export function simulate(V: number, R: number) {
  return [
    ['No limit', Math.max(V, R)],
    ['Rate cap', V],
    ['Assessment cap', Math.max(Math.min(V, 3), R)],
    ['Levy limit', Math.min(Math.max(V, R), 3)],
    ['Truth in taxation', R],
  ] as [string, number][];
}

export const BALLOT = DATA.ballot.map((b: any) => ({ ...b, name: BY[b.ab]?.name || b.ab, result: ballotResult(b) }));

/** Small per-state payload for client-side compare and filters (no long text). */
export const COMPACT = STATES.map((s: any) => ({
  ab: s.ab, name: s.name, yes: s.yes, part: s.part, v: verdictOf(s) || '',
  pc: s.rec?.pc2024 ?? null, g: s.rec?.real_pc_2002_2024 ?? null, rate: s.tf?.rate ?? null,
  f: Object.fromEntries(Object.entries(s.f).map(([k, r]: any) => [k, [r.s, r.syn || r.sum || '']])),
}));
export const VCOUNT = { Worked: STATES.filter((s: any) => verdictOf(s) === 'Worked').length, Partly: STATES.filter((s: any) => verdictOf(s) === 'Partly').length, Failed: STATES.filter((s: any) => verdictOf(s) === 'Failed').length };

import { GRID, TIERS, tierOf, NATIONAL, slug } from './guide';
export { GRID, TIERS, NATIONAL, slug };
/** Props for the MapExplorer island, with links into one direction's state pages. */
export function mapProps(prefix: string) {
  const states = STATES.map((s: any) => ({
    ab: s.ab, name: s.name, href: `${prefix}/state/${slug(s.ab)}/`, yes: s.yes, part: s.part, tier: tierOf(s),
    f: Object.fromEntries(['spending', 'levy', 'assessment', 'rate', 'tnt', 'subsidies'].map((k) => [k, { s: s.f[k].s }])),
    syn: Object.fromEntries(LIMITS.map((k) => [k, s.f[k].syn || s.f[k].sum])),
    verdict: verdictOf(s), workedSyn: s.workedSyn, pc: s.rec?.pc2024, grow: s.rec?.real_pc_2002_2024, pcRank: s.rec?.pcRank, yr: s.rec?.ser?.y?.at(-1),
  }));
  const counts = Object.fromEntries(LIMITS.map((k) => [k, { yes: NATIONAL.yes(k), part: NATIONAL.part(k) }]));
  return { states, grid: GRID, counts, tiers: TIERS };
}
export const HERO_H1 = 'Is anything stopping your property taxes from rising?';
const ALL4 = STATES.filter((s: any) => LIMITS.every((k) => s.f[k].s === 'Yes'));
const NONE = STATES.filter((s: any) => LIMITS.every((k) => s.f[k].s !== 'Yes')).length;
const allFour = ALL4.length === 1 ? `${ALL4[0].name} is the only state with all four in force.` : `${ALL4.length} states have all four in force.`;
export const HERO_DEK = `States can hold property taxes down four ways: cap local spending, cap the total levy, cap assessed values or cap tax rates. ${allFour} ${NONE} states have none fully in force, and nearly every limit has a way around it.`;
export const MAP_H = 'Interactive 50-State Map';
export const MAP_CAP = 'Select one of the 4 limits to color the map according to that limitation.';
