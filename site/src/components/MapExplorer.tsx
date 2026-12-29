// The home page's working thing: the 50-state tile map, a way to recolour it, and a place card for the selected state.
import { useEffect, useMemo, useRef, useState } from 'react';
import Stamp from './Stamp';

export interface MapState {
  ab: string; name: string; href: string; yes: number; part: number; tier: string;
  f: Record<string, { s: string }>; syn: Record<string, string>;
  verdict?: string; workedSyn: string; pc?: number; grow?: number; pcRank?: number; yr?: number;
}
interface Props { states: MapState[]; grid: Record<string, [number, number]>; counts: Record<string, { yes: number; part: number }>; tiers: { k: string; name: string; d: string }[] }

type Mode = 'tier' | 'spending' | 'levy' | 'assessment' | 'rate' | 'verdict' | 'pc' | 'grow';
const LIMIT_MODES: [Mode, string][] = [['tier', 'Strongest limit'], ['spending', 'Spending'], ['levy', 'Levy'], ['assessment', 'Assessment'], ['rate', 'Rate']];
const RESULT_MODES: [Mode, string][] = [['verdict', 'Has it worked?'], ['pc', 'Tax per person'], ['grow', 'Growth since 2002']];
const LIMIT_LONG: Record<string, string> = { spending: 'Spending limit', levy: 'Levy limit', assessment: 'Assessment cap', rate: 'Rate cap' };
const LIMIT_HELP: Record<string, string> = {
  spending: 'Caps how fast a local budget can grow',
  levy: 'Caps growth in the total tax a government collects',
  assessment: "Caps how fast a home's taxable value can rise",
  rate: 'Caps the tax rate itself',
};
const PC_BINS: [number, string, string][] = [[1000, 'b0', 'Under $1,000'], [1500, 'b1', '$1,000–1,500'], [2000, 'b2', '$1,500–2,000'], [2500, 'b3', '$2,000–2,500'], [3000, 'b4', '$2,500–3,000'], [1e9, 'b5', '$3,000 or more']];
const GR_BINS: [number, string, string][] = [[0, 'g0', 'Fell'], [10, 'b1', 'Up to 10%'], [20, 'b2', '10–20%'], [30, 'b3', '20–30%'], [50, 'b4', '30–50%'], [1e9, 'b5', '50% or more']];
const sgn = (v: number) => { const r = +v.toFixed(1); return (r > 0 ? '+' : r < 0 ? '−' : '') + Math.abs(r).toFixed(1) + '%'; };
const statusWord = (st: string) => (st === 'Yes' ? 'In force' : st === 'Partial' ? 'Partial' : 'None');
const tone = (st: string) => (st === 'Yes' ? 'yes' : st === 'Partial' ? 'part' : 'none');

function fillFor(s: MapState, m: Mode): string {
  if (m === 'tier') return s.tier;
  if (m === 'verdict') return s.verdict === 'Worked' ? 'v-ok' : s.verdict === 'Partly' ? 'v-part' : s.verdict === 'Failed' ? 'v-bad' : 'na';
  if (m === 'pc') return s.pc == null ? 'na' : PC_BINS.find(([c]) => s.pc! < c)![1];
  if (m === 'grow') return s.grow == null ? 'na' : GR_BINS.find(([c]) => s.grow! < c)![1];
  return 's-' + tone(s.f[m].s);
}
function legendFor(m: Mode, tiers: Props['tiers']): [string, string][] {
  if (m === 'tier') return tiers.map((t) => [t.k, t.name]);
  if (m === 'verdict') return [['v-ok', 'Worked'], ['v-part', 'Partly'], ['v-bad', 'Failed']];
  if (m === 'pc') return PC_BINS.map(([, k, l]) => [k, l]);
  if (m === 'grow') return GR_BINS.map(([, k, l]) => [k, l]);
  return [['s-yes', 'In force'], ['s-part', 'Partial'], ['s-none', 'None']];
}
const CAPTION: Record<Mode, string> = {
  tier: 'Each state takes the colour of its strongest limit in force.',
  spending: LIMIT_HELP.spending + '.', levy: LIMIT_HELP.levy + '.', assessment: LIMIT_HELP.assessment + '.', rate: LIMIT_HELP.rate + '.',
  verdict: 'Did the limits keep property tax per person from outgrowing inflation, FY2002 to FY2024?',
  pc: 'All state and local property tax divided by residents, FY2024.',
  grow: 'Change in property tax per person after inflation, FY2002 to FY2024.',
};

export default function MapExplorer({ states, grid, counts, tiers }: Props) {
  const [mode, setMode] = useState<Mode>('tier');
  const [sel, setSel] = useState<string | null>(null);
  const panelRef = useRef<HTMLDivElement>(null);
  const lastTile = useRef<HTMLButtonElement | null>(null);
  const by = useMemo(() => Object.fromEntries(states.map((s) => [s.ab, s])), [states]);
  const cur = sel ? by[sel] : null;
  const cols = 12, rows = 8;

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape' && sel) close(); };
    document.addEventListener('keydown', onKey);
    return () => document.removeEventListener('keydown', onKey);
  }, [sel]);
  useEffect(() => { if (sel) panelRef.current?.focus({ preventScroll: true }); }, [sel]);
  function close() { setSel(null); lastTile.current?.focus(); }

  const legend = legendFor(mode, tiers);
  const isLimit = ['spending', 'levy', 'assessment', 'rate'].includes(mode);
  const inMode = isLimit ? states.filter((s) => s.f[mode].s === 'Yes').length : 0;
  const shortYr = states.filter((s) => s.yr && s.yr !== 2024);
  const yrNote = (mode === 'pc' || mode === 'grow') && shortYr.length ? ' ' + shortYr.map((s) => `${s.name}: FY${s.yr}.`).join(' ') : '';

  return (
    <div className={`explorer${cur ? ' has-sel' : ''}`} data-mode={mode}>
      <div className="ex-controls" role="toolbar" aria-label="Colour the map by">
        <div className="seg" role="group" aria-label="The four limits">
          {LIMIT_MODES.map(([k, l]) => (
            <button key={k} type="button" aria-pressed={mode === k} onClick={() => setMode(k)}>{l}</button>
          ))}
        </div>
        <div className="seg" role="group" aria-label="Results">
          {RESULT_MODES.map(([k, l]) => (
            <button key={k} type="button" aria-pressed={mode === k} onClick={() => setMode(k)}>{l}</button>
          ))}
        </div>
      </div>

      <div className="ex-body">
        <div className="ex-map">
          <p className="ex-cap" aria-live="polite">{isLimit ? <><b className="num">{inMode}</b> states have a {LIMIT_LONG[mode].toLowerCase()} in force. </> : null}{CAPTION[mode]}{yrNote}</p>
          <div className="tiles" style={{ gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))`, gridTemplateRows: `repeat(${rows}, auto)` }}>
            {states.map((s) => {
              const [x, y] = grid[s.ab];
              return (
                <button key={s.ab} type="button" className={`tile ${fillFor(s, mode)}`} aria-pressed={sel === s.ab}
                  style={{ gridColumn: x + 1, gridRow: y + 1, transitionDelay: `${(x + y) * 14}ms` }}
                  aria-label={`${s.ab}, ${s.name}. ${s.yes} of 4 limits in force${s.part ? `, ${s.part} partial` : ''}`}
                  onClick={(e) => { lastTile.current = e.currentTarget; setSel(sel === s.ab ? null : s.ab); }}>
                  <span className="ab">{s.ab}</span>
                  {mode === 'tier' && <Stamp s={s} size="38%" className="tile-stamp" />}
                  {mode === 'pc' && s.pc != null && <span className="tv num">{'$' + (s.pc / 1000).toFixed(1) + 'k'}</span>}
                  {mode === 'grow' && s.grow != null && <span className="tv num">{sgn(s.grow).replace('.0%', '%')}</span>}
                </button>
              );
            })}
          </div>
          <ul className="legend" aria-label="Legend">
            {legend.map(([k, l]) => <li key={k}><i className={`sw ${k}`} />{l}</li>)}
          </ul>
        </div>

        <aside className="ex-panel">
          {!cur && (
            <div className="tally">
              <h3>How many states have each limit</h3>
              <ul>
                {(['spending', 'levy', 'assessment', 'rate'] as const).map((k) => (
                  <li key={k}>
                    <button type="button" aria-pressed={mode === k} onClick={() => setMode(k)}>
                      <span className="t-n num">{counts[k].yes}</span>
                      <span className="t-l"><b>{LIMIT_LONG[k]}</b><span>{LIMIT_HELP[k]}</span></span>
                      <span className="t-p">{counts[k].part} partial</span>
                    </button>
                  </li>
                ))}
              </ul>
              <p className="hint">Select a state for its summary.</p>
            </div>
          )}
          {cur && (
            <div className="card" ref={panelRef} tabIndex={-1} role="region" aria-label={`${cur.name} summary`}>
              <div className="card-head">
                <Stamp s={cur} size={72} letters />
                <div>
                  <h3>{cur.name}</h3>
                  <p className="num-line">{cur.yes} of 4 limits in force{cur.part ? `, ${cur.part} partial` : ''}</p>
                </div>
                <button type="button" className="x" onClick={close} aria-label="Close summary">
                  <svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" /></svg>
                </button>
              </div>
              <ul className="card-rules">
                {(['spending', 'levy', 'assessment', 'rate'] as const).map((k) => (
                  <li key={k}><span className={`tag ${tone(cur.f[k].s)}`}>{statusWord(cur.f[k].s)}</span><div><b>{LIMIT_LONG[k]}</b><p>{cur.syn[k]}</p></div></li>
                ))}
              </ul>
              {cur.verdict && (
                <div className={`card-verdict v-${cur.verdict === 'Worked' ? 'ok' : cur.verdict === 'Partly' ? 'part' : 'bad'}`}>
                  <p><b>Has it worked?</b> <span className={`verdict ${cur.verdict === 'Worked' ? 'ok' : cur.verdict === 'Partly' ? 'part' : 'bad'}`}>{cur.verdict}</span></p>
                  <p>{cur.workedSyn}</p>
                </div>
              )}
              <a className="btn btn--primary" href={cur.href}>Open the {cur.name} page</a>
            </div>
          )}
        </aside>
      </div>
    </div>
  );
}
