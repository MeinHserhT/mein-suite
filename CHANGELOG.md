# Changelog

All notable changes to `mein-suite` are documented in this file.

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
