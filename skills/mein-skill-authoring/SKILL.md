---
name: mein-skill-authoring
description: 'Rules for writing, distilling, merging, testing, and maintaining agent skill files, rules files (AGENTS.md, GEMINI.md, CLAUDE.md), and prompts. Use when creating or editing a SKILL.md, merging upstream skills, auditing overlap or staleness, or placing guidance in a skill, rule, or script.'
metadata:
  author: Mein (distilled from obra/superpowers writing-skills, mattpocock/skills writing-for-agents, addyosmani/agent-skills skill-anatomy and evals, affaan-m/ECC skill-stocktake and rules-distill, miqdadbadjuber/anti-slop, Antigravity customization docs)
  version: 1.1.0
license: Apache-2.0
---
# Mein Skill Authoring & Distillation

Edit for an agent reader: every line must change behavior, and every cited command must remain true.

Companions: `mein-workspace-architect` (plain-folder `CONTEXT.md` layouts) and `mein-agent-orchestration` (subagent briefs and multi-agent control loops).

## 1. Skill, Rule, Script, or Nothing

- **Earn its place:** Codify only non-obvious, reusable procedures agents miss unaided. Skip one-offs, standard practice, and repo-readable facts; record conventions, rationale, and gotchas.
- **Search first:** Edit an existing skill before creating a directory; composable behavior gets no new skill.
- **Pick the surface (deterministic first):** Prefer `code/schema → lint/script → automated test/validator → skill or rules prompt → human review`. Always-on rules hold universal principles (1-in-10 rules tax 9 sessions); skills hold on-demand workflows; scripts/CI enforce mechanical checks at zero prompt cost.
- **Match scaffolding to failure:** Prefer clear goals, tool contracts, and 1–2 hard invariants over rigid step-by-step cages that constrain capable models; add procedural scaffolding only where baselines demonstrably fail.
- **Explicit boundaries (`Not covered`):** For suites and routers, name adjacent out-of-scope workflows so agents do not overstretch a skill past its remit.
- **Packaging & portability:** Harnesses load only `name` + `description` until activation; workspace overrides global (e.g., Antigravity `.agents/skills/` vs. `~/.gemini/config/`, 24 KB rule cap; Claude Code loads `./skills` unless rules are linked). Test companion install scripts cross-OS (avoid GNU-only `rsync` flags on macOS `openrsync`, keep exact path casing for Linux).

## 2. Frontmatter

- **`name`:** Lowercase letters, digits, hyphens matching directory (`<= 64` chars). Published names are compatibility IDs—avoid casual renames.
- **`description`:** Third person, `<= 1,024` chars (target `<= 380`). State purpose + `Use when…` triggers distinct from siblings. Never summarize the workflow. Use single-quoted inline or folded (`>-`), never `|`.
- **Keys:** Top-level keys only `name`, `description`, `license`, `metadata`; place `author`, `version` (semver), and vendor keys under `metadata`.

## 3. Size, Density & Progressive Disclosure

- **Target vs. cap:** Target **3–8 KB** (`~450–1,100` words) for `SKILL.md` core (cap: `20,000` B / `500` lines); always-on rules `< 500` words (`~2–3 KB`). Keep bullets scannable (`1–3` sentences, `<= 320` chars/line)—never stuff paragraphs.
- **Progressive disclosure:** Keep decision rules, size gates, and invariants in `SKILL.md`. Offload branch checklists, catalogs, templates, or micro-specs (`> 2 KB`, `> 50–80` lines, or subset-only) into one-level-deep `references/<topic>.md`.
- **Reference hygiene:** Start `references/*.md` with `When to read:` and add `## Contents` when `> 80` lines. Link internal files via `references/<file>.md`; link companion skills by slug only (no cross-skill paths). Keep inline code `< 50` lines.
- **Order:** Role and outcome first, process next, verification last; end each step on a checkable criterion.

## 4. Wording

- **Positive target:** State what to do ("write one-line comments") so banned behavior is not primed; pair hard bans with their positive target.
- **Match form to failure:** Skipped rules get bans + rationalizations; wrong shape gets a template; omitted parts get required slots; conditional rules get "when X, do Y" on an observable trigger.
- **Default + observable gate:** Replace vague hedges ("unless it matters") AND blind bans with one default plus a named escape hatch or size gate (e.g., *minor edit → fast path; multi-file feature → full gate*).
- **Specific & checkable:** Concrete commands and thresholds beat vague verbs. Use one term per concept, one sharp example, tables for matrices, numbered steps, flowcharts only for non-obvious branching.
- **Generalize past one repo:** Never codify one codebase's stack quirks, paths, or one-off bugs as universal rules; distill the principle and mark examples `(e.g., ...)`.
- **Cut no-ops & stay neutral:** Delete lines that do not alter default behavior. Avoid model names, era-specific limits, private tools, harness-specific or unregistered slash commands, and `TODO`/`WIP`/`proposed`.

## 5. Distilling & Merging Sources

- **Read live sources:** Check current files over memory, copy commands/flags verbatim, verify claims against primary docs.
- **One source of truth:** Merge overlapping rules into one home ("already covered" counts across wording). Never duplicate across skills; name the companion slug.
- **Port idea, not packaging:** Strip branding, harness tools/commands, and dependency assumptions; mark optional tools `(when installed)`.
- **No silent policy shifts:** Apply factual fixes directly; surface policy trade-offs to the owner. Settle wording disputes by agent testing.
- **Provenance:** Credit sources in `metadata.author`, bump `metadata.version`, and note claims unverified against primary sources.

## 6. Test Before Trusting (Pragmatic Tiers)

Scale testing to risk and report the tier run (or note behavior testing unverified):

- **Tier 1 — Structural & smoke** *(wording, dedup, `references/` moves, typos)*: Run `scripts/validate.py` (or repo validator) for frontmatter, budgets, links, and syntax; spot-check 1 prompt if triggers changed.
- **Tier 2 — Targeted eval** *(new workflow, trigger rewrite, merge)*: Test 3+ positive and 2+ negative prompts phrased away from the description, plus 1–2 fresh baseline-vs-skill runs; prune rules baseline passes.
- **Tier 3 — Pressure & multi-run** *(new discipline rules)*: Run baseline vs. skill on 3+ pressured scenarios (time, sunk cost, authority), log rationalizations verbatim, repeat 3–5+ runs for stochastic behavior.
- **Single-edit eval loop (`Executor → Analyst → Mutator`):** For repeatable Tier 2/3 evals, grade binary pass/fail, diagnose failures into a concrete category, then apply one surgical edit—keep only net gains without regressions.

## 7. Maintain & Fight Sediment

- **Pre-addition gate:** Before adding a post-mortem rule, check: (1) does a skill own it? (merge), (2) is it repo/stack-specific? (put in repo rules), (3) does it push `SKILL.md` past `~5–8 KB`? (offload to `references/` or prune first).
- **Periodic stocktake:** Audit overlap, freshness, and value (`Keep` / `Improve` / `Update` / `Retire` / `Merge into <name>` naming target + content). Missing usage data never justifies retiring; deletion needs owner approval.
- **Cross-harness rules & drift:** Maintain one canonical `AGENTS.md` (`< ~60` lines for pure routers) and link sibling entrypoints (`CLAUDE.md`, `GEMINI.md`) via 1-line `@AGENTS.md` pointers instead of duplicating rules. Point flags to `--help`; worker briefs follow these rules (`mein-agent-orchestration`).
