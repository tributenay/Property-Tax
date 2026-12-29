# ATR Property Tax Guide: rebuild preview

This branch holds the rebuilt guide (Astro with one React island for the map). `main` still serves the live single-file site.

- `npm install`, then `npm run dev` to work locally, or `npm run build` for the static site in `dist/` (55 pages: home, 50 states, how limits work, all states, compare, 2026 ballot).
- Research data: `src/data/guide.json` is the source of truth; edit it directly. (`npm run data` re-extracts it from the old single-page `index.html` only when that file sits beside this repo, which it no longer does; otherwise the build keeps the committed JSON.)
- `python3 scripts/verify.py` (after a build) checks the owner's own wording and that every research string is on a page.
- `BASE=/property-taxes npm run build` serves the site under a path, for example on atr.org.
- Text editor: add `?edit` to any address. It stays on across pages until you press Exit. Edits stay in your browser; "Review and export" downloads them as a JSON file to hand back for the source files.
- Old links from the single-page site (`/#/state/WY`, `/#/compare/WY,AZ`, `/#/data`) redirect to the new pages.
- Fonts (Zilla Slab, Spectral, Libre Franklin) are self-hosted under the SIL Open Font License.
