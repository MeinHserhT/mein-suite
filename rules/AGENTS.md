# Mein Suite — Skill Router

This environment ships the `mein-suite` plugin (7 specialized skills). Keep context lean: activate only the 1–2 skills matching the current task rather than loading all 7 at once.

Project-level `DESIGN.md`, `CONSTRAINTS.md`, `GLOSSARY.md`, and ADRs override generic defaults.

| Task / Trigger | Activate Skill |
|---|---|
| Planning, coding, refactoring, TDD, debugging, code review, Ponytail, CodeGraph | `mein-engineering-workflow` |
| Analyzing an existing app for high-impact upgrades, silent bugs, scale bottlenecks, or product roadmap | `mein-product-teardown` |
| UI/UX design, layout, typography, atmosphere, domain instruments, loading/empty/error/overflow states, forms, copy, ship-blocker gate | `mein-frontend-design` |
| Technical SEO, CWV/WCAG 2.2 AA audit, 43-vector security audit, AgentShield | `web-seo-security-audit` |
| Go/no-go gate, staged rollout, rollback, feature flags, CI/release, API contracts, migrations, observability | `mein-ship-operate` |
| Subagents, parallel tasks, multi-step plan execution, review loops, context budget, handoffs, worktrees | `mein-agent-orchestration` |
| Creating, distilling, merging, testing, or auditing `SKILL.md` and rules files | `mein-skill-authoring` |

## Common Combinations
- **New UI page / redesign:** `mein-frontend-design`
- **Existing-app upgrade roadmap:** `mein-product-teardown` → `mein-engineering-workflow` (+ `mein-frontend-design` / `mein-ship-operate` during execution)
- **Full-stack feature:** `mein-engineering-workflow` (+ `mein-frontend-design` if UI changes, + `mein-ship-operate` if schema/API/release)
- **Pre-launch hardening:** `web-seo-security-audit` + `mein-ship-operate`
