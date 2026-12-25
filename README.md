# mein-suite

Personal, tightly distilled plugin suite for AI coding agents (**Antigravity** native plugin + **Claude Code** compatible). Install once globally to reuse across every project without duplicating files.

## Included Skills (8)

`rules/AGENTS.md` stays compact (~2.3 KB) and routes each task to only the 1–2 skills that apply, keeping your context window focused.

| Skill | Version | Scope |
|---|---|---|
| [`mein-engineering-workflow`](skills/mein-engineering-workflow/SKILL.md) | `2.2.0` | Ponytail 6-rung minimalism, outline-first slicing, Shift Left deterministic lint, phase-gated constraints, plan-first feature gating, strangler slices, TDD, debugging, CodeGraph, blast-radius & evidence-gated PR review |
| [`mein-product-teardown`](skills/mein-product-teardown/SKILL.md) | `1.0.0` | Existing-app product & systems audit: silent state/sync bugs, scale ceilings, dormant code leverage, daily loop friction, subtraction, phased trade-off roadmap |
| [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) | `7.3.0` | Lean 6-rule UI/UX craft: living artifact, reference-first & named physical motion (compositor-only, ¼× QA), declarative CSS Grid (`grid-template-areas`), domain instruments & subtraction, coarse-pointer/hover manipulation, 5 data states & forms, rendered ship-blocker gate + [`references/motion-and-registries.md`](skills/mein-frontend-design/references/motion-and-registries.md) |
| [`web-seo-security-audit`](skills/web-seo-security-audit/SKILL.md) | `2.1.0` | Technical SEO, AI crawlers, CWV, WCAG 2.2 AA (incl. Grid/Flexbox tab order), AgentShield, MCP/cookie/supply-chain hygiene, 43 web security vectors + [`references/deep-security-audit.md`](skills/web-seo-security-audit/references/deep-security-audit.md) |
| [`mein-ship-operate`](skills/mein-ship-operate/SKILL.md) | `1.2.0` | Pre-launch & bundle boundary gates, merge-is-not-launch discipline, staged rollout & rollback thresholds, feature flags, CI/releases, bounded PR babysitting, migrate-then-delete API contracts, migrations, observability |
| [`mein-agent-orchestration`](skills/mein-agent-orchestration/SKILL.md) | `1.1.0` | Capability-aware scaffolding, subagent briefs with `Do NOT load`, disk-backed large-doc slicing, MCP schema hygiene, parallel dispatch, competing arenas, structured error branching, bounded review/fix loops, proactive context pruning, cold-reader handoffs, worktrees |
| [`mein-workspace-architect`](skills/mein-workspace-architect/SKILL.md) | `1.0.0` | Plain-folder AI workspace architecture (ICM): 5-layer context hierarchy (`L0–L4`), per-folder `CONTEXT.md`, non-destructive `Restructure` (`_archive/`), disk-only `check.md` gates, and cold `Walk Test` (`<= 3` reads, `< ~8k` tok/step) |
| [`mein-skill-authoring`](skills/mein-skill-authoring/SKILL.md) | `1.1.0` | Writing, distilling, merging, testing (`Executor → Analyst → Mutator`), packaging, and maintaining `SKILL.md` and single-source `AGENTS.md` rules files |

## Install

### Antigravity — Global (all projects on your machine)

**macOS / Linux:**
```bash
git clone --depth=1 https://github.com/MeinHserhT/mein-suite.git ~/.gemini/config/plugins/mein-suite
```
Or run the idempotent installer (installs or updates):
```bash
curl -fsSL https://raw.githubusercontent.com/MeinHserhT/mein-suite/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
git clone --depth=1 https://github.com/MeinHserhT/mein-suite.git "$HOME\.gemini\config\plugins\mein-suite"
```
Or via the PowerShell installer:
```powershell
irm https://raw.githubusercontent.com/MeinHserhT/mein-suite/main/install.ps1 | iex
```

Every workspace opened in Antigravity will discover `mein-suite` automatically. Any project can still override a single skill by defining `.agents/skills/<skill-name>/SKILL.md` locally (workspace precedence beats global), or disable the plugin in **Settings → Plugins**.

### Antigravity — Per-Project Only (without global install)

Install directly into one repository:
```bash
./install.sh --workspace /path/to/your-project
```
Or clone once to a shared folder (e.g., `~/plugins/mein-suite`) and reference it from `<project>/.agents/plugins.json`:
```json
{
  "entries": [
    {
      "path": "~/plugins",
      "include_only": ["mein-suite"]
    }
  ]
}
```

### Claude Code

This repository also ships `.claude-plugin/plugin.json` pointing to the same `./skills` directory, so you can load it directly via Claude Code's plugin loader or symlink/copy `skills/*` into `~/.claude/skills/`.

## Update & Uninstall

```bash
# Update a global install
git -C ~/.gemini/config/plugins/mein-suite pull --ff-only

# Or pin a specific release tag
./install.sh --ref v1.0.0

# Uninstall cleanly (verifies plugin.json marker before deleting)
./install.sh --uninstall
```

## Validate Locally

```bash
python3 scripts/validate.py
```

Checks `plugin.json`, `.claude-plugin/plugin.json`, `rules/AGENTS.md` size and router coverage, YAML frontmatter and size budgets (`< 20,000` bytes / `< 500` lines) for every skill, cross-skill references, description collision, secret patterns, and `install.sh` syntax.

## Attribution & License

Distilled from upstream open-source skill collections and research: `obra/superpowers`, `affaan-m/ECC`, `addyosmani/agent-skills`, `mattpocock/skills`, `dietrichgebert/ponytail`, `colbymchenry/codegraph`, `pbakaus/impeccable`, `Leonxlnx/taste-skill`, `miqdadbadjuber/anti-slop`, `nextlevelbuilder/ui-ux-pro-max-skill`, `google-gemini/demolab` (`gemini-frontend-design`), `GoogleChrome/modern-web-guidance`, `RinDig/icm-architect`, `microsoft/FreeHand`, `cursor/plugins` (`pstack`), `cloudflare/security-audit-skill`, `trailofbits/skills`, `anthropics/defending-code-reference-harness`, `kenryu42/cc-safety-net`, `INK-Q/agy-fast`, `earendil-works/pi`, `Shubhamsaboo/awesome-llm-apps`, `Panniantong/Agent-Reach`, `21ar/open-ui`, `Jakubantalik/transitions.dev`, and companion registries tracked with full URLs and HEAD SHAs in [`docs/UPSTREAM_SYNC.md`](docs/UPSTREAM_SYNC.md).

Licensed under the [Apache License 2.0](LICENSE).
