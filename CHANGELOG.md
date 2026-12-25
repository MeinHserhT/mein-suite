# Changelog

All notable changes to `mein-suite` are documented in this file.

## [2.3.0] - 2026-12-25

### Added
- [`mein-workspace-architect`](skills/mein-workspace-architect/SKILL.md) (`v1.0.0`): plain-folder AI workspace architecture skill distilled from Interpretable Context Methodology (`RinDig/icm-architect`, `arXiv:2603.16021`), `microsoft/FreeHand` disk-backed slicing, and directory-level context boundaries — covers `L0–L4` hierarchy, per-folder `CONTEXT.md` (`Do NOT load` exclusions, disk-only `check.md` gates), `Build` & non-destructive `Restructure` (`_archive/`), and cold `Walk Test` (`<= 3` reads, `< ~8,000` tok/step).
- [`skills/mein-frontend-design/references/motion-and-registries.md`](skills/mein-frontend-design/references/motion-and-registries.md): progressive-disclosure reference cataloging curated OSS UI/motion registries, `21ar/open-ui` sparse-checkout workflow & license caution, and runtime gotchas (`vaul`, `canvas-confetti`, `dotlottie-web`, `mask-position`).
- [`skills/web-seo-security-audit/references/deep-security-audit.md`](skills/web-seo-security-audit/references/deep-security-audit.md): progressive-disclosure playbook for 6-phase coverage-ledger + adversarial-refutation audits, AI/MCP/cookie/CI supply-chain threats, and companion security tools.
- [`docs/UPSTREAM_SYNC.md`](docs/UPSTREAM_SYNC.md): live-verified GitHub upstream & companion sync ledger (snapshot `2026-12-25`) with full URLs, licenses, release tags, HEAD SHAs, and a 1-line `gh api` refresh command.

### Changed
- [`mein-engineering-workflow`](skills/mein-engineering-workflow/SKILL.md) (`v2.2.0`): added outline-first slicing when `.codegraph/` is absent, directory-level runtime boundaries & footgun isolation, *code is memory* comment rationale (preserving `shortcut:` markers), plan-first feature gating, `Shift Left` / Poteto Pyramid deterministic trust order & phase-gated constraints, evidence receipts / scope-creep check, optional pre-execution safety hooks, trunk-vs.-leaf blast-radius review gradient + 3 pre-approval questions, and redacted local UI proof in PRs.
- [`mein-agent-orchestration`](skills/mein-agent-orchestration/SKILL.md) (`v1.1.0`): added capability-gated scaffolding ("Crutch vs. Cage"), `Do NOT load` exclusions, disk-backed large-doc slicing, MCP/tool schema hygiene & timeouts, structured error-code branching, competing implementations (`arena`), proactive subtask-boundary pruning, tiered screenshot-to-subagent cache hygiene, and cold-reader secret-stripped handoffs.
- [`mein-ship-operate`](skills/mein-ship-operate/SKILL.md) (`v1.2.0`): added *Merge is not launch* post-merge discipline, optional independent PR review + bounded scheduled PR babysitting lanes (never auto-merging), and explicit *migrate callers, then delete legacy APIs* guidance.
- [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) (`v7.3.0`): added reference-first & named physical motion patterns (compositor-only, banning `mask-position` in filter chains), declarative CSS `grid-template-areas` with mobile-first native CSS nesting and WCAG 1.3.2/2.4.3 focus order check, ordered refinement cadence (`Diagnose → Fix → Style → Motion → Polish last`), and ¼× slow-mo animation QA.
- [`web-seo-security-audit`](skills/web-seo-security-audit/SKILL.md) (`v2.1.0`): added multi-phase ledger & adversarial refutation reference + written-ROE boundary, WCAG 2.2 SC 1.3.2/2.4.3 Grid/Flexbox focus check, expanded `#35` (pre-install `SKILL.md`/MCP scan, un-sandboxed harnesses, `Cookie = Key` / ban `browser_cookie3`) and `#40` (registry name-squatting, self-hosted tarballs, AI-triggered GitHub Actions).
- [`mein-skill-authoring`](skills/mein-skill-authoring/SKILL.md) (`v1.1.0`): added deterministic-first surface priority, capability-aware scaffolding, explicit `Not covered` boundaries, `agy plugin validate --strict` & cross-OS script portability checks, single-edit `Executor → Analyst → Mutator` eval loop, tool-backed `install.md`/`doctor` hygiene, and single-source `@AGENTS.md` pointer sync.
- Updated `rules/AGENTS.md` (8 skills + explicit `Not covered` line), `README.md`, and `.claude-plugin/plugin.json` for `v2.3.0`.

## [2.2.0] - 2026-12-25

### Changed
- Upgraded [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) to `v7.2.0` with Section 5 (**Design All Five Data States**) distilled from Sajid's *"The UI Screens You Forgot to Design"*: anti-flash loading & zero-CLS skeletons, safe optimistic updates & dimmed refresh, `null` vs `[]` state modeling & 3-way empty states, scoped/partial error recovery with persistent indicators, resilient form submission/validation, and overflow/missing-data/flex-truncation/pluralization safeguards.
- Updated `rules/AGENTS.md`, `README.md`, and `.claude-plugin/plugin.json` for `v2.2.0`.

## [2.1.0] - 2026-12-25

### Added
- [`mein-product-teardown`](skills/mein-product-teardown/SKILL.md) (`v1.0.0`): product, data-integrity, scale, and daily-workflow teardown skill to break out of repetitive cosmetic/lint sweeps and converge real trade-offs into phased upgrade roadmaps.

### Changed
- [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) (`v7.1.0`): added form subtraction guidance, coarse-pointer drag-handle and bottom-sheet separation, reachable interactive hover popovers, and scoped count / modal open-reset checks in the ship-blocker gate.
- [`mein-ship-operate`](skills/mein-ship-operate/SKILL.md) (`v1.1.0`): added compiled bundle-manifest boundary verification for zero-SDK routes and rules/validators-before-client deploy ordering for BaaS allowlist schemas.
- [`mein-engineering-workflow`](skills/mein-engineering-workflow/SKILL.md) (`v2.1.0`): added incremental strangler extraction when touching monolith files (1,500+ lines), store-level async enrichment queues with explicit cache bypass, reversible source fields alongside derived transforms, and companion link to `mein-product-teardown`.
- Updated `rules/AGENTS.md`, `README.md`, and `.claude-plugin/plugin.json` for the 7-skill suite.

## [2.0.0] - 2026-12-24

### Changed
- Consolidated 3 UI/UX skills (44.6 KB combined) into a single lean [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) (`v7.0.0`, ~3.5 KB) distilled from blind-test findings and tactile interactive web references (*Well-Kept Secrets*, *Ming Shen Du*, *Cinderwatch*, *jalovectadeas.cz*) around 5 decision rules and a rendered desktop/mobile ship-blocker gate.
- Updated `rules/AGENTS.md`, `README.md`, and `web-seo-security-audit` companion link to route all UI/UX work to `mein-frontend-design`.

### Removed
- `mein-ui-interaction` (`v1.0.0`) and `mein-ux-writing` (`v1.0.0`) — merged essential guarantees into `mein-frontend-design` (`v7.0.0`) and dropped over-broad bans, `1/1/1` low-energy defaults, and uninstalled CLI instructions.

## [1.0.0] - 2026-12-21

### Added
- Native Antigravity plugin manifest (`plugin.json`) and Claude Code manifest (`.claude-plugin/plugin.json`).
- Compact always-on router rule (`rules/AGENTS.md`, 1.6 KB) mapping tasks to the relevant 1–3 skills.
- 8 distilled, cross-referenced skills under `skills/`:
  - `mein-engineering-workflow` (`v2.0.0`)
  - `mein-frontend-design` (`v6.0.0`)
  - `mein-ui-interaction` (`v1.0.0`)
  - `mein-ux-writing` (`v1.0.0`)
  - `web-seo-security-audit` (`v2.0.0`)
  - `mein-ship-operate` (`v1.0.0`)
  - `mein-agent-orchestration` (`v1.0.0`)
  - `mein-skill-authoring` (`v1.0.0`)
- Zero-dependency validator (`scripts/validate.py`) and SHA-pinned GitHub Actions CI (`.github/workflows/ci.yml`).
- Idempotent global and per-workspace installers for macOS/Linux (`install.sh`) and Windows (`install.ps1`).
