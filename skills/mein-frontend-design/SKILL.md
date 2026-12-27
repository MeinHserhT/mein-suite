---
name: mein-frontend-design
description: 'UI/UX craft, interaction ergonomics, resilient data/form states, and scope-gated visual verification for web interfaces. Use when designing, building, refining, or reviewing web apps, dashboards, marketing or docs pages, forms, or interactive UI.'
metadata:
  author: Mein (distilled from Sajid 5-state UI resilience, pbakaus/impeccable, 21ar/open-ui, Jakubantalik/transitions.dev, minh-kendo25/Fragma-UI)
  version: 7.3.0
license: Apache-2.0
---
# Mein Frontend Design

Build interfaces with visual conviction, domain utility, and honest state; scale rigor to scope.

Companions: `mein-engineering-workflow`, `mein-product-teardown`, `web-seo-security-audit`.

## 1. Lead with Substance (Match Archetype)

- **Apps, dashboards & tools (default):** Open directly in the working interface—alive on load with real or labeled data. Never bury tools behind heroes or decorative intros.
- **Marketing, editorial & docs (escape hatch):** A focused hero fits when explaining or converting—lead with proof (live preview, real artifact, or crisp value + CTA), not slogans.

## 2. Tactile Atmosphere & Intentional Motion

- Commit to a deliberate visual world within project tokens: clear surface hierarchy, expressive type (`tabular-nums` for metrics), intentional spacing, and directional color (e.g., drawdowns, categories).
- Keep contrast crisp without flattening personality into sterile white-and-grey SaaS.
- **Compositor-only motion:** Specify non-trivial transitions by trigger → anchor → settle using `transform`/`opacity` (never animate `mask-position` in filter chains); read [references/motion-and-registries.md](references/motion-and-registries.md) for physical patterns, OSS UI/motion registries, and runtime caveats.

## 3. Domain Instruments & Subtraction

- Every panel, chip, bar, and callout must aid a decision: deltas, comparisons, relative bars, provenance, or one-click shortcuts.
- Cut AI filler (`seamless`, `elevate`, `unlock`, `reimagine`, `Get Started`, `Learn More`) and invented claims; never cut domain signal.
- **Subtract first:** Omit manual inputs when automation populates them reliably—show a read-only preview with refresh/override (e.g., auto-fetched metadata) while keeping stored fields readable.

## 4. Direct Manipulation & Honest State

- Keep switching, filtering, sorting, and copying immediate, keyboard-accessible, and forgiving (no clamping blocking typing or clearing).
- **Touch & gestures:** On coarse pointers, isolate drag/swipe (e.g., `>= 44px` handle, non-competing thresholds) so scroll is never hijacked; fold crowded actions into one overflow menu/sheet.
- **Hover & overlays:** Keep desktop actions in flow (or reserve space) so overlays never cover text; keep interactive popovers pointer- and keyboard-reachable.
- **Truthful state & exits:** Never show `Copied` on failure, `Live` on cached/fallback data, or dead controls. Give every mode, drawer, or filter an exit; persist shareable state in the URL when useful.

## 5. Five Data States & Forms (Scope-Gated)

- **Static/local UI or minor edits:** Minimal hygiene only—no `undefined`/`NaN`, safe wrapping, honest controls. Skip synthetic skeletons, timers, or error IDs without async data.
- **Data-backed screens, async panels, or forms:** Enforce these invariants and read [references/data-states.md](references/data-states.md) for micro-specs:
  - **Loading:** Start unloaded collections as `null` (never `[]`), keep static chrome mounted, prevent flash/CLS, limit optimistic rollback to reversible toggles.
  - **Empty:** Separate first-use (headline + CTA), no-match (echo query + clear), and all-done—never `No data`.
  - **Error:** Scope failures to the widget with plain cause + retry; keep persistent warnings for partial failures, not toasts alone.
  - **Forms:** Block duplicate submits, preserve inputs on failure, validate on blur/submit, clear errors once valid.
  - **Overflow:** Fall back missing values (no `undefined`/`NaN`, exclude from sums), wrap spaceless strings, set `min-width: 0`, pluralize `0`/`1`/`many`.

## 6. Ship-Blocker Gate (Scope- & Environment-Gated)

- **Minor copy/token/style tweak:** Verify build/typecheck + diff (plus single-viewport glance if running); flag visual checks unverified if skipped.
- **New page, layout change, or data-backed feature:** Inspect rendered **desktop (`1440x900`)** and **mobile (`390x844`)** and fix failures. Without a browser tool, run static CSS/DOM checks and report `visual: unverified`—never fabricate a pass.
  1. **Zero collisions/clipping:** No overlapping nav/badges, truncated outputs/units, clipped bars, broken flex ellipsis, or horizontal overflow.
  2. **Honest math & counts:** Totals, deltas, and rates match live data (no `NaN` or mixed fallbacks); filtered counts stay distinct from global totals.
  3. **Build-time a11y & motion:** `>= 4.5:1` contrast, `:focus-visible`, native semantics, `>= 44px` mobile targets (exceeding the `24x24px` WCAG 2.2 AA floor in `web-seo-security-audit`), Tab order matching visual Grid order, pre-mounted `role="status"` live regions, non-color cues, `prefers-reduced-motion`.
  4. **Applicable states:** Verify §5 states and confirm dialogs reset on open transitions without wiping active edits.
- Name verified viewports/checks (or `visual: unverified`) when closing.
