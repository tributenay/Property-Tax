// The four-box stamp: spending and levy limits on top, assessment and rate caps below.
// Full tile = in force, bottom half = partial, outline = none. Optional second row: truth in taxation and state subsidies.
import { LIMITS, LETTER, countLine, type State } from '../lib/guide';

interface Props { s: State; size?: number | string; letters?: boolean; six?: boolean; labels?: boolean; className?: string }
const NAME: Record<string, string> = { spending: 'Spending', levy: 'Levy', assessment: 'Assessment', rate: 'Rate' };

function Tile({ x, y, c, st, fill, letter, label, sub }: { x: number; y: number; c: number; st: string; fill: string; letter?: string; label?: string; sub?: string }) {
  const on = 'var(--stamp-on, #f3faf6)';
  const top = st === 'Yes' ? on : 'var(--ink)';
  const bottom = st === 'Yes' ? on : st === 'Partial' ? 'var(--stamp-part-ink, #10243b)' : 'var(--muted)';
  const lines = label ? (label.length > 10 ? label.split(' ').reduce((a: string[], w) => { const l = a[a.length - 1]; if (l && (l + ' ' + w).length <= 10) a[a.length - 1] = l + ' ' + w; else a.push(w); return a; }, []) : [label]) : [];
  return (
    <g>
      {st === 'Yes' && <rect x={x} y={y} width={c} height={c} fill={fill} />}
      {st === 'Partial' && (<>
        <rect x={x + 1} y={y + 1} width={c - 2} height={c - 2} fill="none" stroke={fill} strokeWidth={2} />
        <rect x={x} y={y + c / 2} width={c} height={c / 2} fill={fill} />
      </>)}
      {st !== 'Yes' && st !== 'Partial' && <rect x={x + 1} y={y + 1} width={c - 2} height={c - 2} fill="none" stroke="var(--rule-strong, var(--muted))" strokeWidth={1.5} strokeDasharray="3 3" />}
      {letter && <text x={x + c / 2} y={y + c / 2 + 1} textAnchor="middle" dominantBaseline="central" fill={st === 'Yes' ? on : st === 'Partial' ? 'var(--ink)' : 'var(--muted)'} style={{ font: '700 26px var(--font-display)' }} aria-hidden="true">{letter}</text>}
      {lines.map((l, i) => <text key={i} x={x + 5} y={y + 11 + i * 8} fill={top} style={{ font: '600 6.4px var(--font-body)' }} aria-hidden="true">{l}</text>)}
      {sub && <text x={x + 5} y={y + c - 6} fill={bottom} style={{ font: '600 6px var(--font-body)' }} aria-hidden="true">{sub}</text>}
    </g>
  );
}
const word = (st: string, k?: string) => k === 'subsidies' ? (st === 'Yes' ? 'Yes' : st === 'Partial' ? 'Some' : 'None') : st === 'Yes' ? 'In force' : st === 'Partial' ? 'Partial' : 'None';

export default function Stamp({ s, size = 64, letters, six, labels, className }: Props) {
  const g = 4, c = (100 - g) / 2, H = six ? 3 * c + 2 * g : 100;
  const cells: [number, number, string][] = [[0, 0, 'spending'], [1, 0, 'levy'], [0, 1, 'assessment'], [1, 1, 'rate']];
  const tnt = s.f.tnt.s, sub = s.f.subsidies.s;
  const label = `${s.name}: ${countLine(s)}` + (six ? `; truth in taxation ${word(tnt).toLowerCase()}; state subsidies ${word(sub, 'subsidies').toLowerCase()}` : '');
  const w = typeof size === 'number' ? size : undefined;
  return (
    <svg viewBox={`0 0 100 ${H}`} width={size} height={w ? Math.round((w * H) / 100) : undefined} className={className} role="img" aria-label={label}>
      {cells.map(([cx, cy, k]) => (
        <Tile key={k} x={cx * (c + g)} y={cy * (c + g)} c={c} st={s.f[k].s} fill="var(--yes)"
          letter={letters ? LETTER[k] : undefined} label={labels ? NAME[k] : undefined} sub={labels ? word(s.f[k].s) : undefined} />
      ))}
      {six && (<>
        <Tile x={0} y={2 * (c + g)} c={c} st={tnt} fill={tnt === 'Partial' ? 'var(--part)' : 'var(--yes)'} label={labels ? 'Truth in taxation' : undefined} sub={labels ? word(tnt) : undefined} />
        <Tile x={c + g} y={2 * (c + g)} c={c} st={sub} fill={sub === 'Partial' ? 'var(--part)' : 'var(--harm)'} label={labels ? 'State subsidies' : undefined} sub={labels ? word(sub, 'subsidies') : undefined} />
      </>)}
    </svg>
  );
}
export { LIMITS };
