// Shared figures for the home-page layout lab. Nothing here is used by the live pages.
import { STATES, FIELDS, LIMITS, slug } from './model';
import { DATA, usd, signed } from './guide';
export { STATES, FIELDS, LIMITS, slug, usd, signed, DATA };
export const US = DATA.usRec;
const cpi: Record<string, number> = DATA.cpi;
const median = (a: number[]) => { const b = [...a].sort((x, y) => x - y), n = b.length; return n ? (n % 2 ? b[(n - 1) / 2] : (b[n / 2 - 1] + b[n / 2]) / 2) : 0; };
export { median };
/** Per-person tax in the last year minus what the first year's level would be if it had grown only with inflation. */
export function extra(ser: { y: number[]; pc: number[] }) {
  const y0 = ser.y[0], y1 = ser.y[ser.y.length - 1];
  const kept = ser.pc[0] * cpi[y1] / cpi[y0];
  return { y0, y1, now: ser.pc[ser.pc.length - 1], kept, extra: ser.pc[ser.pc.length - 1] - kept };
}
/** A series in constant dollars of its last year. */
export function real(ser: { y: number[]; pc: number[] }) {
  const y1 = ser.y[ser.y.length - 1];
  return ser.pc.map((v, i) => v * cpi[y1] / cpi[ser.y[i]]);
}
export const ROWS = STATES.map((s: any) => ({
  ab: s.ab, name: s.name, href: `/state/${slug(s.ab)}/`, g02: s.rec.real_pc_2002_2024, g19: s.rec.real_pc_2019_2024,
  pc: s.rec.pc2024, bill: s.rec.mtax2024, eff: s.rec.eff2024, yes: s.yes, part: s.part, f: s.f, ser: s.rec.ser, note: s.rec.note, cv: s.rec.cv,
  ...extra(s.rec.ser),
}));
export const ASOF_NOTE = 'Census Bureau state and local government finances, FY2002 to FY2024, adjusted with the BLS consumer price index.';
