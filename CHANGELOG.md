# Changelog

All notable changes to `mein-suite` are documented in this file.

## [2.3.0] - 2026-12-25

### Added
- [`mein-workspace-architect`](skills/mein-workspace-architect/SKILL.md) (`v1.0.0`): plain-folder AI workspace architecture (`L0–L4` context hierarchy, 5 structural forms, per-folder `CONTEXT.md` contracts with `Do NOT load` exclusions, disk-observable `check.md` gates, Build & non-destructive Restructure into `_archive/`, and cold `Walk Test`).
- Progressive-disclosure `references/*.md` playbooks (12 files, one level deep) across 5 skills, cutting default `SKILL.md` load across the 7 existing skills by ~45% (`77.3 KB → 42.6 KB`) while keeping deep playbooks on demand:
  - `mein-engineering-workflow`: `references/planning-and-tdd.md`, `references/debugging.md`, `references/code-review.md`
  - `mein-agent-orchestration`: `references/execution-and-review.md`, `references/session-and-worktrees.md`
  - `web-seo-security-audit`: `references/seo-cwv-a11y.md`, `references/security-vectors.md`, `references/deep-security-audit.md`
  - `mein-ship-operate`: `references/production-rollout-observability.md`, `references/api-contracts.md`
  - `mein-frontend-design`: `references/data-states.md`, `references/motion-and-registries.md`
- `## Shared Guardrails` (including explicit `Not covered` scope boundaries) in [`rules/AGENTS.md`](rules/AGENTS.md) under a Hybrid Defense-in-Depth model compatible with both Antigravity and standalone Claude Code installs.
- [`docs/UPSTREAM_SYNC.md`](docs/UPSTREAM_SYNC.md): verified GitHub upstream and companion repository sync ledger.

### Changed
- Refactored all 7 existing skills around Single Source of Truth (SSoT) ownership, concrete size/scope gates, stack-agnostic principles, harness-neutral wording, and scannable bullet density:
  - [`mein-engineering-workflow`](skills/mein-engineering-workflow/SKILL.md) (`v2.2.0`): unified 3-tier size gate, Shift-Left deterministic quality bar & phase-gated constraints, fast-path vs. full systematic debugging, fresh evidence receipts, blast-radius PR review triage, repo-native Git branching with solo `main` escape hatch, harness-neutral minimalism modes (replacing `/ponytail`), absorbed git-freshness doc check and porcelain parsing, and generalized batch/reversible-transform principles.
  - [`mein-agent-orchestration`](skills/mein-agent-orchestration/SKILL.md) (`v1.1.0`): 4-tier delegation gate, capability-gated scaffolding, `Do NOT load` brief exclusions, disk-backed large-doc slicing, MCP/tool hygiene, structured external error branching, competing implementations (`arena`), consolidated execution/adversarial-review and session/worktree references, harness-neutral phase boundaries (replacing `/clear`, `/compact`, `/context`, `/status`), and cross-platform temp handoffs (`$TMPDIR`/`%TEMP%`).
  - [`web-seo-security-audit`](skills/web-seo-security-audit/SKILL.md) (`v2.1.0`): report-only default with explicit fix mode, Tier 1/Tier 2 scope gate, explicit written ROE probing, 7 stack-gated security vector domains (expanded `v#35` pre-install skill/MCP audit, sandbox hooks & `Cookie = Key`; expanded `v#40` name-squatting, `.tgz` tarballs & AI-triggered CI), 6-phase ledger/refutation reference, harness-neutral CWV tracing, reconciled WCAG `24×24` CSS px floor vs. mobile `44px` target, and pruned low-value SEO fluff.
  - [`mein-ship-operate`](skills/mein-ship-operate/SKILL.md) (`v1.2.0`): Tier 1 (solo/MVP) vs. Tier 2 (production) release gates, *Merge is not launch* rollout discipline, migrate-callers-then-delete deprecations, paradigm-neutral API contracts, generalized compiled build/bundle verification and validators-before-writers rollout order, and deduplicated Git/CI security rules.
  - [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) (`v7.3.0`): interactive-app vs. marketing/docs archetype gate, compositor-only motion craft + curated registries (`references/motion-and-registries.md`), scope-gated 5 data states (`references/data-states.md`), Grid Tab-order & pre-mounted `role="status"` checks, scope + browserless environment gate for rendered checks, and generalized touch/hover and data-reconciliation rules.
  - [`mein-product-teardown`](skills/mein-product-teardown/SKILL.md) (`v1.1.0`): de-overfitted stack-agnostic data-integrity, caching/sync, and scale lenses; deduplicated touch/hover, form subtraction, and monolith strangler handoffs.
  - [`mein-skill-authoring`](skills/mein-skill-authoring/SKILL.md) (`v1.1.0`): deterministic-first surface priority, match-scaffolding-to-failure, explicit `Not covered` boundaries, cross-OS script portability, progressive-disclosure criteria (`> 2 KB` / branch-specific, ToC `> 80` lines), observable default + escape-hatch wording, 3-tier pragmatic testing + `Executor → Analyst → Mutator` loop, anti-sediment gate, and single-source `@AGENTS.md` pointers.
- Upgraded [`scripts/validate.py`](scripts/validate.py) with `references/` depth/link/orphan/ToC/budget checks, generalized `mein-*`/`web-*` companion-ref validation, bidirectional `rules/AGENTS.md` sync, prose line-length density and soft size warnings, folded `>-` YAML description support, `metadata.version` semver enforcement, and `CHANGELOG.md` version drift checks.
- Updated [`rules/AGENTS.md`](rules/AGENTS.md), [`README.md`](README.md), [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json), and [`.github/workflows/ci.yml`](.github/workflows/ci.yml) (`references/*.md` install parity smoke checks) for `v2.3.0`.

### Fixed
- Resolved the internal `npx --yes` / `@latest` scanner contradiction in `web-seo-security-audit` (installed/pinned tools only; `--telemetry=false` inline for optional modernization scan).
- Resolved conflicting `main`-branch commit rules between `mein-engineering-workflow` and `mein-agent-orchestration`.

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
