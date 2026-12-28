// Shared pieces for the state-page layout lab (Florida previews). Nothing here is used by the live pages.
import { BY, stateModel } from './model';
import { DATA } from './guide';
export const FL = BY.FL;
export const M = stateModel(FL);
export const CPI: Record<string, number> = DATA.cpi;
export const f = FL.f;
/** First sentence of a block of research text. */
export const first = (t = '') => (t.match(/^.*?[.;](\s|$)/) || [t])[0].trim();
