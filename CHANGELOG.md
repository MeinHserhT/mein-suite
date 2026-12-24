# Changelog

All notable changes to `mein-suite` are documented in this file.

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
