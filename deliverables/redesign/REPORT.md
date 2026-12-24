# Redesign report: propertytaxes.netlify.app

Branch `claude/epic-babbage-2auivo`, file `deliverables/index.html`. The live site is unchanged.

## What is fixed

These stay exactly as they were:

- **Every word.** All 63 rendered views were compared as sets of text lines against the live site. The only differences are the seven nav link names, which now show on desktop where "Menu" used to be, and the "01" to "08" counters removed from the state-page contents rail.
- **The data blob.** It is byte-identical.
- **The brand.** The ATR lockup, the house-and-flame mark, navy #10243b and red #f9333d, and the torch video.
- **The map and status colors** you tuned.
- **The truth-in-taxation page.** It stays off.
- **The wiring.** Every link (22/22), inline handler (2/2) and script hook (4/4) is still there; Hallmark's `--kept` check confirmed it.

## The plugins and what each one produced

### unslop

The audit was run against `signs.md`. These signs were found on the live site:

| Sign | Where | Fix |
| --- | --- | --- |
| Radial colour wash | `.atr-hero` background | Flat navy |
| Headings at 800 | h1, h2, the tile figures, `.backmap` | 600 to 700 |
| Uppercase tracked labels | `.toc-h`, `.tt .org`, `.rec h3`, `.modes .sep` | Sentence case. The ATR wordmark's "STATE" keeps its capitals |
| Italic for emphasis | source lines | Roman |
| Off-grid spacing | 432 declarations | Moved onto the 4px grid |
| Equal boxed cards everywhere | home figures, states list, map-mode picker | Ruled figures, a ruled register, tabs |
| Mini charts in stat cards | the hero figures' 50-cell waffles | Removed. The number, label and partial count carry it |
| Hover lift and zoom, `transition: all` | nav icons, tiles, `.backmap`, the contents-rail dots | Colour or surface change on hover, small scale-down on press |
| Side stripes | Has it worked, map caption, worked box | Hairline box with an accent square |

The copy pass was skipped because of your wording rule.

The direction:

- **Product:** ATR's 50-state reference on what limits property taxes, for homeowners, reporters and legislators.
- **Character:** exact, civic, unhurried.
- **World:** statehouse documents, meaning bill text, ballot paper and assessor notices.
- **Moments:** the 50-state map, and each state's four-box stamp.
- **Signature:** the four-box stamp, set as the seal on every state page.

### apple-design (improvement mode)

Apple's guideline pages are not bundled with this plugin, so the citations below are paraphrased and have not been checked against Apple's text.

**Tokens and contrast:**

| Pair | Contrast |
| --- | --- |
| ink #10243b on paper #f4f6f9 | 14.5:1 |
| ink-2 #3b4856 on paper | 8.6:1 |
| ink-3 #5d6b7e on paper | 5.0:1 |
| ink-3 on surface-2 #e8ecf2 | 4.58:1 |
| light text on red #d9232d | 4.75:1 in both appearances (navy on red was 3.69:1 in dark, now fixed) |

**Navigation (`tab-bars` and `designing-for-macos`: top-level destinations stay visible).** The live site hid all seven destinations behind "Menu" at every width up to 1440px. They now show inline from 1101px up, and the menu appears below that.

**Structure:**

- **Home:** question, answer and state finder on the left, torch on the right, and the four national figures closing the navy band. The map takes two thirds of the width, with the national tally beside it, sticky. Findings sit in a two-column index. The two closing pointers are ruled panels.
- **State page:** a document head. The title, status line and badges come first, then the facts in a ruled three-column row, then the actions. The stamp sits on the right as a seal.
- **Other pages:** the states list is a ruled two-column register, the library chart uses thin bars, and the Learn page's leak entries are ruled with hairlines.

**Self-critique.** Could another product use this plan unchanged? The navy band and the four-box seal belong to this site. The ruled register reads as reference-book convention, which suits the formal register you asked for.

### hallmark (`redesign`, full depth, brand kept)

| | Floor FAIL | Reflex |
| --- | --- | --- |
| Before | 109 | 230 |
| After | 3 | 2 |

The three remaining failures are deliberate:

- **56:** the data table's head sticks inside its own scroll box, not against the page header.
- **62:** the map tooltip is built by the script. With scripting off it doesn't exist, and every fact in it is on the state page.
- **67:** "STATE" in the lockup is part of the ATR wordmark.

The two Reflex lines are the -6px and -9px offsets that centre the contents-rail dots. The waivers are written into the stylesheet's stamp.

### dataviz

The map tier colours (#0b6b4f, #c6ead2, #f5a24f, #d5dad7, #bf3a2c) pass colour-blind separation (worst ΔE 15.7) and normal-vision separation (17.4). They fail the categorical lightness and chroma bands because the light green and gray are intentional. They are an ordered scheme you tuned, every tile also carries its state label and four-box icon, and the data table gives the same information as text. They stay.

The library chart's bars were 64px tall because they shared the `.bar` class with the header; that bug is also on the live site. They are now 12px with a 4px rounded end, and the selected type is drawn in brand navy.

### emil-design-eng

| Before | After | Why |
| --- | --- | --- |
| `transition: all .2s ease` on the contents-rail dots | Named properties, one curve `cubic-bezier(.23,1,.32,1)` | Never animate everything |
| Nav icon hover `translateY(-1px) scale(1.08)` | Colour change only | Hover runs many times a session |
| Tile hover lift with shadow | 2px ink ring | No movement on frequent hover |
| No `:active` states | scale .97 on buttons, pills and tabs; .99 on rows | Press feedback |
| Contents-rail fill tweening its height | No tween | Never animate layout |
| Bill calculator bar tweening its width | No tween | Never animate layout |
| Map-mode tab change | 2px rule slides in, `scaleX` with the shared curve | State indication, transform only |

### fix-layout-shift

Measured at 390px on Slow 4G with 4x CPU throttling and the cache off.

| Page | Before | After | Cause and fix |
| --- | --- | --- | --- |
| Home, phone | 0.088 | 0.017 | Footer showed before the app rendered: the main column is held open until it does. Text reflowed when fonts arrived: fallback faces sized to the web fonts (Literata 116.1% of Times, Public Sans 104% of Arial) |
| State page | 0.0001 | 0.0008 | Already negligible |
| Learn | 0.038 | 0.0003 | Same font fix |

### break-ui

The data is a fixed set of 50 real states, so no fake worst-case data was used. All 50 states plus every route were run at 360, 390 and 720px, in light and dark.

- **Normal text size:** nothing overflows sideways.
- **200% text size:** the live site overflows on 36 route-and-width combinations; the redesign overflows on none. The header now wraps instead of spilling, long state names break, and selects and inputs stay within their containers.

## Every element, and what happened to it

| Element | Outcome |
| --- | --- |
| Header | Destinations visible on desktop; one logo per screen; translucent navy |
| Home hero | Recomposed, with the figures moved into it |
| Four limit figures | Ruled figures on navy; waffles removed |
| Map-mode picker | Tabs plus a segmented row |
| Map board | Graph-paper pattern removed |
| National tally | Sticky beside the map |
| Limits and results dot strip | Kept as is. Pills restyled |
| Findings | Two-column index |
| Closing pointers | Ruled panels |
| State head | Document head with the seal |
| "None" tiles on the big stamp | Quiet filled tiles; dashed outline kept where it is the only signal |
| Has it worked | Hairline box with a verdict square; hand-drawn underline removed |
| Contents rail | Counters removed; no size jump on the current item |
| Limit lines | Kept. Hairlines |
| Charts | Kept. Line weights and colours left as found |
| Back to the map link | Quiet full-width row |
| States list | Ruled register in two even columns, sparkline on the right |
| Compare | Kept. Sticky head; dialogs restyled |
| Data table | Kept; borderless in light, bordered in dark; disabled scroll buttons use fill, ink and cursor |
| Library | Thin-bar chart; list kept |
| Learn | Cards borderless in light; leak entries on hairlines |
| Ballot | Kept. Rules unified |
| Methods | Kept. Rules unified |
| Dialogs | Smaller shadow, no backdrop blur |
| Tooltip | Kept |
| Suggestion list | Kept. Checked at 1440 |
| Compare tray | Docked bar along the bottom edge |
| Toast | Sits above the bar |
| Footer | Surface band |
| Print | Card edges restored; the bar, toast and dialogs are hidden |
| `?edit` bar | Kept. Colours tokenised |

## Not done

- The charts on state pages were left as found. A dataviz pass on their marks (2px lines, direct labels) is the next candidate.
- The phone hero still stacks the lockup above the headline, which pushes the finder below the first screen.
