---
name: mein-frontend-design
description: 'Lean UI/UX and motion craft skill built on 6 concrete rules: living artifact, tactile atmosphere and compositor-safe motion, domain instruments, direct manipulation and declarative responsive grids, all 5 data states plus resilient forms, and a rendered desktop/mobile ship-blocker gate. Use when designing, building, animating, refining, or reviewing websites, web apps, dashboards, or interactive UI.'
metadata:
  author: Mein (distilled from Sajid 5-state UI resilience, pbakaus/impeccable, 21ar/open-ui, Jakubantalik/transitions.dev, minh-kendo25/Fragma-UI, Motion Ui Interface, Lottie Wizard, Karel Mraz, dedly.co)
  version: 7.3.0
license: Apache-2.0
---
# Mein Frontend Design

Build interfaces with real visual conviction and domain usefulness, design every data state and motion transition users actually hit, and verify the rendered result before calling it done. Prefer the smallest complete change that solves the task.

Companion skills: `mein-engineering-workflow` (planning, refactoring, review) and `web-seo-security-audit` (deep WCAG, SEO, and security audits). For curated OSS UI/motion registries, MCP/CLI handoff commands, and library caveats, load `references/motion-and-registries.md` on demand.

## 1. Lead with the Living Artifact

- Open the first viewport directly inside the working, interactive thing: alive on load, populated with real or clearly labeled data, and inviting immediate manipulation.
- Do not bury tools behind marketing heroes, decorative intros, or timid low-energy wireframes (`1/1/1` defaults).

## 2. Author a Tactile Atmosphere & Intentional Motion

- **Deliberate visual world:** Commit to surface hierarchy, expressive typography (`tabular-nums` for aligned metrics), intentional spacing, and meaningful directional color (for example, red/green drawdowns or color-coded categories). Keep contrast crisp without flattening personality into sterile white-and-grey SaaS.
- **Reference-first & named motion specs:** Never default to flat opacity fades or vague "make it smooth" prompts. Specify every non-trivial interaction by concrete mechanism (**trigger → what stays anchored → how it settles**) or study real interaction references / live playgrounds first (`Match` exact geometry, `Vibe` adapt to local tokens, or `Auto`), adapting patterns cleanly into the project's own design tokens and components—never copy third-party pixels, logos, or unlicensed media.
- **Tactile physical patterns (ask by name, pick what fits the domain):**
  - *Asymmetric modals:* Exit faster than they enter so dismissals feel decisive.
  - *Direct-manipulation sheets:* Track touch/pointer 1:1 with zero lag during drag, then hand off release velocity into an underdamped spring to the snap point (~5% overshoot via `translateY()`, never layout `height`).
  - *Tooltips:* Grow from the arrow tip (`transform-origin` at attachment point, subtle overshoot on `transform` only—never bounce `opacity`); across adjacent toolbar controls, slide one traveling tooltip between triggers instead of unmounting/remounting.
  - *Typing / progress & stacked toasts:* Stagger typing dots in a wave (~100 ms apart) and morph into the incoming bubble; enter new toasts via `translateY` while receding older ones (`scale(0.92)` + dim) inside a **pre-mounted** `role="status"` live container (`ARIA22`).
  - *Drag-and-drop & milestones:* Lift grabbed items (`~110%`), open a clear landing gap as sibling rows shift out of the way, land with subtle elastic settle, and always ship a keyboard alternative. For milestone bursts (for example, payment complete), flip the functional state (`✓ Paid`) first, keep particles restrained under ballistic gravity, mark them `pointer-events: none` + `aria-hidden="true"`, and disable particles completely under `prefers-reduced-motion` (explicitly set `disableForReducedMotion: true` when using `canvas-confetti`).
  - *Contextual settings toggles:* Pair boolean switches with `State · consequence` microcopy (for example, `On · tops up below $10` / `Muted`) and a redundant thumb-icon swap alongside color change (WCAG 1.4.1), reserving bespoke domain-metaphor toggles for high-salience consumer settings (`role="switch"`, `aria-checked`).
- **Compositor-only motion discipline:** Animate `transform` and `opacity` (CSS `linear()` easing or JS springs). Never animate `mask-position` inside SVG/CSS filter or displacement chains—it forces per-frame CPU repaints that re-execute the entire filter pipeline.

## 3. Build Domain-Specific Instruments

- Every panel, chip, bar, and callout earns its space by helping a real decision in this domain: calculated deltas, savings comparisons, relative visual bars, dates, provenance, and one-click shortcuts.
- Cut generic AI filler words (`seamless`, `elevate`, `unlock`, `reimagine`, `Get Started`, `Learn More`) and invented claims. Never cut useful domain signal just to satisfy a generic ban.
- Subtract before adding: replace rarely edited manual form inputs with a read-only metadata preview and an explicit one-click refresh whenever automated data already populates them, keeping legacy stored fields readable.

## 4. Direct Manipulation, Responsive Shells & Honest State

- Make switching, filtering, sorting, and copying immediate, keyboard-accessible, and forgiving (no input clamping that breaks typing/clearing).
- **Declarative responsive shells:** Use CSS `grid-template-areas` with mobile-first native CSS nesting (`@media (min-width: ...)`) so layout rearrangements stay co-located in one container map. Explicitly reset `grid-template-rows` whenever breakpoint row counts change. Keep HTML in logical linear order (`header` → `nav` → `main` → `aside` → `footer`) and never use CSS Grid placement to diverge visual order from DOM/Tab focus order (WCAG 2.2 SC 1.3.2 & 2.4.3; do not rely on non-Baseline `reading-flow`).
- Separate touch gestures cleanly: on coarse pointers, bind drag sensors to a dedicated `>= 44px` handle so page scrolling is never hijacked, never set a long-press timer longer than the drag activation delay, and fold crowded card actions into one overflow button opening a bottom sheet.
- Keep hover affordances readable and reachable: lay out desktop action bars in flow rather than covering titles with absolute overlays, and let interactive hover popovers accept pointer input with a brief leave delay instead of trapping actions behind `pointer-events-none`.
- Report state truthfully: never show `Copied` if clipboard write failed, never show `Live` on cached/fallback data, and never hide dead controls in the UI.
- Give every mode, drawer, filter, or zoom an obvious way back out, and persist shareable view state in the URL when helpful.

## 5. Design All Five Data States

For every screen or panel that loads data, implement all five versions—**loading, empty, error, overflow, and loaded**—plus resilient form states:

- **Loading & skeletons:** Keep already-known chrome (sidebar, title, search, static labels) mounted and swap only the data container. Delay spinners ~500 ms so fast loads never flash; once visible, hold for at least 200 ms. For multi-second waits (syncs, imports), show current step and progress. Match skeleton row height, columns, and card dimensions to real content to prevent layout shift. On refresh, keep existing rows visible and dimmed until fresh data arrives instead of reverting to skeletons.
- **Optimistic updates:** Apply immediately and roll back with an error message on failure for low-risk reversible toggles (checkboxes, bookmarks). Never apply optimistic updates to payments, deletes, or irreversible mutations.
- **Empty states & `null` vs `[]`:** Initialize unloaded collections as `null` (loading/skeleton), never `[]` (confirmed zero items), and never reset to `[]` on fetch failure. Distinguish all three empty causes instead of generic `No data`: (1) first-time empty—short headline (~3–4 words), one sentence explaining what goes here, and one primary CTA button; (2) no search/filter matches—echo the query and provide a one-click clear button; (3) all-done state—acknowledge completion clearly.
- **Scoped & partial errors:** Replace generic `Something went wrong` with what failed in plain words, whose side failed, a `Try again` button, and a copyable error ID when retries fail. Scope errors to the failing widget so sibling data stays usable. For partial failures (for example, 1 of 5 accounts failed), report the exact count, attach a per-item recovery action, and keep a persistent inline/sidebar warning indicator because toasts dismiss while the failure persists.
- **Resilient forms:** On submit, lock button width (prevent layout jump), render an inline spinner, and ignore duplicate clicks until the request settles. On failure, preserve all user inputs and display the error at the top so retry is one click. Validate on blur or submit (never mark untouched or mid-typing fields red) and clear each field error the instant it becomes valid, pairing red styling with an icon and text message.
- **Overflow, missing fields & pluralization:** Stress-test layouts with missing fields, giant numbers, long names, and spaceless strings (domains, URLs, IDs). Never render `undefined` or `NaN`: fall back missing icons to a category/default icon, show missing prices as `Not set` (or `—`), and exclude missing values from sums. Format large constrained numbers compactly (exact below 1,000, abbreviated above when space is tight). Wrap spaceless strings with `overflow-wrap: anywhere` and cap height with 2-line `line-clamp`; put `min-width: 0` on flex/grid children so `text-overflow: ellipsis` shrinks instead of pushing sibling values out. Handle `0`, `1`, and `many` plural forms explicitly (never `1 results`).

## 6. Refinement Cadence & Non-Negotiable Ship-Blocker Gate

Refine in order—**Diagnose → Fix → Style → Motion → Polish (always last)**—and compare rendered variants side by side when key layout or motion choices are uncertain. Inspect the **rendered** page at **desktop (`1440x900`)** and **mobile (`390x844`)** before shipping. Fix every failure below:

1. **Zero collisions or clipping:** No overlapping header/nav/badges, no truncated primary outputs or currency/unit codes, no clipped mobile filter/sort bars, no broken flex ellipsis (`min-width: 0`), and no unintended horizontal page overflow on long or spaceless strings.
2. **Consistent, live math:** Cross-rates, totals, deltas, and displayed unit rates reconcile with the active live feed, exclude missing values cleanly (no `NaN`), and never mix hardcoded fallbacks into live calculations. Verify badge and navigation counts under active filter or focus modes so scoped subsets never masquerade as global totals.
3. **Accessibility, focus order & motion QA:** `>= 4.5:1` text contrast, visible `:focus-visible` outlines, native `<button>`/`<a href>`/`<label>` semantics, `>= 44px` touch targets on mobile, non-color cues (icon + text) for errors/toggles/critical states, Tab focus matching visual CSS Grid order at every breakpoint, pre-mounted `role="status"` live regions for dynamic toasts/status, and `prefers-reduced-motion` verified. For non-trivial animations, scrub at **¼× slow motion** (DevTools Animation Inspector) to catch wrong `transform-origin`, snapping settles, or non-composited repaints, and verify mouse, touch, and keyboard paths.
4. **All five data states verified:** Loading (no flash/CLS), empty (first-use vs no-results vs done), scoped/partial error (with retry), form submit/validation preservation, and overflow/missing-data edge cases render cleanly. Re-open modals after prop or selection changes to confirm form state resets only on open transitions, not mid-edit.

End non-trivial UI work with a short summary of the 2–3 rendered checks performed and any state or viewport not verified.
