---
name: mein-frontend-design
description: 'Lean UI/UX craft skill built on 5 concrete rules: lead with the living artifact, author a tactile atmosphere, build domain-specific instruments, support direct manipulation with honest state, and pass a rendered desktop and mobile ship-blocker gate. Use when designing, building, refining, or reviewing websites, web apps, dashboards, or interactive UI.'
metadata:
  author: Mein
  version: 7.0.0
license: Apache-2.0
---
# Mein Frontend Design

Build interfaces with real visual conviction and domain usefulness, then verify the rendered result before calling it done. Prefer the smallest complete change that solves the task.

Companion skills: `mein-engineering-workflow` (planning, refactoring, review) and `web-seo-security-audit` (deep WCAG, SEO, and security audits).

## 1. Lead with the Living Artifact

- Open the first viewport directly inside the working, interactive thing: alive on load, populated with real or clearly labeled data, and inviting immediate manipulation.
- Do not bury tools behind marketing heroes, decorative intros, or timid low-energy wireframes (`1/1/1` defaults).

## 2. Author a Tactile, Memorable Atmosphere

- Commit to a deliberate visual world: surface hierarchy, expressive typography (`tabular-nums` for aligned metrics), intentional spacing, and meaningful directional color (for example, red/green drawdowns or color-coded categories).
- Keep contrast crisp without flattening personality into sterile white-and-grey SaaS.

## 3. Build Domain-Specific Instruments

- Every panel, chip, bar, and callout earns its space by helping a real decision in this domain: calculated deltas, savings comparisons, relative visual bars, dates, provenance, and one-click shortcuts.
- Cut generic AI filler words (`seamless`, `elevate`, `unlock`, `reimagine`, `Get Started`, `Learn More`) and invented claims. Never cut useful domain signal just to satisfy a generic ban.

## 4. Direct Manipulation & Honest State

- Make switching, filtering, sorting, and copying immediate, keyboard-accessible, and forgiving (no input clamping that breaks typing/clearing).
- Report state truthfully: never show `Copied` if clipboard write failed, never show `Live` on cached/fallback data, and never hide dead controls in the UI.
- Give every mode, drawer, filter, or zoom an obvious way back out, and persist shareable view state in the URL when helpful.

## 5. Non-Negotiable Ship-Blocker Gate

Inspect the **rendered** page at **desktop (`1440x900`)** and **mobile (`390x844`)** before shipping. Fix every failure below:

1. **Zero collisions or clipping:** No overlapping header/nav/badges, no truncated primary outputs or currency/unit codes, no clipped mobile filter/sort bars, and no unintended horizontal page overflow.
2. **Consistent, live math:** Cross-rates, totals, deltas, and displayed unit rates reconcile with the active live feed. Hardcoded fallbacks are used only when the feed is unavailable, never mixed into live calculations.
3. **Baseline accessibility & motion safety:** `>= 4.5:1` text contrast, visible `:focus-visible` outlines, native `<button>`/`<a href>`/`<label>` semantics, `>= 44px` touch targets on mobile, non-color cues for critical series/states, and `prefers-reduced-motion` respected on scroll/animations.
4. **Honest states:** Empty, loading, and error states render cleanly with clear next steps.

End non-trivial UI work with a short summary of the 2–3 rendered checks performed and any state or viewport not verified.
