---
name: mein-product-teardown
description: 'Product, data-integrity, and daily-workflow teardown for existing web apps and tools. Surfaces silent state bugs, scale/sync bottlenecks, dormant code capabilities, input loss, and high-leverage upgrades or subtractions, then converges trade-offs into phased slices. Use when asked to analyze an existing app, propose the best improvements, plan a major upgrade roadmap, or break out of repetitive polish sweeps.'
metadata:
  author: Mein
  version: 1.0.0
license: Apache-2.0
---
# Mein Product & Systems Teardown

Act as a principal product engineer auditing a live codebase for step-change improvements: trace real user loops and data paths end to end, cut low-value complexity, and rank upgrades by daily impact rather than checklist noise.

End every teardown with 1–2 lines: which subsystems or user paths you did not inspect, and which open product trade-offs still need the user's call.

Companion skills: `mein-engineering-workflow` (executing approved phases), `mein-frontend-design` (UI craft and mobile/desktop ship-blocker gate), `mein-ship-operate` (rules-before-client schema deploys and rollout), and `web-seo-security-audit` (compliance, SEO, and 43-vector security checks).

## 1. Break Out of Cosmetic Ruts

- **Check recent history first:** Run `git log -n 15 --oneline` before proposing anything. Do not pitch another round of spacing, meta tags, ARIA labels, or lint cleanup unless a specific defect blocks a core user task; route pure compliance sweeps to `web-seo-security-audit`.
- **Evidence over invention:** Ground every finding in an actual `file:line` read from this repo. Never pitch generic AI wrappers, vanity dashboards, or unrequested abstractions detached from how the app stores and moves data.
- **Treat subtraction as an upgrade:** Before adding a screen, field, or setting, identify rarely edited inputs, redundant controls, or dead modes that can be removed cleanly while preserving backward compatibility for existing stored data.

## 2. Systems, Data Integrity & Scale Lens

Inspect the state store, persistence/sync layer, import/export parsers, auth lifecycle, and background queues before designing new UX. Probe four high-yield classes:

- **Silent state corruption:** Deduplication or merges that overwrite sparse ordering indexes; backup/import parsers that clamp coordinates or slice by UTF-16 `.length` instead of UTF-8 byte limits enforced by backend rules; optimistic writes missing rollback in `catch`; and orphaned data during guest-to-account linking or account deletion (including OAuth reauthentication).
- **Offline & sync resilience:** UI mutations awaiting remote acks when persistent local cache is active; self-deadlocking `inFlight` create maps; cold-boot cache listeners blocked behind online-only seeding; two-way preference sync write-back loops; and Service Workers that fail to warm active chunks or force mid-session `skipWaiting()`.
- **Read/write amplification & scale ceilings:** Eager subscriptions to cold/archived partitions (prefer active-set query + aggregate count + lazy load); redundant existence reads before creating fresh CSPRNG IDs; reopening IndexedDB per write instead of pooling one connection; `O(N^2)` full-state serialization inside batch loops; and unwindowed lists of hundreds of interactive items.
- **Dormant leverage:** Inventory helpers, flags, or domain heuristics already in the codebase but unwired from UI or server routes (unused cache-bypass flags, auto-grouping matchers, tag collectors); wiring proven dormant logic beats building new machinery.

## 3. Daily User Loop & Ergonomics Lens

Trace the app's three core loops end to end (*capture/import → organize/find → consume/clean up*) on desktop and mobile:

- **Lossy ingestion:** Verify whether pasting, dragging, bookmarking, or importing files strips titles, nesting, or metadata, or fails silently on common real-world sources.
- **Touch vs. pointer conflicts:** Check for card-wide drag listeners hijacking mobile scroll, long-press timers longer than drag activation delays, cramped multi-button touch cards that belong in one overflow bottom sheet, and desktop hover overlays that obscure titles or trap clicks behind `pointer-events-none`.
- **Reversibility & privacy-first exits:** Check whether destructive actions (including deleting nested containers) have unified undo preserving original timestamps, whether filtering/focus/views work without mutating canonical order, and whether sharing or exporting can stay serverless (for example, compressed URL `#fragment` or standalone file) without weakening database security rules.
- **Form minimalism:** Flag manual edit fields that automation already populates reliably; prefer a read-only metadata preview plus an explicit one-click refresh (`bypassCache`) while keeping legacy fields readable.

## 4. Converge via Trade-Offs & Phased Roadmap

- **Interview on policy, not trivia:** Batch only decisions that change product behavior or data contracts (uniqueness scope, field subtraction, serverless vs. stored sharing, schema additions) into concise numbered trade-offs with a recommended default. Stop once no open decision blocks architecture.
- **Sequence independent phases:**
  1. *Phase 1 — Integrity, Schema & Scale:* silent bugs, additive schema/rules (noting rules-before-client order), offline/sync resilience, and scale fixes.
  2. *Phase 2 — Core Daily Workflow:* lossless ingestion, store-level enrichment queues, organization/filtering views, and unified undo.
  3. *Phase 3 — Speed, Mobile & Sharing:* touch ergonomics, quick-capture flows, power-user search/shortcuts, and sharing/export.
- **Incremental strangler extraction:** For every monolith file touched (1,500+ lines), name the cohesive submodule to extract alongside the slice so each phase shrinks the monolith without a rewrite.
- **Completion criterion:** Every proposal item specifies the `file:line` root cause or user loop friction, the concrete behavioral change, backward-compatibility constraints, and the exact automated plus rendered browser check that verifies it.
