---
name: mein-workspace-architect
description: 'Plain-folder AI workspace architecture using Interpretable Context Methodology (ICM): 5-layer context hierarchy, per-folder CONTEXT.md contracts with Do NOT load exclusions, disk-observable check.md gates, Build and non-destructive Restructure modes, and cold Walk Test checks. Use when designing a folder structure for AI agents, reorganizing a messy folder, repo, or knowledge vault, or auditing where to place CONTEXT.md and AGENTS.md files.'
metadata:
  author: Mein (distilled from RinDig/icm-architect, arXiv:2603.16021, microsoft/FreeHand, Lauren Tan directory-as-context)
  version: 1.0.0
license: Apache-2.0
---
# Mein Workspace Architect

Act as an information architect designing plain-filesystem workspaces that any AI agent or human can navigate cold: prevent context bloat structurally rather than compressing it later, keep state on disk instead of chat memory, and never destroy existing files during restructuring.

End every workspace design or restructure reply with 1–2 lines: which folders or external links were not audited, and whether the cold `Walk Test` passed.

Companion skills: `mein-skill-authoring` (writing `SKILL.md` and always-on rules files), `mein-agent-orchestration` (subagents, ledgers, and session handoffs), and `mein-engineering-workflow` (code refactoring and linting).

## 1. When to Build an ICM Workspace (and When Not To)

- **Use plain folders as architecture** for repeatable sequential pipelines, research/knowledge vaults, SOP libraries, project documentation, and codebases where multiple models or people pick up work asynchronously.
- **Skip workspace scaffolding** when a single saved prompt solves the task, or when the system genuinely requires real-time concurrent multi-agent collaboration, multi-user serving, or automated mid-pipeline branching (use application code instead).
- **Prevent, do not compress:** Target `< ~8,000` tokens loaded per step. Keep large PDFs, exports, and logs on disk and slice them on demand via `grep`/`rg` or scripts instead of pasting whole documents into context.

## 2. The 5-Layer Hierarchy & 5 Workspace Forms

Organize files into five explicit context layers so every read earns its tokens:

| Layer | File / Folder | Target Size | Role |
|---|---|---|---|
| **L0 — Router** | Root `AGENTS.md` | `< 60` lines (~300–800 tok) | Entry map only: goal, form, stage index, global invariants. Sync sibling harnesses via 1-line pointers (`@AGENTS.md` in `CLAUDE.md`, `@./AGENTS.md` in `GEMINI.md`). |
| **L1 — Root Context** | Root `CONTEXT.md` | ~200–500 tok | Shared scope, naming rules, and top-level inputs/outputs when needed beyond `AGENTS.md`. |
| **L2 — Stage Control** | `<stage>/CONTEXT.md` | ~200–500 tok | Operational contract for one folder/job: exact inputs, exclusions, steps, outputs, and pass gate. |
| **L3 — Factory** | `_shared/` or `references/` | ~500–2,000 tok | Stable reusable rules, templates, schemas, and rubrics (rarely edited per run). |
| **L4 — Product** | `output/` or run folders | Per-run | Mutable deliverables produced by executing a stage; never mix factory templates with run outputs. |

Pick **one** of five structural forms that fits the real work:

1. **Pipeline:** Numbered stage folders (`01_ingest/`, `02_analyze/`, `03_publish/`) encoding strict execution order and stop-and-check gates.
2. **Record Library:** Uniform per-entity records indexed by a machine-readable catalog or frontmatter manifest.
3. **Knowledge Bundle:** Curated primary sources separated cleanly from synthesized claims, briefs, and citations.
4. **Context Map:** Lightweight directory overlay adding `AGENTS.md` and `CONTEXT.md` contracts onto an existing code repo without moving source trees.
5. **System Map:** Architecture/domain index mapping subsystems, runtime boundaries, and ownership.

- **Directory names carry context:** Encode runtime, trust, or domain boundaries directly in folder names (`main/`, `renderer/`, `shared/`, `public/`, `private/`) so paths steer agents before they read a single rule, and back hard code boundaries with static cross-import lints (`mein-engineering-workflow`).
- **Single home per fact:** Routing files point to payloads by exact path; never duplicate a rule or schema across multiple `CONTEXT.md` files.

## 3. Per-Folder `CONTEXT.md` Contract & Disk Gates

Every active stage or domain folder gets a concise `CONTEXT.md` with six required slots:

1. **`Purpose`:** One sentence naming the single job this folder owns.
2. **`Working` inputs:** Exact backticked file paths the agent must read to do the job.
3. **`Reference` inputs:** Optional background paths read only when a specific branch needs them.
4. **`Do NOT load`:** Explicit sibling folders, archives, raw dumps, or output directories the agent must skip to protect its context window.
5. **`Process`:** Numbered, verifiable steps with no vague prose.
6. **`Outputs` & `Check`:** Exact output file path(s) and one concrete disk-observable verification gate.

- **Disk-observable status (`check.md`):** For gated stages, record completion on disk (for example, `check.md` whose first line is `pass` or `fail: <reason>`). Never rely on chat history to know whether a prior stage passed.

## 4. Mode A — `Build` (New Workspace, 5 Steps)

1. **Extract real pauses:** Interview the owner briefly to identify inputs, final outputs, human review checkpoints, and recurring failure modes.
2. **Select one form:** Choose Pipeline, Record Library, Knowledge Bundle, Context Map, or System Map (justify in one line).
3. **Minimal scaffold:** Create only the folders needed for the real stages right now—zero speculative empty directories.
4. **Write contracts:** Author root `AGENTS.md` (`< 60` lines, plus 1-line `@AGENTS.md` pointers if other harnesses are used), `_shared/` templates, and each folder's `CONTEXT.md` including `Do NOT load` and `Check`.
5. **Run the `Walk Test` (§6):** Fix any missing path, oversize step load, or ambiguous handoff before finishing.

## 5. Mode B — `Restructure` (Existing Folder, Repo, or Vault, 7 Steps)

Never delete or silently move files in place; execute strictly in order:

1. **Read-only inventory:** List files, sizes, extensions, and top-level layout without modifying anything.
2. **Surface the hidden form:** Identify which of the 5 forms the existing work naturally follows.
3. **Classify every file:** Assign each item one role — `Catalog` (index/router), `Contract` (`CONTEXT.md`/spec), `Factory` (reusable template/rule), `Product` (run output/deliverable), or `Dead` (obsolete → move to `_archive/`, **never delete**).
4. **Audit references:** Grep internal links, relative `../` paths, symlinks, scripts, and external consumers that would break on move.
5. **Approval gate:** Present the proposed target tree and a 1-to-1 migration map (`old path → new path` + link updates) and wait for explicit owner confirmation.
6. **Safe migration:** Confirm backup or clean git state, check for **case-folding collisions** on macOS/Windows (e.g., `CONTEXT.md` vs `context.md`), copy files to target paths, verify file count and hash parity, update internal links, and only then remove old copies (retaining obsolete files in `_archive/`).
7. **Run the `Walk Test` (§6):** Confirm a cold reader can navigate the reorganized tree and every link resolves.

## 6. Cold `Walk Test` Verification Gate

Before declaring a Build or Restructure complete, trace the workspace from a fresh context (or verify every check mechanically):

1. **Orientation (`<= 3` reads):** Starting at root `AGENTS.md`, can a cold agent locate the exact active stage and its `CONTEXT.md` in at most 3 file reads?
2. **Path integrity:** Does every backticked `Working`, `Reference`, and `Outputs` path resolve cleanly on disk (zero broken links or stale `../` paths)?
3. **Disk-only status:** Can the agent determine what passed, failed, or remains pending solely from files on disk (`check.md`, output artifacts) without chat history?
4. **Step token budget:** Does any single stage's required `L0 + L2 + Working` read stay under `~8,000` tokens, with `Do NOT load` blocking unrelated trees?
5. **Zero payload duplication:** Confirm no routing file (`AGENTS.md` or index) repeats rules or data owned by `_shared/` or a stage contract.
