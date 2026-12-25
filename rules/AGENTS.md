# Mein Suite — Skill Router

This environment ships the `mein-suite` plugin (8 specialized skills). Keep context lean: activate only the 1–2 skills matching the current task rather than loading all 8 at once.

Project-level `DESIGN.md`, `CONSTRAINTS.md`, `GLOSSARY.md`, `CONTEXT.md`, and ADRs override generic defaults.

| Task / Trigger | Activate Skill |
|---|---|
| Planning, coding, refactoring, TDD, debugging, Shift Left lint, blast-radius code review, Ponytail, CodeGraph | `mein-engineering-workflow` |
| Analyzing an existing app for high-impact upgrades, silent bugs, scale bottlenecks, or product roadmap | `mein-product-teardown` |
| UI/UX design, layout, CSS Grid, typography, atmosphere, motion craft, domain instruments, 5 data states, forms, copy, ship-blocker gate | `mein-frontend-design` |
| Technical SEO, CWV/WCAG 2.2 AA audit, multi-phase & 43-vector security audit, AgentShield, MCP/cookie/supply-chain | `web-seo-security-audit` |
| Go/no-go gate, staged rollout, rollback, feature flags, CI/release, PR babysitting, API contracts, migrations, observability | `mein-ship-operate` |
| Subagents, parallel tasks, competing arenas, multi-step plan execution, review loops, context budget, handoffs, worktrees | `mein-agent-orchestration` |
| Designing plain-folder AI workspaces, restructuring messy folders/repos/vaults, placing `CONTEXT.md`/`AGENTS.md`, ICM Walk Test | `mein-workspace-architect` |
| Creating, distilling, merging, testing, or auditing `SKILL.md` and rules files | `mein-skill-authoring` |

## Common Combinations
- **New UI page / redesign:** `mein-frontend-design`
- **Existing-app upgrade roadmap:** `mein-product-teardown` → `mein-engineering-workflow` (+ `mein-frontend-design` / `mein-ship-operate` during execution)
- **Full-stack feature:** `mein-engineering-workflow` (+ `mein-frontend-design` if UI changes, + `mein-ship-operate` if schema/API/release)
- **AI workspace setup or folder cleanup:** `mein-workspace-architect` (+ `mein-skill-authoring` if adding custom skills)
- **Pre-launch hardening:** `web-seo-security-audit` + `mein-ship-operate`

**Not covered (use dedicated external tools):** Offensive red-team/exploitation (requires written ROE), authenticated multi-platform web/social scraping, and standalone CLI agent harnesses.
