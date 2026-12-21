# mein-suite

Personal, tightly distilled plugin suite for AI coding agents (**Antigravity** native plugin + **Claude Code** compatible). Install once globally to reuse across every project without duplicating files.

## Included Skills (8)

`rules/AGENTS.md` stays compact (~1.6 KB) and routes each task to only the 1–3 skills that apply, keeping your context window focused.

| Skill | Version | Scope |
|---|---|---|
| [`mein-engineering-workflow`](skills/mein-engineering-workflow/SKILL.md) | `2.0.0` | Ponytail 6-rung minimalism, size-gated planning/TDD, systematic debugging, CodeGraph, evidence gate, 2-axis code review |
| [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) | `6.0.0` | Surface Modes, Direction Contract, 3-Tier Anti-Slop, self-hosted fonts, motion, Modern Web Guidance, live CWV Cook Loop |
| [`mein-ui-interaction`](skills/mein-ui-interaction/SKILL.md) | `1.0.0` | Component/data states, forms & validation timing, dialogs/overlays, keyboard/focus, responsive reflow, tables/charts, i18n hardening |
| [`mein-ux-writing`](skills/mein-ux-writing/SKILL.md) | `1.0.0` | Fact sheet & register selection, headlines/CTAs, microcopy (forms/errors/states/confirmations), onboarding, 1st/2nd-gen AI tells |
| [`web-seo-security-audit`](skills/web-seo-security-audit/SKILL.md) | `2.0.0` | Technical SEO, AI crawlers, CWV, WCAG 2.2 AA, AgentShield, and 43 web security vectors |
| [`mein-ship-operate`](skills/mein-ship-operate/SKILL.md) | `1.0.0` | Pre-launch go/no-go gate, staged rollout & rollback thresholds, feature flags, CI/releases, API contracts, migrations, observability |
| [`mein-agent-orchestration`](skills/mein-agent-orchestration/SKILL.md) | `1.0.0` | Subagent briefs, parallel dispatch, bounded review/fix loops, durable ledgers, context budget, phase boundaries, handoffs, worktrees |
| [`mein-skill-authoring`](skills/mein-skill-authoring/SKILL.md) | `1.0.0` | Writing, distilling, merging, testing, and auditing `SKILL.md` and rules files |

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

Distilled from upstream open-source skill collections: `obra/superpowers`, `affaan-m/ECC`, `addyosmani/agent-skills`, `mattpocock/skills`, `dietrichgebert/ponytail`, `colbymchenry/codegraph`, `pbakaus/impeccable`, `Leonxlnx/taste-skill`, `miqdadbadjuber/anti-slop`, `nextlevelbuilder/ui-ux-pro-max-skill`, `google-gemini/demolab` (`gemini-frontend-design`), and `GoogleChrome/modern-web-guidance`.

Licensed under the [Apache License 2.0](LICENSE).
