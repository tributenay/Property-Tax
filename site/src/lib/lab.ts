// Shared pieces for the state-page layout lab (Florida previews). Nothing here is used by the live pages.
import { BY, stateModel } from './model';
import { DATA } from './guide';
export const FL = BY.FL;
export const M = stateModel(FL);
export const CPI: Record<string, number> = DATA.cpi;
export const f = FL.f;
/** First sentence of a block of research text. */
const ABBR = /(?:\b[A-Z]\.|\b(?:No|Nov|Dec|Jan|Feb|Aug|Sept|Oct|Gov|Sen|Rep|Stat|Const|St|Mr|Dr|Inc|vs|art|ch|U\.S|H\.B|S\.B|H\.J\.R|Fla|Colo|La|Va|Wis|Ill|Mich|Minn|Ind|Ariz|Calif|Conn|Mass|Tenn|Okla|Ore|Wash|Wyo|Neb|Nev|Mont|Ark|Ala|Ga|Ky|Md|Mo|Miss|Pa|Tex|Vt|Kan|Del|Rev|Ann|Sec|Ch|e\.g|i\.e|approx|al)\.)$/;
/** First sentence of a block of research text. Skips abbreviations (U.S., H.B., Nov.) and never cuts at a semicolon. */
export function first(t = ''): string {
  const re = /[.?!](?=\s+[A-Z“"(0-9$])/g; let m: RegExpExecArray | null;
  while ((m = re.exec(t))) { const head = t.slice(0, m.index + 1); const open = (head.match(/\(/g) || []).length - (head.match(/\)/g) || []).length; if (!ABBR.test(head) && open <= 0) return head.trim(); }
  return t.trim();
}
/** A lead that stands on its own: a one-word verdict like "Partly." gets the sentence that explains it. */
export function lead(s: any, loop: { h: string; t: string }[]): string {
  // Two stored one-line answers (IL, NJ) were cut off with an ellipsis; fall back to their first sentence.
  const base = s.loopSum ? (s.loopSum.endsWith('…') ? (s.loopSum.match(/^[^.]+\./) || [s.loopSum])[0] : s.loopSum) : first(s.notes);
  if (base.split(/\s+/).length > 6) return base;
  const p0 = loop[0] && !loop[0].h ? loop[0].t : '';
  const rest = p0.startsWith(base) ? p0.slice(base.length).trim() : p0;
  const add = rest ? first(rest) : '';
  if (add && (base + ' ' + add).split(/\s+/).length <= 48) return `${base} ${add}`;
  // A short verdict ("No.", "Only in part.") needs a reason beside it: the first sentence of the summary.
  if (base.split(/\s+/).length <= 6) { const n = first(s.notes); return (base + ' ' + n).split(/\s+/).length <= 60 ? `${base} ${n}` : n; }
  return base;
}
/** Headline for why bills still rise: the first reason the research gives. A measured result (tntOut) is shown beside it, never as the reason, because some results show a limit holding. */
export function leakHead(s: any, m: any): string {
  const why = m.worked.find((p: any) => /leak/i.test(p.h));
  if (why) return first(why.t);
  const lab = m.loop.find((p: any) => p.h);
  if (lab) return `${lab.h}: ${first(lab.t)}`;
  return m.loop[1] ? first(m.loop[1].t) : '';
}
/** The measured result, if the research has one, as one sentence with its year. */
export function measured(s: any): string {
  const t = s.tntOut && s.tntOut[0]; if (!t) return '';
  const mm = t.match(/^(\d{4}):\s*([\s\S]*)$/); return mm ? `In ${mm[1]}, ${first(mm[2])}` : first(t);
}
