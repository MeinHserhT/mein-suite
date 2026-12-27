---
name: mein-product-teardown
description: 'Product, data-integrity, scale, and daily-workflow teardown for existing apps and tools. Use when asked to analyze an existing codebase for high-impact upgrades, surface silent state or sync bugs, cut low-value complexity, or plan a phased upgrade roadmap.'
metadata:
  author: Mein
  version: 1.1.0
license: Apache-2.0
---
# Mein Product & Systems Teardown

Audit a live codebase as a principal engineer: trace user loops and data paths end to end, cut low-value complexity, and rank upgrades by daily impact over checklist noise.

Companions: `mein-engineering-workflow`, `mein-frontend-design`, `mein-ship-operate`, `web-seo-security-audit`.

## 1. Break Out of Cosmetic Ruts

- **Check history first:** Run `git log -n 15 --oneline`. Skip spacing, meta, ARIA, or lint sweeps unless blocking a core task; route compliance sweeps to `web-seo-security-audit`.
- **Evidence over invention:** Cite `file:line` per finding. Skip AI wrappers, vanity dashboards, or abstractions detached from real data flows.
- **Subtraction is an upgrade:** Before adding screens, fields, or settings, flag rarely edited inputs, redundant controls, or dead modes removable without breaking stored data (see `mein-frontend-design` for form minimalism).

## 2. Systems, Data Integrity & Scale Lens

Inspect stores, persistence/sync, parsers, auth, and background jobs before proposing UX changes:

- **Silent corruption:** Trace writes, merges, imports, and auth transitions:
  - Merges/dedup clobbering ordering or metadata; parsers truncating or mismatching limits (e.g., chars vs. UTF-8 bytes).
  - Optimistic writes missing rollback; orphaned records on account linking, migration, or deletion.
- **Async, cache & sync** *(when present)*: Spot UI blocking on remote acks, duplicate-submit deadlocks, cold-start hydration blocked by online work, sync loops, and stale-asset reload hazards (e.g., cache/SW invalidation).
- **Amplification & scale:** Spot super-linear work or eager cold loads:
  - Unbounded queries fetching archived records instead of active sets + lazy pagination; unvirtualized large lists.
  - Redundant pre-flight reads, per-write connection churn (e.g., reopening DB/IndexedDB), and `O(N^2)` serialization or N+1 loops.
- **Dormant leverage:** Inventory unwired helpers, flags, parsers, or heuristics (e.g., cache-bypass flags, classifiers, batch helpers); wiring proven logic beats building anew.

## 3. Daily User Loop & Ergonomics Lens

Trace core loops (e.g., *create/import → organize/find → act/clean up*) end to end across viewports:

- **Lossy input:** Check if paste, upload, import, sync, or drag-and-drop silently drops hierarchy, formatting, or metadata, or fails silently on messy inputs.
- **Input & viewport friction:** Audit desktop/touch flows for gesture conflicts, cramped controls, or obscured actions; delegate touch/hover and five-state fixes to `mein-frontend-design`.
- **Reversibility & exits:** Verify destructive actions (including bulk/nested deletes) have metadata-preserving undo, views never mutate canonical order, and export/sharing stays portable and least-privilege (e.g., client-side export when server storage is unneeded).

## 4. Converge via Trade-Offs & Phased Roadmap

- **Policy, not trivia:** Batch only decisions changing behavior or data contracts (e.g., uniqueness, field removal, sharing/storage, schema) into numbered trade-offs with defaults.
- **Independent phases** *(adapt to repo; drop inapplicable phases)*:
  1. *Phase 1 — Integrity, Schema & Scale:* silent bugs, additive schemas (safe rollout via `mein-ship-operate`), sync resilience, scale wins.
  2. *Phase 2 — Core Workflow:* lossless input, background work, search/organization views, undo.
  3. *Phase 3 — Ergonomics, Speed & Portability:* input/responsive polish, shortcuts, latency, export/sharing.
- **Execution handoff:** Split approved phases into vertical slices; delegate slice sizing and monolith extraction to `mein-engineering-workflow`.
- **Completion criterion:** Cite each item's `file:line`, behavior change, compatibility constraint, and verification check (test, query/trace, or rendered UI check). Close with open trade-offs needing user input.
