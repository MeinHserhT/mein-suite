# mein-suite

Personal, tightly distilled plugin suite for AI coding agents (**Antigravity** native plugin + **Claude Code** compatible). Install once globally to reuse across every project without duplicating files.

## Included Skills (8)

`rules/AGENTS.md` stays compact (~2.4 KB) with shared guardrails and task routing to only the 1–2 skills that apply. Heavy branch playbooks live in 12 one-level-deep `references/*.md` files loaded only when needed, cutting default `SKILL.md` load across the 7 existing skills by ~45% (`77.3 KB → 42.6 KB`).

| Skill | Version | Scope |
|---|---|---|
| [`mein-engineering-workflow`](skills/mein-engineering-workflow/SKILL.md) | `2.2.0` | Smallest complete change, 3-tier size gate, Shift-Left quality bar, CodeGraph, fast-path debugging, verification receipts, repo-native Git delivery + `references/` (`planning-and-tdd`, `debugging`, `code-review`) |
| [`mein-product-teardown`](skills/mein-product-teardown/SKILL.md) | `1.1.0` | Existing-app product & systems audit: silent state/sync bugs, scale ceilings, dormant leverage, daily loop friction, subtraction, phased trade-off roadmap |
| [`mein-frontend-design`](skills/mein-frontend-design/SKILL.md) | `7.3.0` | Archetype- & scope-gated UI/UX craft: tactile atmosphere, compositor-only motion (`references/motion-and-registries.md`), domain instruments, 5 data states (`references/data-states.md`), rendered desktop/mobile gate |
| [`web-seo-security-audit`](skills/web-seo-security-audit/SKILL.md) | `2.1.0` | Report-first, tier-gated technical SEO, CWV, WCAG 2.2 AA (`references/seo-cwv-a11y.md`), 43-vector security (`references/security-vectors.md`), and multi-phase ledger/refutation audits (`references/deep-security-audit.md`) |
| [`mein-ship-operate`](skills/mein-ship-operate/SKILL.md) | `1.2.0` | Tier-gated pre-launch go/no-go, deploy/rollback, CI/SemVer releases, additive migrations & validators-before-writers + `references/` (`production-rollout-observability`, `api-contracts`) |
| [`mein-agent-orchestration`](skills/mein-agent-orchestration/SKILL.md) | `1.1.0` | Tier-gated subagent delegation, capability-gated scaffolding, `Do NOT load` briefs, parallel dispatch, context hygiene + `references/` (`execution-and-review`, `session-and-worktrees`) |
| [`mein-workspace-architect`](skills/mein-workspace-architect/SKILL.md) | `1.0.0` | Plain-folder AI workspace architecture (ICM): `L0–L4` hierarchy, 5 forms, per-folder `CONTEXT.md` contracts with `Do NOT load`, disk `check.md` gates, Build & non-destructive Restructure, cold `Walk Test` |
| [`mein-skill-authoring`](skills/mein-skill-authoring/SKILL.md) | `1.1.0` | Deterministic-first authoring, progressive disclosure (`references/`), 3-tier testing + `Executor → Analyst → Mutator` loop, anti-sediment auditing, and cross-harness `@AGENTS.md` pointers |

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

This repository also ships `.claude-plugin/plugin.json` pointing to `./skills` (including each skill's `references/` directory), so you can load it directly via Claude Code's plugin loader or symlink / recursively copy (`cp -R skills/* ~/.claude/skills/`) so `references/` files stay intact.

Because `.claude-plugin/plugin.json` loads `./skills` and does not auto-load `rules/AGENTS.md`, copy or `@import` [`rules/AGENTS.md`](rules/AGENTS.md) into `~/.claude/CLAUDE.md` to enable the skill router and always-on shared guardrails (core Git, deploy, and untrusted-input safety floors remain embedded inside their owning skills for standalone safety).

## Update & Uninstall

```bash
# Update a global install
git -C ~/.gemini/config/plugins/mein-suite pull --ff-only

# Or pin a specific release tag
./install.sh --ref v2.3.0

# Uninstall cleanly (verifies plugin.json marker before deleting)
./install.sh --uninstall
```

## Validate Locally

```bash
python3 scripts/validate.py
```

Checks `plugin.json`, `.claude-plugin/plugin.json` (plus `CHANGELOG.md` version sync), `rules/AGENTS.md` size and bidirectional router sync, YAML frontmatter (including folded `>-` descriptions and `metadata.version` semver), `SKILL.md` and `references/*.md` budgets, 1-level `references/` depth/link/orphan/ToC checks, prose line-length density, companion-skill cross-references, description collisions, secret patterns, and `install.sh` syntax.

## Attribution & License

Distilled from upstream open-source skill collections (see [`docs/UPSTREAM_SYNC.md`](docs/UPSTREAM_SYNC.md) for the live-verified upstream and companion repository ledger): `obra/superpowers`, `affaan-m/ECC`, `addyosmani/agent-skills`, `mattpocock/skills`, `dietrichgebert/ponytail`, `colbymchenry/codegraph`, `pbakaus/impeccable`, `Leonxlnx/taste-skill`, `miqdadbadjuber/anti-slop`, `nextlevelbuilder/ui-ux-pro-max-skill`, `google-gemini/demolab`, `GoogleChrome/modern-web-guidance`, `RinDig/icm-architect`, `microsoft/FreeHand`, `cursor/plugins`, `cloudflare/security-audit-skill`, `trailofbits/skills`, and `21ar/open-ui`.

Licensed under the [Apache License 2.0](LICENSE).
