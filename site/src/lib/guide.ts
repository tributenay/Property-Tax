// One place that reads the research data and names its parts.
import raw from '../data/guide.json';

export type Status = 'Yes' | 'Partial' | 'No';
export interface Rule { s: Status; syn?: string; sum?: string; more?: string; t?: string; q?: string; a?: string }
export interface Field { k: string; short: string; long: string; group: string; pol: 'protect' | 'harm' | 'neutral'; help: string }
export type State = any;

export const DATA: any = raw;
export const STATES: State[] = DATA.states;
export const BY: Record<string, State> = Object.fromEntries(STATES.map((s) => [s.ab, s]));
export const FIELDS: Record<string, Field> = Object.fromEntries(DATA.fields.map((f: Field) => [f.k, f]));

export const LIMITS = ['spending', 'levy', 'assessment', 'rate'] as const;
export const PROTECTIONS = ['tnt', 'rollback', 'supermajority', 'november', 'use_restrictions'];
export const RELIEF = ['schools', 'homestead', 'credits', 'subsidies', 'statewide'];
export const LETTER: Record<string, string> = { spending: 'S', levy: 'L', assessment: 'A', rate: 'R' };

/* Five tiers, strongest first: the color a state takes on the map */
export const TIERS = [
  { k: 't1', name: 'Spending limit', d: 'A spending limit in force' },
  { k: 't2', name: 'Levy limit', d: 'A levy limit, no spending limit' },
  { k: 't3', name: 'Assessment or rate cap', d: 'Only an assessment or rate cap' },
  { k: 't4', name: 'Partial limits only', d: 'Nothing fully in force' },
  { k: 't5', name: 'No limits', d: 'None of the four, even in part' },
];
export function tierOf(s: State): string {
  const f = (k: string) => s.f[k].s;
  if (f('spending') === 'Yes') return 't1';
  if (f('levy') === 'Yes') return 't2';
  if (f('assessment') === 'Yes' || f('rate') === 'Yes') return 't3';
  if (LIMITS.some((k) => f(k) === 'Partial')) return 't4';
  return 't5';
}

/* Tile positions for the 50-state grid map */
export const GRID: Record<string, [number, number]> = {AK:[0,0],ME:[11,0],WI:[6,1],VT:[10,1],NH:[11,1],WA:[1,2],ID:[2,2],MT:[3,2],ND:[4,2],MN:[5,2],IL:[6,2],MI:[7,2],NY:[9,2],MA:[10,2],OR:[1,3],NV:[2,3],WY:[3,3],SD:[4,3],IA:[5,3],IN:[6,3],OH:[7,3],PA:[8,3],NJ:[9,3],CT:[10,3],RI:[11,3],CA:[1,4],UT:[2,4],CO:[3,4],NE:[4,4],MO:[5,4],KY:[6,4],WV:[7,4],VA:[8,4],MD:[9,4],DE:[10,4],AZ:[2,5],NM:[3,5],KS:[4,5],AR:[5,5],TN:[6,5],NC:[7,5],SC:[8,5],OK:[4,6],LA:[5,6],MS:[6,6],AL:[7,6],GA:[8,6],HI:[0,7],TX:[4,7],FL:[9,7]};

export const ordinal = (n: number) => { const v = n % 100; return n + ((v >= 11 && v <= 13) ? 'th' : ({ 1: 'st', 2: 'nd', 3: 'rd' } as any)[n % 10] || 'th'); };
export const usd = (v: number) => '$' + Math.round(v).toLocaleString('en-US');
export const signed = (v: number, d = 1) => { const r = +v.toFixed(d); return (r > 0 ? '+' : r < 0 ? '−' : '') + Math.abs(r).toFixed(d) + '%'; };
export const statusWord = (k: string, st: Status) => {
  if (k === 'subsidies') return st === 'Yes' ? 'Yes' : st === 'Partial' ? 'Some' : 'None';
  return st === 'Yes' ? 'In force' : st === 'Partial' ? 'Partial' : 'None';
};
export const statusTone = (k: string, st: Status) => {
  const pol = FIELDS[k]?.pol;
  if (pol === 'harm') return st === 'Yes' ? 'harm' : st === 'Partial' ? 'part' : 'none';
  if (pol === 'neutral') return st === 'No' ? 'none' : 'neutral';
  return st === 'Yes' ? 'yes' : st === 'Partial' ? 'part' : 'none';
};
export const countLine = (s: State) => `${s.yes} of 4 in force${s.part ? `, ${s.part} partial` : ''}`;
export const slug = (ab: string) => ab.toLowerCase();

/* Split a stored block of "Label: text" paragraphs into parts */
export function paras(text?: string | null): string[] {
  return (text || '').split(/\n+/).map((p) => p.trim()).filter(Boolean);
}
/* The verdict word stored at the head of each state's "Has it worked?" text */
export function verdictOf(s: State): 'Worked' | 'Partly' | 'Failed' | undefined {
  return ((s.worked || '').match(/^Verdict:\s*(Worked|Partly|Failed)/) || [])[1];
}
export const VERDICT_TONE = { Worked: 'ok', Partly: 'part', Failed: 'bad' } as const;
export const NATIONAL = {
  yes: (k: string) => (DATA.counts[k]?.Yes || []).length,
  part: (k: string) => (DATA.counts[k]?.Partial || []).length,
};
export const ASOF: string = DATA.asof;

/* Result of a Nov. 3, 2026 ballot measure, read from its stored note */
export function ballotResult(b: any): 'Passed' | 'Failed' | 'Mixed' | 'Pending' {
  const n: string = b.note || '';
  const tail = n.includes('Nov. 3') ? n.slice(n.indexOf('Nov. 3')) : n;
  const pass = /\b(approved|passed)\b/i.test(tail), fail = /\b(rejected|failed|short of)\b/i.test(tail);
  if (pass && fail) return /Amendments? [\d, and]+ passed/i.test(tail) ? 'Mixed' : (tail.search(/\b(approved|passed)\b/i) < tail.search(/\b(rejected|failed|short of)\b/i) ? 'Passed' : 'Failed');
  return pass ? 'Passed' : fail ? 'Failed' : 'Pending';
}
